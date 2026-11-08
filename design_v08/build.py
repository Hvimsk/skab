"""CAD surface studies and an explicitly approximate bicycle in the right bay."""
from pathlib import Path
import importlib.util, json, io, math, zipfile
import numpy as np
import cadquery as cq
import vtk
from vtk.util.numpy_support import vtk_to_numpy
from PIL import Image, ImageDraw, ImageFont
from bicycle import make_bicycle, place_in_bay, sampled_vertices

ROOT=Path(__file__).resolve().parents[1]
O=ROOT/'deliverables'/'v08'; O.mkdir(parents=True,exist_ok=True)
p=json.loads((Path(__file__).parent/'parameters.json').read_text())
spec=importlib.util.spec_from_file_location('cabinet_v07',ROOT/'design_v07'/'build.py')
G=importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
G.O=O
G.colors.update({'bike_frame':(.10,.115,.105),'tyre':(.045,.047,.044),
                 'alloy':(.46,.47,.44),'spoke':(.48,.48,.44),
                 'paint':(.31,.32,.27),'floor':(.58,.46,.32)})
cabinet=G.build(p['widths_mm'])
bike,validation=place_in_bay(make_bicycle(p['bicycle']),sum(p['widths_mm'][:-1]),G.L,G.D,
                            G.p['corner_along_back'],G.p['corner_out_from_back'])
validation.update({'yaw_degrees':p['bicycle']['placement_yaw_degrees'],
                   'confirmed_bike_dimensions_mm':{'handlebar_max_width':500,'saddle_riding_height':980},
                   'unmeasured_model_dimensions_mm':{'wheel_diameter':710,'wheelbase':1040,'pedal_width':360},
                   'bicycle_solids':len(bike),'finish_not_calibrated':True})
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def ft(n,b=False): return ImageFont.truetype(bold if b else font,n)

def grain_texture(walnut=False):
    # Procedural non-calibrated wood grain; not a photograph or product swatch.
    width,height=512,2048; tex=vtk.vtkImageData();tex.SetDimensions(width,height,1)
    tex.AllocateScalars(vtk.VTK_UNSIGNED_CHAR,3)
    x=np.linspace(0,1,width)[None,:]; z=np.linspace(0,1,height)[:,None]
    wave=x+.028*np.sin(z*8+x*7)+.016*np.sin(z*19+x*17)
    base=.91+.025*np.sin(2*np.pi*wave*27)+.017*np.sin(2*np.pi*wave*73)
    # Broad, gently changing figure rather than uniform straight stripes.
    figure=np.sin(2*np.pi*(wave*9+.09*np.sin(z*11)))
    base+= (.045 if walnut else .025)*figure
    rng=np.random.default_rng(81)
    base+=rng.normal(0,.006,(height,width))
    arr=vtk_to_numpy(tex.GetPointData().GetScalars()).reshape(height,width,3)
    arr[:]=np.clip(base[:,:,None]*255,0,255).astype(np.uint8)
    return tex

def save(im,path):
    buf=io.BytesIO();im.convert('RGB').quantize(colors=192).save(buf,format='PNG',optimize=True)
    data=buf.getvalue();Image.open(io.BytesIO(data)).load()
    with path.open('wb') as out:
        for offset in range(0,len(data),65536): out.write(data[offset:offset+65536])
    assert path.stat().st_size==len(data)
    Image.open(path).load()

def plate(path,title,subtitle,footer):
    im=Image.open(path).convert('RGB'); cv=Image.new('RGB',(im.width,im.height+135),'#f4f1eb')
    cv.paste(im,(0,100));d=ImageDraw.Draw(cv)
    d.text((28,18),title,font=ft(30,True),fill='#263a31')
    d.text((28,62),subtitle,font=ft(18),fill='#526158')
    d.text((28,cv.height-25),footer,font=ft(16),fill='#526158');save(cv,path)

def export(name,items):
    asm=cq.Assembly(name=name)
    for v in items:
        assert v['shape'].isValid(),v['name']
        if v['group']!='illustration':asm.add(v['shape'],name=v['name'],color=cq.Color(*G.colors[v['kind']]))
    asm.export(str(O/(name+'.step')))

def plan():
    # Exact sampled footprint of the approximate CAD bicycle, projected from all heights.
    left=sum(p['widths_mm'][:-1]); right=G.L; cutx=280;cuty=340
    s=.65; ox=185; oy=140
    P=lambda x,y:(ox+(x-left)*s,oy-y*s)
    cv=Image.new('RGB',(850,985),'#f4f1eb'); dr=ImageDraw.Draw(cv)
    dr.text((35,25),'Cyklen set ovenfra · 60 cm fag',font=ft(29,True),fill='#263a31')
    dr.text((35,75),'10° skråt · samlet aftryk fra alle højder',font=ft(20),fill='#526158')
    wall=[P(left,0),P(right-cutx,0),P(right,-cuty),P(right,-980),P(left,-980)]
    dr.polygon(wall,fill='#d9c8af',outline='#263a31',width=3)
    # Clear inner region including the inset chamfer.
    normal=math.hypot(cutx,cuty)
    xstart=(cuty*(right-cutx)+cutx*9-18*normal)/cuty
    yend=(cuty*(right-cutx)-cuty*(right-18)-18*normal)/cutx
    inner=[P(left+18,-9),P(xstart,-9),P(right-18,yend),P(right-18,-980),P(left+18,-980)]
    dr.polygon(inner,fill='#ece6da',outline='#526158',width=1)
    for v in bike:
        verts,tris=v['shape'].tessellate(1.0,.16)
        coords=[P(pt.x,pt.y) for pt in verts]
        col='#333c36' if v['kind']!='spoke' else '#88918a'
        for a,b,c in tris:
            beyond=min(verts[a].y,verts[b].y,verts[c].y)<-980
            dr.polygon([coords[a],coords[b],coords[c]],fill='#a84834' if beyond else col)
    dr.text((380,115),'Bagvæg',font=ft(18),anchor='mm',fill='#526158')
    dr.text((380,815),'Front / låger',font=ft(18),anchor='mm',fill='#526158')
    dr.text((35,865),f"Modellen rager {validation['model_protrusion_past_carcass_front_mm']:.0f} mm ud over kassefronten.",font=ft(20,True),fill='#a84834')
    dr.text((35,905),'Lukning af låger og faktisk cykelpasform er ikke afklaret.',font=ft(18),fill='#526158')
    dr.text((35,940),'Hjul, stel, pedaler og holder er endnu ikke opmålt.',font=ft(18),fill='#526158')
    save(cv,O/'Bike_Plan_v08.png')

if __name__=='__main__':
    comparison=Image.new('RGB',(1530,1300),'#f4f1eb');dr=ImageDraw.Draw(comparison)
    dr.text((35,23),'Eg eller valnød — samme skab, tre udtryk',font=ft(32,True),fill='#263a31')
    dr.text((35,72),'270 cm · 60 / 85 / 65 / 60 cm · overfladestudier og foreløbig cykelplacering',font=ft(21),fill='#526158')
    views={}
    for j,(key,finish) in enumerate(p['finishes'].items()):
        G.colors['front']=tuple(finish['front_rgb']);G.wood_texture=grain_texture(key=='walnut')
        closed=cabinet
        opened=[v for v in cabinet if not (v['group']=='doors' and v['name'].startswith('door_2_'))]+bike
        for tag,items in [('Closed',closed),('Bike',opened)]:
            name=f'{tag}_{key}.png'
            G.render(name,items,(-800,-9500,2850),(1350,-420,1250),1750,size=(1000,1050))
            im=Image.open(O/name).convert('RGB');im.thumbnail((495,520))
            comparison.paste(im,(15+j*510,185 if tag=='Closed' else 735))
            plate(O/name,finish['label']+' · '+('lukket front' if tag=='Closed' else 'med cykel'),
                  ('Uden cykel · ' if tag=='Closed' else 'Cykelfagets låger skjult · ')+finish['description'],
                  'CAD v0.8 · illustrative overflader og cykelmål · pasform ikke godkendt')
        dr.text((35+j*510,128),finish['label'],font=ft(27,True),fill='#263a31')
        dr.text((35+j*510,166),'Overflade · uden cykel',font=ft(15),fill='#526158')
        dr.text((35+j*510,710),'Cykel · låger skjult, lukning uafklaret',font=ft(15),fill='#526158')
        views[key]=opened
    dr.text((35,1262),'Cykelmodel med antagne stel-/hjulmål. Rager lidt frem: lukning af låger er ikke afklaret.',font=ft(19),fill='#526158')
    save(comparison,O/'Surface_Comparison_v08.png')
    # Close-up removes two side panels and top only for visibility; not a build change.
    G.colors['front']=tuple(p['finishes']['smoked_oak']['front_rgb']);G.wood_texture=grain_texture()
    cut=[v for v in views['smoked_oak'] if v['group']=='bicycle_illustration' or v['name'].startswith('E_')]
    cut=[v for v in cut if v['name'] not in ['E_right','E_slanted','E_horizontal_2282']]
    G.render('Bike_Closeup_v08.png',cut,(4100,-3600,2450),(2385,-450,1120),1280,size=(1050,1200),room=False)
    plate(O/'Bike_Closeup_v08.png','Din cykel som forenklet CAD-model','10° skråt i højre fag · forhjul opad · pasform uafklaret',
          'Top, højre side og låger skjult. Cykelholder og indføring er ikke projekteret.')
    export('Cabinet_Bicycle_v08',[v for v in cabinet if v['group']!='doors']+bike)
    with zipfile.ZipFile(O/'Cabinet_Bicycle_STEP_v08.zip','w',zipfile.ZIP_DEFLATED) as archive:
        archive.write(O/'Cabinet_Bicycle_v08.step','Cabinet_Bicycle_v08.step')
    plan();(O/'validation.json').write_text(json.dumps(validation,indent=2)+'\n')
    print(json.dumps(validation,indent=2),flush=True)
