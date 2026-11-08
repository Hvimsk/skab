"""Parametric CadQuery layout studies, millimetres. Run from any directory.

Produces actual CAD renders and separate named STEP parts, not AI imagery.
The bicycle is deliberately not invented: the whole upright envelope is unknown.
"""
from pathlib import Path
import io, json, math, zipfile
import numpy as np
import cadquery as cq
import vtk
from PIL import Image, ImageDraw, ImageFont
from vtk.util.numpy_support import vtk_to_numpy

ROOT = Path(__file__).resolve().parents[1]
O = ROOT / 'deliverables' / 'v07'
O.mkdir(parents=True, exist_ok=True)
p = json.loads((Path(__file__).parent / 'parameters.json').read_text())
T, B, H, D, C, L = [p[k] for k in ('panel','back','height','carcass_depth','ceiling','overall_width')]
colors = {'wood':(.77,.63,.45), 'front':(.76,.59,.38), 'back':(.67,.55,.40),
          'paint':(.32,.35,.29), 'metal':(.16,.15,.12), 'floor':(.65,.56,.44)}
font = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
bold = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n, b=False): return ImageFont.truetype(bold if b else font, n)
def box(x,y,z,w,d,h): return cq.Workplane('XY').box(w,d,h,centered=False).translate((x,y,z)).val()

# Same subtle schematic wood texture in every alternative; no species/finish claim.
wood_texture=vtk.vtkImageData(); wood_texture.SetDimensions(256,1024,1)
wood_texture.AllocateScalars(vtk.VTK_UNSIGNED_CHAR,3)
arr=vtk_to_numpy(wood_texture.GetPointData().GetScalars()).reshape((1024,256,3))
xx=np.linspace(0,1,256)[None,:]; zz=np.linspace(0,1,1024)[:,None]
grain=.98+.012*np.sin(xx*90+2*np.sin(zz*8))+.007*np.sin(xx*250+4*np.cos(zz*5))
arr[:]=np.clip(grain[:,:,None]*255,0,255).astype(np.uint8)
exec((Path(__file__).parent/'render_functions.py').read_text())

def build(widths):
    assert sum(widths)==L
    A=widths[0]; parts=[]
    def add(name,shape,kind='wood',group='cabinet'):
        assert shape.isValid(), name
        parts.append(dict(name=name,shape=shape,kind=kind,group=group))
    # Entrance-facing wardrobe: opening west, front facing room is a fixed screen.
    add('G_room_screen',box(0,D+2,0,A,18,H),'front','ward_screen')
    add('G_back_side',box(0,0,0,A,T,H))
    add('G_end',box(A-T,T,0,T,D+2-T,H))
    for z in [0,H-T,2050]: add('G_horizontal_'+str(z),box(0,T,z,A-T,D+2-T,T))
    for i,z in enumerate([160,440]):
        add('G_shoes_'+str(i),box(0,T,0,350,D+2-T,T).rotate((0,0,0),(0,1,0),-15).translate((120,0,z)))
        add('G_lip_'+str(i),box(120,T,z,12,D+2-T,32))
        for yy in [T,D+2-24]:
            add(f'G_support_{i}_{yy}',box(0,yy,-24,350,24,24).rotate((0,0,0),(0,1,0),-15).translate((120,0,z)))
    rail_x=(A-T)/2
    add('G_rail',cq.Solid.makeCylinder(13,D+2-T,cq.Vector(rail_x,T,1910),cq.Vector(0,1,0)),'metal')
    for i,yy in enumerate([230,470,710]):
        pts=[(rail_x-220,yy,1710),(rail_x,yy,1820),(rail_x+220,yy,1710)]
        for j,(a,b) in enumerate([(pts[0],pts[1]),(pts[1],pts[2]),(pts[2],pts[0]),(pts[1],(rail_x,yy,1910))]):
            v=cq.Vector(*b)-cq.Vector(*a)
            add(f'illustrative_hanger_{i}_{j}',cq.Solid.makeCylinder(2,v.Length,cq.Vector(*a),v.normalized()),'metal','illustration')
    x=A
    for n,w in enumerate(widths[1:-1]):
        for dx,tag in [(0,'L'),(w-T,'R')]: add(f'M{n}_{tag}',box(x+dx,0,0,T,D,H))
        for z in [0,H-T]: add(f'M{n}_horizontal_{z}',box(x+T,B,z,w-2*T,D-B,T))
        add(f'M{n}_back',box(x+T,0,T,w-2*T,B,H-2*T),'back')
        for z in [460,920,1380,1840]: add(f'M{n}_shelf_{z}',box(x+T+1,B+1,z,w-2*T-2,D-B-4,T),'wood','shelves')
        x+=w
    # Bicycle bay has no intermediate shelf or front mullion.
    ew=widths[-1]; cutx=p['corner_along_back']; cuty=p['corner_out_from_back']; bw=ew-cutx
    foot=[(T,B),(bw-12,B),(ew-T,cuty+8),(ew-T,D),(T,D)]
    for z in [0,H-T]: add('E_horizontal_'+str(z),cq.Workplane('XY').polyline(foot).close().extrude(T).translate((x,0,z)).val())
    add('E_left',box(x,0,0,T,D,H)); add('E_back',box(x+T,0,0,bw-T,B,H),'back')
    length=math.hypot(cutx,cuty); dx=-cuty/length*T; dy=cutx/length*T
    add('E_slanted',cq.Workplane('XY').polyline([(bw,0),(ew,cuty),(ew+dx,cuty+dy),(bw+dx,dy)]).close().extrude(H).translate((x,0,0)).val())
    add('E_right',box(x+ew-T,cuty,0,T,D-cuty,H))
    add('head_front',box(0,940,H+3,L,18,C-H-3),'paint','infill')
    add('head_west',box(0,0,H+3,18,940,C-H-3),'paint','infill')
    # Overlay door division follows each box. A 500 mm bay gets one door;
    # wider boxes get two. These are NOT 850/1000 mm-wide single leaves.
    x=A
    for n,w in enumerate(widths[1:]):
        count=1 if w<=550 else 2
        for i in range(count):
            dw=w/count
            add(f'door_{n}_{i}',box(x+i*dw+1.5,D+2,3,dw-3,18,H-6),'front','doors')
        x+=w
    # Recessed/edge pulls are not engineered yet; omitted for the wall-face study.
    return [dict(v,shape=v['shape'].mirror('XZ')) for v in parts]

def save_image(im,path):
    # Compact portable PNGs; validate full decode before writing.
    buf=io.BytesIO(); im.convert('RGB').quantize(colors=160).save(buf,format='PNG',optimize=True)
    Image.open(io.BytesIO(buf.getvalue())).load(); path.write_bytes(buf.getvalue())

def plate(path, title, subtitle):
    im=Image.open(path).convert('RGB')
    cv=Image.new('RGB',(im.width,im.height+125),'#f4f1eb'); cv.paste(im,(0,100))
    dr=ImageDraw.Draw(cv); dr.text((25,15),title,font=ft(26,True),fill='#263a31')
    dr.text((25,56),subtitle,font=ft(18),fill='#526158')
    dr.text((25,cv.height-24),'CAD v0.7 · layoutstudie · beslag og cykelpasform ikke fastlagt',font=ft(14),fill='#526158')
    save_image(cv,path)

def plan_panel(case, data):
    widths=data['widths']; s=.30; ox=75; oy=85
    P=lambda x,y:(round(ox+x*s),round(oy+y*s))
    cv=Image.new('RGB',(960,510),'#f4f1eb'); dr=ImageDraw.Draw(cv)
    dr.text((30,16),f"{case}  /  "+' + '.join(str(w//10) for w in widths)+' cm',font=ft(25,True),fill='#263a31')
    cx=p['corner_along_back']; cy=p['corner_out_from_back']; xb=sum(widths[:-1])
    outline=[P(0,0),P(L-cx,0),P(L,cy),P(L,1000),P(0,1000)]
    dr.polygon(outline,fill='#dbc9ac',outline='#263a31',width=2)
    dr.polygon([P(xb,0),P(L-cx,0),P(L,cy),P(L,1000),P(xb,1000)],fill='#a6b19d',outline='#263a31',width=2)
    x=0
    for i,w in enumerate(widths):
        if i>0:
            for xx in [x,x+18]: dr.line([P(xx,0),P(xx,980)],fill='#263a31',width=2)
        labels=['Garderobe','Opbevaring','Opbevaring','Cykel?']
        dr.text(P(x+w/2,650),labels[i],font=ft(16),fill='#263a31',anchor='mm')
        dr.text(P(x+w/2,1100),str(w//10)+' cm',font=ft(19,True),fill='#263a31',anchor='mm')
        x+=w
    dr.text((18,245),'←',font=ft(25),fill='#263a31')
    dr.text((75,60),'Bagvæg',font=ft(15),fill='#526158')
    dr.text((685,60),'Hjørne: 28 × 34 cm',font=ft(15),fill='#526158')
    clear=(widths[-1]-2*T)/10
    dr.text((75,445),f'Front mod rummet. Cykelfag: {clear:g} cm mellem siderne før beslag.',font=ft(18),fill='#263a31')
    dr.text((75,477),'Alle bredder er udvendige. Cyklen er ikke opmålt i oprejst position.',font=ft(16),fill='#526158')
    return cv

if __name__=='__main__':
    plan=Image.new('RGB',(960,1530),'#f4f1eb')
    comparison=Image.new('RGB',(1500,1260),'#f4f1eb')
    dr=ImageDraw.Draw(comparison)
    dr.text((35,20),'Én væg — tre forskellige fordelinger',font=ft(32,True),fill='#263a31')
    dr.text((35,66),'270 cm samlet · garderoben åbner fra venstre side · cykel længst til højre',font=ft(21),fill='#526158')
    summary={}
    for j,(case,data) in enumerate(p['layouts'].items()):
        items=build(data['widths']); asm=cq.Assembly(name='Cabinet_v07_'+case)
        for v in items:
            if v['group']!='illustration': asm.add(v['shape'],name=v['name'],color=cq.Color(*colors[v['kind']]))
        step=O/f'Cabinet_v07_{case}.step'; asm.export(str(step))
        # Keep STEP files together in a small downloadable zip for GitHub.
        render(f'Front_{case}.png',items,(1350,-11000,1275),(1350,-400,1275),1650,size=(900,1000))
        render(f'Inside_{case}.png',[v for v in items if v['group'] not in ['doors','ward_screen']],(-3400,-10500,3200),(1300,-450,1250),1800,size=(900,1000))
        front=Image.open(O/f'Front_{case}.png').convert('RGB'); front.thumbnail((490,780))
        opened=Image.open(O/f'Inside_{case}.png').convert('RGB'); opened.thumbnail((490,420))
        x=15+j*500; comparison.paste(front,(x,175)); comparison.paste(opened,(x+55,775))
        dr.text((x+15,120),case+'  /  '+' + '.join(str(w//10) for w in data['widths'])+' cm',font=ft(23,True),fill='#263a31')
        dr.text((x+15,155),data['note'],font=ft(17),fill='#526158')
        for kind in ['Front','Inside']:
            plate(O/f'{kind}_{case}.png',case+'  /  '+data['title'],' + '.join(str(w//10) for w in data['widths'])+' cm, fra venstre mod højre')
        plan.paste(plan_panel(case,data),(0,j*510))
        summary[case]={'widths_mm':data['widths'],'bike_clear_width_before_fittings_mm':data['widths'][-1]-2*T,'valid_solids':len(items),'bicycle_fit_verified':False}
    dr.text((35,1225),'Samme enkle træfront i alle tre. Topinddækning i vægfarve. Ingen fronttype er valgt endnu.',font=ft(19),fill='#526158')
    save_image(comparison,O/'Layout_Comparison_v07.png')
    save_image(plan,O/'Plan_Comparison_v07.png')
    with zipfile.ZipFile(O/'Cabinet_STEP_v07.zip','w',zipfile.ZIP_DEFLATED) as archive:
        for case in p['layouts']: archive.write(O/f'Cabinet_v07_{case}.step',f'Cabinet_v07_{case}.step')
    (O/'validation.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps(summary,indent=2),flush=True)
