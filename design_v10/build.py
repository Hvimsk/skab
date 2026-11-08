"""Three bicycle-storage concepts with one full-width door per closed bay.

Real CadQuery solids and VTK renders. The L-shaped bicycle box is assembled
separately; the neighbouring ordinary box is 600 mm deep. No hardware is
invented to imply an engineered rack or a verified insertion path.
"""
from pathlib import Path
import sys, importlib.util, json, math, zipfile
import numpy as np
from scipy.spatial import ConvexHull
import cadquery as cq
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'design_v08'))
sys.path.insert(0,str(ROOT/'design_v09'))
from bicycle import make_bicycle
from handles import add_handles
from fit import P, analyse
spec = importlib.util.spec_from_file_location('surface_v08',ROOT/'design_v08'/'build.py')
M = importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
G = M.G
O = ROOT/'deliverables'/'v10';O.mkdir(parents=True,exist_ok=True);G.O=O
G.colors.update(front=(.57,.43,.29),handle_wood=(.60,.46,.32))
G.wood_texture = M.grain_texture()
render_source = (ROOT/'design_v07'/'render_functions.py').read_text()
exec(render_source.replace("['doors','ward_screen']","['doors','ward_screen','handle_study']"),G.__dict__)
F = lambda n,b=False: ImageFont.truetype(G.bold if b else G.font,n)
T=18;H=2300

def build_case(c, fit):
    widths=c['widths_mm']; left=2700-widths[-1]; rear_left=left-c['rear_pocket_width_mm']
    D=c['bike_depth_mm']-20; pocket=c['rear_pocket_width_mm']
    items=[v for v in G.build(widths) if not v['name'].startswith('E_') and v['group']!='doors']
    def add(name,shape,kind='wood',group='cabinet'):
        assert shape.isValid(),name
        items.append(dict(name=name,shape=shape,kind=kind,group=group))
    if pocket:
        items[:]=[v for v in items if not v['name'].startswith('M1_')]
        x=sum(widths[:2]);w=widths[2]
        for xx,tag in [(x,'L'),(x+w-T,'R')]:add('M1_'+tag,G.box(xx,-980,0,T,600,H))
        add('M1_back',G.box(x+T,-389,T,w-2*T,9,H-2*T),'back')
        for z in [0,H-T]:add('M1_horizontal_'+str(z),G.box(x+T,-980,z,w-2*T,591,T))
        for z in [460,920,1380,1840]:add('M1_shelf_'+str(z),G.box(x+T+1,-976,z,w-2*T-2,586,T),'wood','shelves')
        add('E_left_front',G.box(left,-D,0,T,D-362,H))
        add('E_left_rear',G.box(rear_left,-362,0,T,362,H))
        add('E_return',G.box(rear_left,-380,0,pocket,T,H))
    else:
        add('E_left',G.box(left,-D,0,T,D,H))
    add('E_back',G.box(rear_left+T,-9,0,2420-rear_left-T,9,H),'back')
    normal=math.hypot(280,340);dx=-340/normal*T;dy=-280/normal*T
    add('E_slanted',cq.Workplane('XY').polyline([(2420,0),(2700,-340),(2700+dx,-340+dy),(2420+dx,dy)]).close().extrude(H).val())
    add('E_right',G.box(2682,-D,0,T,D-340,H))
    xs=(340*2420+280*9-T*normal)/340
    ys=(340*2420-340*2682-T*normal)/280
    foot=[(rear_left+T,-9),(xs,-9),(2682,ys),(2682,-D),(left+T,-D)]
    if pocket:foot.extend([(left+T,-362),(rear_left+T,-362)])
    for z in [0,H-T]:add('E_horizontal_'+str(z),cq.Workplane('XY').polyline(foot).close().extrude(T).translate((0,0,z)).val())
    if D!=980:
        items[:]=[v for v in items if v['name']!='head_front']
        add('head_front',G.box(0,-958,H+3,left,18,247),'paint','infill')
        add('head_bike_front',G.box(left,-D+22,H+3,2700-left,18,247),'paint','infill')
        add('head_bike_return',G.box(left,-D+40,H+3,18,D-980+18,247),'paint','infill')
    x=widths[0]
    for n,w in enumerate(widths[1:]):
        door_depth=c['bike_depth_mm'] if n==2 else 1000
        add(f'door_{n}_0',G.box(x+1.5,-door_depth,3,w-3,18,H-6),'front','doors')
        x+=w
    items=add_handles(items)
    if D!=980:
        items=[dict(v,shape=v['shape'].translate((0,-(D-980),0)))
               if v['group']=='handle_study' and v['name'].startswith('door_2_') else v for v in items]
    bike=[dict(v,shape=v['shape'].rotate((0,0,0),(0,0,1),fit['yaw_degrees']).translate(tuple(fit['translation_mm'])))
          for v in make_bicycle(P['bicycle_model'])]
    return items,bike

def verify(items,bike):
    """Check actual B-rep intersections, including closed doors and stepped side.

    Positive clearances from the sampled footprint are also reported. The
    intersection check avoids relying only on convex-hull/point containment.
    """
    overlaps=[];checks=0
    for a in bike:
        ba=a['shape'].BoundingBox()
        for b in items:
            bb=b['shape'].BoundingBox()
            if any(getattr(ba,k+'max') <= getattr(bb,k+'min') or getattr(bb,k+'max') <= getattr(ba,k+'min') for k in 'xyz'):continue
            checks+=1
            vol=a['shape'].intersect(b['shape']).Volume()
            if vol>0.01:overlaps.append([a['name'],b['name'],vol])
    assert not overlaps,overlaps
    assert sum(v['group']=='doors' for v in items)==3
    assert sum(v['group']=='ward_screen' for v in items)==1
    assert all(v['shape'].isValid() for v in items+bike)
    return {'solid_intersections_checked':checks,'bicycle_cabinet_overlap_mm3':0,
            'closed_door_count':3,'fixed_wardrobe_screen_count':1,
            'valid_solids':len(items)+len(bike)}

def project(draw,parts,xy,colours):
    for v in parts:
        verts,tris=v['shape'].tessellate(1,.16)
        coords=[xy(p.x,p.y) for p in verts]
        for a,b,c in tris:draw.polygon([coords[a],coords[b],coords[c]],fill=colours(v))

def plan_comparison(models,analysis):
    canvas=Image.new('RGB',(1800,1120),'#f4f1eb');dc=ImageDraw.Draw(canvas)
    dc.text((35,22),'Tre måder at give cyklen plads',font=F(34,True),fill='#263a31')
    dc.text((35,74),'Set ovenfra · 102 cm oprejst dybde / 46 cm styr · hjørnet på 28 × 34 cm er bevaret',font=F(23),fill='#526158')
    subtitles={'pocket':['Plan front · 65 cm cykellåge','20 cm ekstra bredde bag naboen'],
               'wide':['Plan front · 85 cm cykellåge','Bredere fag, enklere kasse'],
               'deeper':['65 cm cykellåge · 108 cm dybde','Kun cykelfaget rykker 8 cm frem']}
    notes={'pocket':['Nabofaget har en 60 cm dyb kasse.','Cykelkassen får en L-form bagtil.','Front: 60 / 75 / 70 / 65 cm'],
           'wide':['Giver plads til en større drejevinkel.','Mindre plads til almindelig opbevaring.','Front: 60 / 70 / 55 / 85 cm'],
           'deeper':['Bevarer mere bredde til opbevaring.','Kræver 8 cm ekstra ud i rummet.','Front: 60 / 75 / 70 / 65 cm']}
    for i,(key,(items,bike)) in enumerate(models.items()):
        c=P['cases'][key];f=analysis['cases'][key]
        panel=Image.new('RGB',(600,955),'#f4f1eb');d=ImageDraw.Draw(panel)
        d.text((25,15),'ABC'[i]+'  '+subtitles[key][0],font=F(23,True),fill='#263a31')
        d.text((25,52),subtitles[key][1],font=F(21),fill='#526158')
        s=.34;xy=lambda x,y:(25+(x-1200)*s,145-y*s)
        # Grey outlines show the actual vertical solids. Tops and shelves are
        # deliberately excluded so this is an all-height occupancy projection.
        if key=='pocket':
            d.polygon([xy(1850,-362),xy(2050,-362),xy(2050,-9),xy(1850,-9)],fill='#c7d8bb')
        wallparts=[v for v in items if v['group']=='cabinet' and v['shape'].BoundingBox().zlen>2200]
        project(d,wallparts,xy,lambda v:'#aa8b68')
        project(d,bike,xy,lambda v:'#8e958f' if v['kind']=='spoke' else '#313c35')
        project(d,[v for v in items if v['group']=='doors'],xy,lambda v:'#806045')
        d.text((290,112),'Bagvæg',anchor='mm',font=F(18),fill='#526158')
        d.text((290,565),'Låger mod rummet',anchor='mm',font=F(18),fill='#526158')
        d.text((25,620),f"Cyklen drejet {f['yaw_degrees']:g}°",font=F(25,True),fill='#263a31')
        d.text((25,664),f"Mindste afstand i modellen: ca. {f['minimum_clearance_mm']:.0f} mm",font=F(20),fill='#526158')
        for n,line in enumerate(notes[key]):d.text((25,725+36*n),line,font=F(21),fill='#263a31')
        canvas.paste(panel,(i*600,135))
        if i:dc.line((i*600,140,i*600,1050),fill='#d1cbbf',width=2)
    dc.text((35,1070),'CAD v0.10 · statisk model med lukkede låger · cykelholder, hængsler og indføring er endnu ikke afprøvet',font=F(21),fill='#526158')
    M.save(canvas,O/'Bicycle_Options_Plan_v10.png')

def render_primary(items,bike):
    G.render('_closed.png',items+bike,(-1300,-10000,2950),(1350,-430,1250),1690,size=(1050,1100))
    opened=[v for v in items if not v['name'].startswith('door_2_')]
    G.render('_bike.png',opened+bike,(-700,-10000,2950),(1350,-430,1250),1690,size=(1050,1100))
    cv=Image.new('RGB',(1600,1080),'#f4f1eb');d=ImageDraw.Draw(cv)
    d.text((35,24),'Forslag A · rolig front, cyklen skråt bagved',font=F(34,True),fill='#263a31')
    d.text((35,76),'60 / 75 / 70 / 65 cm · én låge pr. lukket fag · sidevendt entrégarderobe til venstre',font=F(22),fill='#526158')
    for i,name in enumerate(['_closed.png','_bike.png']):
        im=Image.open(O/name).convert('RGB');im.thumbnail((790,825));cv.paste(im,(i*800+5,170))
    d.text((35,132),'Tre låger + fast garderobeskærm',font=F(25,True),fill='#263a31')
    d.text((835,132),'Cykellågen skjult',font=F(25,True),fill='#263a31')
    d.text((35,1035),'Samme CAD-model i begge visninger · cyklen er inde bag den lukkede låge · ophæng er ikke projekteret',font=F(20),fill='#526158')
    M.save(cv,O/'Cabinet_One_Door_Per_Bay_v10.png')
    cut=[v for v in items if v['name'].startswith('E_') and v['name'] not in ['E_right','E_slanted','E_horizontal_2282']]
    G.render('_cutaway.png',cut+bike,(3950,-4300,3550),(2220,-440,1120),1320,size=(1000,1150),room=False)
    im=Image.open(O/'_cutaway.png').convert('RGB');cv=Image.new('RGB',(1000,1300),'#f4f1eb');cv.paste(im,(0,110));d=ImageDraw.Draw(cv)
    d.text((28,20),'Cykelkassen får en lomme bagtil',font=F(31,True),fill='#263a31')
    d.text((28,65),'65 cm foran · 85 cm bagtil · 100 cm til lukket låge',font=F(22),fill='#526158')
    d.text((28,1267),'Top, højre side, skrå bagplade og låge skjult. CAD-pladsstudie.',font=F(19),fill='#526158')
    M.save(cv,O/'Bicycle_Pocket_Cutaway_v10.png')
    for name in ['_closed.png','_bike.png','_cutaway.png']:(O/name).unlink()

if __name__=='__main__':
    analysis=analyse();models={}
    for key,c in P['cases'].items():
        items,bike=build_case(c,analysis['cases'][key]);models[key]=(items,bike)
        analysis['cases'][key]['cad_validation']=verify(items,bike)
        asm=cq.Assembly(name='Cabinet_v10_'+key)
        for v in items+bike:
            if v['group']!='illustration':asm.add(v['shape'],name=v['name'],color=cq.Color(*G.colors[v['kind']]))
        asm.export(str(O/f'Cabinet_v10_{key}.step'))
        print(key,analysis['cases'][key]['minimum_clearance_mm'],analysis['cases'][key]['cad_validation'],flush=True)
    plan_comparison(models,analysis)
    render_primary(*models['pocket'])
    with zipfile.ZipFile(O/'Cabinet_Bicycle_Options_STEP_v10.zip','w',zipfile.ZIP_DEFLATED) as z:
        for key in models:z.write(O/f'Cabinet_v10_{key}.step',f'Cabinet_v10_{key}.step')
    (O/'fit_analysis.json').write_text(json.dumps(analysis,indent=2)+'\n')
    for path in O.glob('*.png'):Image.open(path).load()
    print('All three CAD models and three PNGs validated.',flush=True)
