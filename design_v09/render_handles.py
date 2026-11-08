from pathlib import Path
import importlib.util,sys,zipfile
from PIL import Image,ImageDraw,ImageFont
import cadquery as cq
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'design_v08'))
from handles import add_handles
spec=importlib.util.spec_from_file_location('surface_v08',ROOT/'design_v08'/'build.py')
M=importlib.util.module_from_spec(spec);spec.loader.exec_module(M)
G=M.G;O=ROOT/'deliverables'/'v09';O.mkdir(exist_ok=True,parents=True);G.O=O
G.colors['front']=(.57,.43,.29);G.wood_texture=M.grain_texture()
G.colors['handle_wood']=(.60,.46,.32)
# Actual CAD feature edges make the slim matching timber handles legible.
render_source=(ROOT/'design_v07'/'render_functions.py').read_text()
exec(render_source.replace("['doors','ward_screen']","['doors','ward_screen','handle_study']"),G.__dict__)
items=add_handles(M.cabinet)
for p in items:assert p['shape'].isValid(),p['name']
G.render('Handles_Front_v09.png',items,(-2000,-10000,3000),(1350,-450,1250),1750,size=(1050,1150))
G.render('Handles_Detail_v09.png',[v for v in items if v['group'] in ['doors','handle_study']],
         (1700,-4100,1650),(1025,-1020,1120),440,size=(850,1000),room=False)
canvas=Image.new('RGB',(1500,1040),'#f4f1eb');d=ImageDraw.Draw(canvas)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
F=lambda n,b=False:ImageFont.truetype(bold if b else font,n)
d.text((35,25),'Lange trægreb med afrundede ender',font=F(32,True),fill='#263a31')
d.text((35,75),'Greb i samme træfarve som fronten · inspireret af dit referencebillede',font=F(21),fill='#526158')
im=Image.open(O/'Handles_Front_v09.png').convert('RGB');im.thumbnail((790,865));canvas.paste(im,(15,140))
im=Image.open(O/'Handles_Detail_v09.png').convert('RGB');im.thumbnail((650,805));canvas.paste(im,(830,155))
d.text((840,970),'Studie: 35 cm langt greb',font=F(21,True),fill='#263a31')
d.text((35,1010),'CAD v0.9 · grebstudie, ingen cykel i denne visning · fagfordeling fra v0.8 bevaret',font=F(18),fill='#526158')
M.save(canvas,O/'Handles_Study_v09.png')
for name in ['Handles_Front_v09.png','Handles_Detail_v09.png']:M.save(Image.open(O/name),O/name)
asm=cq.Assembly(name='Cabinet_Handles_v09')
for v in items:
    if v['group']!='illustration':asm.add(v['shape'],name=v['name'],color=cq.Color(*G.colors[v['kind']]))
step=O/'Cabinet_Handles_v09.step';asm.export(str(step))
with zipfile.ZipFile(O/'Cabinet_Handles_STEP_v09.zip','w',zipfile.ZIP_DEFLATED) as z:z.write(step,step.name)
print('Rendered and validated rounded timber handle study; existing layout retained.',flush=True)
