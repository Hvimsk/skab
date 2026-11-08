from pathlib import Path
import json,math
import cadquery as cq
import vtk
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1];O=R/'output'/'v04';O.mkdir(parents=True,exist_ok=True)
p=json.loads((Path(__file__).parent/'parameters.json').read_text());T=p['panel'];H=p['height'];D=p['carcass_depth'];W=p['module_width'];B=p['back'];C=p['ceiling']
parts=[]
colors={'wood':(.68,.49,.29),'front':(.64,.43,.24),'back':(.57,.43,.29),'paint':(.32,.35,.29),'metal':(.20,.18,.14),'floor':(.58,.48,.36)}
def box(x,y,z,w,d,h):return cq.Workplane('XY').box(w,d,h,centered=False).translate((x,y,z)).val()
def add(name,shape,kind='wood',group='cabinet'):parts.append(dict(name=name,shape=shape,kind=kind,group=group))
def module(x=0,prefix='M',shelves=True):
 start=len(parts)
 for xx,tag in [(0,'L'),(W-T,'R')]:add(prefix+tag,box(x+xx,0,0,T,D,H))
 for z,tag in [(0,'bottom'),(H-T,'top')]:add(prefix+tag,box(x+T,B,z,W-2*T,D-B,T))
 add(prefix+'back',box(x+T,0,T,W-2*T,B,H-2*T),'back')
 if shelves:
  for z in [460,920,1380,1840]:add(prefix+f'shelf{z}',box(x+T+1,B+1,z,W-2*T-2,D-B-4,T))
 for j in range(2):
  add(prefix+f'door{j}',box(x+j*W/2+1.5,D+2,3,W/2-3,18,H-6),'front','doors')
  add(prefix+f'pull{j}',box(x+(W/2-24 if j==0 else W/2+18),1000,1030,6,18,150),'metal','doors')
 return parts[start:]
for i in range(3):module(1000+i*W,'M'+str(i))
# Rectangular wardrobe: west-facing opening. Front screen towards living room.
add('G_room_screen',box(0,982,0,1000,18,H),'front','ward_screen')
add('G_back_side',box(0,0,0,1000,18,H))
add('G_end',box(982,18,0,18,964,H))
for z in [0,H-T,2050]:add('G_horizontal'+str(z),box(0,18,z,982,964,T))
# Shoe shelves rise away from entrance, along +x.
angle=math.radians(15)
for i,z in enumerate([160,440]):
 s=box(0,18,0,400,964,T).rotate((0,0,0),(0,1,0),-15).translate((180,0,z))
 add('G_shoes'+str(i),s)
 add('G_lip'+str(i),box(180,18,z,12,964,32))
add('G_rail',cq.Solid.makeCylinder(13,964,cq.Vector(500,18,1910),cq.Vector(0,1,0)),'metal')
# Tapered end shell: its own box, double side at junction.
x=3400;ew=1100;bw=500
poly=[(0,0),(bw,0),(ew,D),(0,D)]
for z in [0,600,1200,1800,H-T]:add('E_horizontal'+str(z),cq.Workplane('XY').polyline([(T,B),(bw-25,B),(ew-25,D),(T,D)]).close().extrude(T).translate((x,0,z)).val())
add('E_left',box(x,0,0,T,D,H)); add('E_back',box(x+T,0,0,bw-T,B,H),'back')
l=math.hypot(600,D);dx=-D/l*T;dy=600/l*T
add('E_slanted',cq.Workplane('XY').polyline([(bw,0),(ew,D),(ew+dx,D+dy),(bw+dx,dy)]).close().extrude(H).translate((x,0,0)).val())
for j in range(2):
 add('E_door'+str(j),box(x+j*ew/2+1.5,D+2,3,ew/2-3,18,H-6),'front','doors')
 add('E_pull'+str(j),box(x+(ew/2-24 if j==0 else ew/2+18),1000,1030,6,18,150),'metal','doors')
# Painted infill is installed after raising, not part of the lifting envelope.
add('painted_head_front',box(0,940,H+3,4500,18,C-H-3),'paint','infill')
add('painted_head_west',box(0,0,H+3,18,940,C-H-3),'paint','infill')
# World coordinates: front is south (-Y), wardrobe opening west (-X).
for v in parts:v['shape']=v['shape'].mirror('XZ')
assembly=cq.Assembly(name='Cabinet_v04')
for v in parts:
 assert v['shape'].isValid(),v['name']
 assembly.add(v['shape'],name=v['name'],color=cq.Color(*colors[v['kind']]))
assembly.export(str(O/'Cabinet_v04.step'))
# Convert exact CAD solids into triangles only for rendering.
def actor(v):
 verts,tris=v['shape'].tessellate(.7,.15);pts=vtk.vtkPoints();cells=vtk.vtkCellArray()
 for pt in verts:pts.InsertNextPoint(pt.x,pt.y,pt.z)
 for tri in tris:
  cells.InsertNextCell(3)
  for i in tri:cells.InsertCellPoint(i)
 mesh=vtk.vtkPolyData();mesh.SetPoints(pts);mesh.SetPolys(cells)
 norms=vtk.vtkPolyDataNormals();norms.SetInputData(mesh);norms.SetFeatureAngle(40);norms.Update()
 mapper=vtk.vtkPolyDataMapper();mapper.SetInputConnection(norms.GetOutputPort())
 a=vtk.vtkActor();a.SetMapper(mapper);pr=a.GetProperty();pr.SetColor(colors[v['kind']]);pr.SetAmbient(.38);pr.SetDiffuse(.72);pr.SetSpecular(.12);pr.SetSpecularPower(30)
 return a
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def caption(path,title,subtitle):
 im=Image.open(path).convert('RGB');canvas=Image.new('RGB',(im.width,im.height+150),'#f4f1eb');canvas.paste(im,(0,110));dr=ImageDraw.Draw(canvas);dr.text((45,25),title,font=ImageFont.truetype(bold,32),fill='#263a31');dr.text((45,70),subtitle,font=ImageFont.truetype(font,18),fill='#526158');dr.text((45,canvas.height-30),'CAD v0.4  |  18 mm panels  |  Provisional width and angled end  |  Not fabrication drawings',font=ImageFont.truetype(font,15),fill='#526158');canvas.save(path)
def render(name,items,pos,focus,scale,size=(1700,1050),room=True):
 ren=vtk.vtkRenderer();ren.SetBackground(.94,.93,.90)
 for v in items:ren.AddActor(actor(v))
 if room:
  ren.AddActor(actor(dict(shape=box(-800,-3900,-35,6500,4200,35),kind='floor')))
  ren.AddActor(actor(dict(shape=box(-700,40,0,6500,60,C),kind='paint')))
  # Floorboard joints, deliberately understated.
  for xx in range(-800,5700,180):ren.AddActor(actor(dict(shape=box(xx,-3900,-.5,2,4200,.5),kind='back')))
 camera=ren.GetActiveCamera();camera.SetPosition(*pos);camera.SetFocalPoint(*focus);camera.SetViewUp(0,0,1);camera.ParallelProjectionOn();camera.SetParallelScale(scale)
 ren.ResetCameraClippingRange()
 ren.RemoveAllLights()
 for loc,intensity in [((-1500,-4500,6500),1.1),((6000,-1500,3500),.65)]:
  light=vtk.vtkLight();light.SetPosition(*loc);light.SetFocalPoint(*focus);light.SetIntensity(intensity);ren.AddLight(light)
 ren.SetUseSSAO(False);ren.SetSSAORadius(100);ren.SetSSAOBias(2);ren.SetSSAOKernelSize(64)
 win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.SetMultiSamples(8);win.AddRenderer(ren);win.SetSize(*size);win.Render()
 grab=vtk.vtkWindowToImageFilter();grab.SetInput(win);grab.Update();out=vtk.vtkPNGWriter();out.SetFileName(str(O/name));out.SetInputConnection(grab.GetOutputPort());out.Write();win.Finalize()
render('Cabinet_Render_v04.png',parts,(-4400,-11000,3400),(2200,-450,1250),1750)
caption(O/'Cabinet_Render_v04.png','Separate boxes / painted ceiling infill','230 cm box height + approximately 25 cm infill. Wardrobe opens to the entrance on the left.')
render('Cabinet_Inside_v04.png',[v for v in parts if v['group'] not in ['doors','ward_screen']],(-4400,-11000,3400),(2200,-450,1250),1750)
caption(O/'Cabinet_Inside_v04.png','Inside the construction','Doors and wardrobe screen hidden for clarity. Adjacent cabinet boxes have two 18 mm sides.')
# Raise the bare carcass on its back-bottom edge, doors/shelves fitted afterwards.
bare=[v for v in parts if v['name'].startswith('M0') and v['group']!='doors' and 'shelf' not in v['name']]
for idx,deg in enumerate([90,math.degrees(math.atan(D/H)),0]):
 items=[dict(v,shape=v['shape'].mirror('XZ').translate((-1000,0,0)).rotate((0,0,0),(1,0,0),deg)) for v in bare]
 # A narrow overhead ruler represents the 2550 mm ceiling, not a physical board.
 items.append(dict(shape=box(-100,-2450,C,1000,3600,12),kind='paint'))
 items.append(dict(shape=box(-100,-2450,-12,1000,3600,12),kind='floor'))
 render(f'raise{idx}.png',items,(5500,4500,3200),(400,-700,1250),2000,size=(850,1000),room=False)
ims=[Image.open(O/f'raise{i}.png').convert('RGB') for i in range(3)]
canvas=Image.new('RGB',(2550,1150),'#f4f1eb');dr=ImageDraw.Draw(canvas)
labels=['1  Assemble on the floor','2  Tightest point: 23 degrees from upright','3  Stand, level and secure']
for i,im in enumerate(ims):canvas.paste(im,(850*i,90));dr.text((850*i+25,25),labels[i],font=ImageFont.truetype(bold,23),fill='#263a31')
diag=math.hypot(H,D)
dr.text((30,1100),f'Bare box: 2300 x 980 mm | Peak {diag:.1f} mm | Clearance {C-diag:.1f} mm. With 1000 mm depth: 42 mm clearance. Infill added afterwards.',font=ImageFont.truetype(font,22),fill='#263a31');canvas.save(O/'Cabinet_Raising_v04.png')
print('Saved CAD and three renders to',O,flush=True)
