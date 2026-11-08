"""CAD principle detail, not a revised complete cabinet or sizing calculation."""
from pathlib import Path
import importlib.util,io,json,zipfile
import cadquery as cq
from PIL import Image,ImageDraw
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('cad_v07',ROOT/'design_v07'/'build.py')
G=importlib.util.module_from_spec(spec);spec.loader.exec_module(G)
O=ROOT/'deliverables'/'construction_v12';O.mkdir(parents=True,exist_ok=True);G.O=O
G.colors.update(frame=(.64,.27,.15),cleat=(.19,.40,.53),plinth=(.47,.37,.25),pack=(.14,.17,.18),wall=(.73,.69,.61))
items=[]
def add(n,s,k):
    assert s.isValid(),n
    items.append(dict(name=n,shape=s,kind=k,group='detail'))
def block(n,x,y,z,w,d,h,k):add(n,G.box(x,y,z,w,d,h),k)
# Demonstration module only: 700 x 500 x 900, NOT a full cabinet height.
# Packing represented as blocks; actual wedge system and floor fall unselected.
for x in [0,327.5,655]:
    for y in [-500,-45]:block(f'packing_{x}_{y}',x,y,0,45,45,8,'pack')
for x in [0,327.5,655]:block(f'plinth_cross_{x}',x,-455,8,45,410,45,'plinth')
for y in [-500,-45]:block(f'plinth_rail_{y}',0,y,8,700,45,45,'plinth')
block('floor_panel_example_18',0,-500,53,700,500,18,'wood')
# One shared divider shown. Front upright/top/bottom bars follow the red sketch.
block('divider',0,-500,71,18,500,810,'wood')
for x in [18,637]:
    block(f'front_post_{x}',x,-500,116,45,45,720,'frame')
    for z in [71,836]:block(f'depth_rail_{x}_{z}',x,-500,z,45,461,45,'frame')
    block(f'wall_batten_{x}',x,-30,71,45,30,810,'cleat')
for z in [71,836]:block(f'back_horizontal_{z}',63,-30,z,574,30,45,'cleat')
block('top_panel',0,-500,881,700,500,18,'wood')
block('removable_back',20,-39,73,660,9,806,'back')
block('brick_wall_symbol',-50,0,0,800,60,940,'wall')
# Conceptual screws: heads towards room, shafts into timber. Not a screw schedule.
for x in [40.5,659.5]:
    for z in [150,450,780]:
        add(f'back_screw_{x}_{z}',cq.Solid.makeCylinder(1.6,25,cq.Vector(x,-40,z),cq.Vector(0,1,0)),'metal')
        add(f'back_screw_head_{x}_{z}',cq.Solid.makeCylinder(4,1,cq.Vector(x,-40,z),cq.Vector(0,1,0)),'metal')

def save(im,path):
    b=io.BytesIO();im.convert('RGB').quantize(colors=160).save(b,format='PNG',optimize=True)
    data=b.getvalue()
    with path.open('wb') as f:
        for i in range(0,len(data),65536):f.write(data[i:i+65536])
    Image.open(path).load()

if __name__=='__main__':
    visible=[v for v in items if v['name']!='removable_back' and not v['name'].startswith('back_screw')]
    G.render('_frame.png',visible,(-1250,-1950,1450),(320,-200,445),700,size=(850,1000),room=False)
    cv=Image.new('RGB',(1500,1140),'#f4f1eb');d=ImageDraw.Draw(cv)
    d.text((32,23),'Sokkel, stolper og bagplade monteret indefra',font=G.ft(32,True),fill='#263a31')
    d.text((32,75),'CAD-principudsnit · samlingsidé, ikke færdig dimensionering eller skæreliste',font=G.ft(21),fill='#526158')
    im=Image.open(O/'_frame.png').convert('RGB');im.thumbnail((800,850));cv.paste(im,(0,130))
    d.text((35,995),'Rødbrun: dit skelet · blå: bagpladens lægter',font=G.ft(21,True),fill='#263a31')
    d.text((35,1034),'Bagpladen er skjult her, så lægterne kan ses.',font=G.ft(20),fill='#526158')
    d.text((820,150),'Bagpladen set ovenfra',font=G.ft(27,True),fill='#263a31')
    # Exact orthographic projection of a small CAD detail at 2.4 px/mm.
    ox=825;oy=405;s=2.4
    xy=lambda x,y:(ox+x*s,oy-y*s)
    detail=[('Murværk',G.box(0,0,0,230,60,200),'#b9b0a0'),
            ('Lægte',G.box(30,-30,0,45,30,200),'#3b758c'),
            ('Bagplade',G.box(0,-39,0,230,9,200),'#cfb58f')]
    for n,shape,color in detail:
        b=shape.BoundingBox();d.rectangle([xy(b.xmin,b.ymax),xy(b.xmax,b.ymin)],fill=color,outline='#3a413a',width=2)
    d.text(xy(115,30),'Massiv mursten',font=G.ft(20,True),anchor='mm',fill='#263a31')
    d.text(xy(52.5,-15),'Lægte',font=G.ft(17,True),anchor='mm',fill='white')
    # Screw through plywood into the batten, viewed in plan.
    sx=52.5;d.rectangle([xy(sx-1.6,-10),xy(sx+1.6,-40)],fill='#2e342f')
    d.line([xy(sx-4,-40),xy(sx+4,-40)],fill='#2e342f',width=4)
    d.line([xy(sx,-90),xy(sx,-48)],fill='#a64e2d',width=4)
    tip=xy(sx,-48);d.polygon([tip,(tip[0]-8,tip[1]+15),(tip[0]+8,tip[1]+15)],fill='#a64e2d')
    d.text((1020,520),'9 mm bagplade vist',font=G.ft(21,True),fill='#263a31')
    d.text((825,650),'Skru herfra — inde fra skabet',font=G.ft(24,True),fill='#a64e2d')
    lines=['1. Ret lægterne ind i samme plan.','2. Læg bagpladen op mod lægterne.',
           '3. Skru gennem pladen ind i træet.','4. Montér hylder og låger bagefter.']
    for i,line in enumerate(lines):d.text((825,725+i*45),line,font=G.ft(21),fill='#263a31')
    d.text((825,955),'Kanter og pladesamlinger skal have støtte.',font=G.ft(20),fill='#526158')
    d.text((825,996),'Sokkel vist 45 mm + opklodsning.',font=G.ft(20),fill='#526158')
    d.text((825,1032),'Bund vist 18 mm; tykkelse er ikke valgt.',font=G.ft(20),fill='#526158')
    d.text((32,1100),'Vægankre, samlingsbeslag, skrueafstande og bæreevne er ikke dimensioneret. Fuldt skab: stadig v0.11.',font=G.ft(18),fill='#526158')
    save(cv,O/'Back_Panel_Construction_v12.png');(O/'_frame.png').unlink()
    asm=cq.Assembly(name='Frame_back_panel_concept_v12')
    for v in items:asm.add(v['shape'],name=v['name'],color=cq.Color(*G.colors[v['kind']]))
    path=O/'Frame_Back_Panel_v12.step';asm.export(str(path))
    with zipfile.ZipFile(O/'Frame_Back_Panel_STEP_v12.zip','w',zipfile.ZIP_DEFLATED) as z:z.write(path,path.name)
    data={'scope':'isolated principle detail; not integrated with bicycle or full cabinet',
          'wall':'solid brick per user','user_plinth_height_range_mm':[40,50],
          'illustrative_dimensions_mm':{'plinth_frame_height':45,'packing':8,'bottom':18,'back':9,'rear_batten_depth':30,'post':45},
          'valid_solids':len(items),'structural_design_verified':False,'full_cabinet_clearances_rechecked':False}
    (O/'detail_status.json').write_text(json.dumps(data,indent=2)+'\n');print(json.dumps(data),flush=True)
