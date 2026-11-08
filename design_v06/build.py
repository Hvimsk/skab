"""CAD v0.5: 2700 mm cabinet with 600 mm side-access alcove and four front studies."""
from pathlib import Path
import json,math
import numpy as np
import cadquery as cq
import vtk
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1];O=R/'output'/'v06';O.mkdir(parents=True,exist_ok=True)
p=json.loads((Path(__file__).parent/'parameters.json').read_text());T=p['panel'];H=p['height'];D=p['carcass_depth'];W=p['module_width'];B=p['back'];C=p['ceiling'];A=p['alcove_width'];L=p['overall_width']
colors={'wood':(.77,.63,.45),'front':(.76,.59,.38),'back':(.67,.55,.40),'paint':(.32,.35,.29),'paint_front':(.38,.42,.35),'metal':(.16,.15,.12),'floor':(.65,.56,.44),'dark':(.22,.25,.21)}
parts=[]
def box(x,y,z,w,d,h):return cq.Workplane('XY').box(w,d,h,centered=False).translate((x,y,z)).val()
def add(name,shape,kind='wood',group='cabinet'):parts.append(dict(name=name,shape=shape,kind=kind,group=group))
def module(x,prefix):
 for xx,tag in [(0,'L'),(W-T,'R')]:add(prefix+tag,box(x+xx,0,0,T,D,H))
 for z,tag in [(0,'bottom'),(H-T,'top')]:add(prefix+tag,box(x+T,B,z,W-2*T,D-B,T))
 add(prefix+'back',box(x+T,0,T,W-2*T,B,H-2*T),'back')
 for z in [460,920,1380,1840]:add(prefix+f'shelf{z}',box(x+T+1,B+1,z,W-2*T-2,D-B-4,T))
for i in range(2):module(A+i*W,'M'+str(i))
# Alcove opening west. 600 mm outside length, 582 mm clear depth for shoulders.
add('G_room_screen',box(0,982,0,A,18,H),'front','ward_screen')
add('G_back_side',box(0,0,0,A,18,H))
add('G_end',box(A-T,18,0,T,964,H))
for z in [0,H-T,2050]:add('G_horizontal'+str(z),box(0,18,z,A-T,964,T))
for i,z in enumerate([160,440]):
 add('G_shoes'+str(i),box(0,18,0,350,964,T).rotate((0,0,0),(0,1,0),-15).translate((120,0,z)))
 add('G_lip'+str(i),box(120,18,z,12,964,32))
 # Shaped shelf supports run up the sides of the alcove.
 for yy in [18,958]:add(f'G_support{i}_{yy}',box(0,yy,-24,350,24,24).rotate((0,0,0),(0,1,0),-15).translate((120,0,z)))
rail_x=(A-T)/2
add('G_rail',cq.Solid.makeCylinder(13,964,cq.Vector(rail_x,18,1910),cq.Vector(0,1,0)),'metal')
def rod(name,a,b,r=2):
 v=cq.Vector(*b)-cq.Vector(*a);add(name,cq.Solid.makeCylinder(r,v.Length,cq.Vector(*a),v.normalized()),'metal','illustration')
for i,yy in enumerate([230,470,710]):
 # 440 mm-wide schematic hangers show shoulder orientation only.
 pts=[(rail_x-220,yy,1710),(rail_x,yy,1820),(rail_x+220,yy,1710)]
 for j in range(3):rod(f'hanger{i}_{j}',pts[j],pts[(j+1)%3])
 rod(f'hanger{i}_neck',(rail_x,yy,1820),(rail_x,yy,1910))
# Local chamfer at back-right, not an angle across the whole cabinet depth.
x=A+2*W;ew=W;cutx=p['corner_along_back'];cuty=p['corner_out_from_back'];bw=ew-cutx
# Internal shelf outline follows the chamfer, with straight side continuing to front.
foot=[(T,B),(bw-12,B),(ew-T,cuty+8),(ew-T,D),(T,D)]
for z in [0,H-T]:add('E_horizontal'+str(z),cq.Workplane('XY').polyline(foot).close().extrude(T).translate((x,0,z)).val())
add('E_left',box(x,0,0,T,D,H));add('E_back',box(x+T,0,0,bw-T,B,H),'back')
l=math.hypot(cutx,cuty);dx=-cuty/l*T;dy=cutx/l*T
add('E_slanted',cq.Workplane('XY').polyline([(bw,0),(ew,cuty),(ew+dx,cuty+dy),(bw+dx,dy)]).close().extrude(H).translate((x,0,0)).val())
add('E_right_straight',box(x+ew-T,cuty,0,T,D-cuty,H))
add('painted_head_front',box(0,940,H+3,L,18,C-H-3),'paint','infill')
add('painted_head_west',box(0,0,H+3,18,940,C-H-3),'paint','infill')
base=parts[:]
def front_variant(style):
 global parts
 parts=base[:]
 for i in range(6):
  x=A+i*350+1.5;w=347;z=3;h=H-6;tag=f'{style}_door{i}'
  if style in ['A','C']:
   add(tag,box(x,982,z,w,18,h),'front' if style=='A' else 'paint_front','doors')
  elif style=='B':
   add(tag+'_panel',box(x,982,z,w,9,h),'back','doors')
   for xx in [x,x+w-42]:add(tag+'_stile'+str(xx),box(xx,991,z,42,9,h),'front','doors')
   for zz in [z,z+760,z+h-42]:add(tag+'_rail'+str(zz),box(x+42,991,zz,w-84,9,42),'front','doors')
  elif style=='D':
   add(tag+'_back',box(x,982,z,w,6,h),'dark','doors')
   n=11;gap=6;sw=(w-(n-1)*gap)/n
   for j in range(n):add(tag+f'_slat{j}',box(x+j*(sw+gap),988,z,sw,12,h),'front','doors')
  hx=x+w-24 if i%2==0 else x+18
  if style=='C':add(tag+'_pull',box(hx-5,1000,1000,16,24,300),'front','doors')
  else:add(tag+'_pull',box(hx,1000,1050,6,18,160),'metal','doors')
 # Convert south-facing facade to negative Y for a consistent plan/view orientation.
 return [dict(v,shape=v['shape'].mirror('XZ')) for v in parts]
# Subtle procedural wood grain used only as a render texture, not a material sample.
wood_texture=vtk.vtkImageData();wood_texture.SetDimensions(256,1024,1);wood_texture.AllocateScalars(vtk.VTK_UNSIGNED_CHAR,3)
from vtk.util.numpy_support import vtk_to_numpy
arr=vtk_to_numpy(wood_texture.GetPointData().GetScalars()).reshape((1024,256,3))
xx=np.linspace(0,1,256)[None,:];zz=np.linspace(0,1,1024)[:,None];grain=.98+.012*np.sin(xx*90+2*np.sin(zz*8))+.007*np.sin(xx*250+4*np.cos(zz*5))
arr[:]=np.clip(grain[:,:,None]*255,0,255).astype(np.uint8)
exec((Path(__file__).parent/'render_functions.py').read_text())

items=front_variant('A');asm=cq.Assembly(name='Cabinet_v06_bike_bay')
for v in items:
 assert v['shape'].isValid(),v['name']
 if v['group']!='illustration':asm.add(v['shape'],name=v['name'],color=cq.Color(*colors[v['kind']]))
asm.export(str(O/'Cabinet_v06.step'))
render('Cabinet_Bike_Bay_v06.png',[v for v in items if v['group'] not in ['doors','ward_screen']],(-3400,-10500,3200),(1300,-450,1250),1800,size=(1250,1350))
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
im=Image.open(O/'Cabinet_Bike_Bay_v06.png').convert('RGB');cv=Image.new('RGB',(1250,1500),'#f4f1eb');cv.paste(im,(0,125));dr=ImageDraw.Draw(cv)
dr.text((38,25),'Højre fag reserveret til cykel',font=ImageFont.truetype(bold,35),fill='#263a31')
dr.text((38,77),'Hjørne: 28 cm langs bagvæggen × 34 cm ud. Cykelpasform ikke afklaret.',font=ImageFont.truetype(font,22),fill='#526158')
dr.text((38,1470),'CAD v0.6 · 70 cm udvendigt fag / ca. 66 cm frit · låger og garderobeskærm skjult',font=ImageFont.truetype(font,20),fill='#526158');cv.save(O/'Cabinet_Bike_Bay_v06.png')
# Plan uses the same corrected footprint parameters as the CAD model.
section=cq.Workplane('XY').polyline([(0,0),(L-cutx,0),(L,-cuty),(L,-1000),(0,-1000)]).close().extrude(1).val()
# SVG plan drawn from the same footprint dimensions, with annotated reserved space.
scale=.36;ox=90;oy=110
P=lambda x,y:(ox+x*scale,oy+y*scale)
points=[P(0,0),P(L-cutx,0),P(L,cuty),P(L,1000),P(0,1000)]
svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="620" viewBox="0 0 1200 620"><rect width="1200" height="620" fill="#f4f1eb"/>', '<g font-family="DejaVu Sans,sans-serif" fill="#263a31"><text x="50" y="45" font-size="28" font-weight="bold">Set ovenfra · cykelfaget er foreløbigt</text>']
svg += ['<polygon points="'+ ' '.join(f'{x},{y}' for x,y in points)+'" fill="#d7c2a1" stroke="#263a31" stroke-width="3"/>']
bike=[P(2000,0),P(L-cutx,0),P(L,cuty),P(L,1000),P(2000,1000)]
svg+=['<polygon points="'+' '.join(f'{x},{y}' for x,y in bike)+'" fill="#a9b6a2" stroke="#263a31" stroke-width="2"/>']
for x in [600,1300,2000]:
 px,py=P(x,0);svg += [f'<line x1="{px}" y1="{py}" x2="{px}" y2="{P(x,1000)[1]}" stroke="#263a31" stroke-width="4"/>']
for x,label in [(300,'Garderobe'),(950,'Skab'),(1650,'Skab'),(2350,'Cykelfag?')]:
 px,py=P(x,700);svg += [f'<text x="{px}" y="{py}" text-anchor="middle" font-size="21">{label}</text>']
for x,w in [(0,600),(600,700),(1300,700),(2000,700)]:
 px,py=P(x+w/2,1100);svg += [f'<text x="{px}" y="{py}" text-anchor="middle" font-size="20">{w/10:.0f} cm</text>']
svg+=['<text x="530" y="575" font-size="22" text-anchor="middle">Front mod rummet · 270 cm samlet</text>', '<text x="900" y="85" font-size="20">28 cm</text>', '<text x="1080" y="180" font-size="20">34 cm</text>', '<text x="50" y="610" font-size="16">Yderkontur vist. Paneler, hængsler og cykelholder reducerer den frie plads. Cyklen er endnu ikke indtegnet.</text></g></svg>']
(O/'Cabinet_Plan_v06.svg').write_text(''.join(svg))
import subprocess
subprocess.run(['inkscape',str(O/'Cabinet_Plan_v06.svg'),'--export-type=png','--export-filename='+str(O/'Cabinet_Plan_v06.png')],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print('Corrected local corner and reserved empty bicycle bay; no fit claim.',flush=True)
