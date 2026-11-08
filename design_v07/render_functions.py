def actor(v):
 verts,tris=v['shape'].tessellate(.7,.15);pts=vtk.vtkPoints();cells=vtk.vtkCellArray()
 for pt in verts:pts.InsertNextPoint(pt.x,pt.y,pt.z)
 for tri in tris:
  cells.InsertNextCell(3)
  for i in tri:cells.InsertCellPoint(i)
 mesh=vtk.vtkPolyData();mesh.SetPoints(pts);mesh.SetPolys(cells)
 norms=vtk.vtkPolyDataNormals();norms.SetInputData(mesh);norms.SetFeatureAngle(40);norms.Update()
 mapper=vtk.vtkPolyDataMapper();mapper.SetInputConnection(norms.GetOutputPort())
 a=vtk.vtkActor();a.SetMapper(mapper)
 if v['kind'] in ['wood','front','back']:
  tcoords=vtk.vtkFloatArray();tcoords.SetNumberOfComponents(2);tcoords.SetName('wood_uv')
  sh=norms.GetOutput();bounds=v['shape'].BoundingBox()
  for j in range(sh.GetNumberOfPoints()):
   x,y,z=sh.GetPoint(j);tcoords.InsertNextTuple2((x+y*.31)/650,z/2400)
  sh.GetPointData().SetTCoords(tcoords)
  tex=vtk.vtkTexture();tex.SetInputData(wood_texture);tex.InterpolateOn();tex.RepeatOn();a.SetTexture(tex)
 pr=a.GetProperty();pr.SetColor(colors[v['kind']]);pr.SetAmbient(.38);pr.SetDiffuse(.72);pr.SetSpecular(.12);pr.SetSpecularPower(30)
 return a
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def caption(path,title,subtitle):
 im=Image.open(path).convert('RGB');canvas=Image.new('RGB',(im.width,im.height+150),'#f4f1eb');canvas.paste(im,(0,110));dr=ImageDraw.Draw(canvas);dr.text((45,25),title,font=ImageFont.truetype(bold,32),fill='#263a31');dr.text((45,70),subtitle,font=ImageFont.truetype(font,18),fill='#526158');dr.text((45,canvas.height-30),'CAD v0.4  |  18 mm panels  |  Provisional width and angled end  |  Not fabrication drawings',font=ImageFont.truetype(font,15),fill='#526158');canvas.save(path)
def render(name,items,pos,focus,scale,size=(1700,1050),room=True):
 ren=vtk.vtkRenderer();ren.SetBackground(.94,.93,.90)
 for v in items:
  ren.AddActor(actor(v))
  # Fine outlines of the actual door solids keep 3 mm joints legible at small size.
  if v.get('group') in ['doors','ward_screen']:
   poly=actor(v).GetMapper().GetInput()
   clean=vtk.vtkCleanPolyData();clean.SetInputData(poly);clean.Update()
   edges=vtk.vtkFeatureEdges();edges.SetInputConnection(clean.GetOutputPort());edges.FeatureEdgesOn();edges.BoundaryEdgesOff();edges.ManifoldEdgesOff();edges.NonManifoldEdgesOff();edges.SetFeatureAngle(30)
   mapper=vtk.vtkPolyDataMapper();mapper.SetInputConnection(edges.GetOutputPort());mapper.ScalarVisibilityOff()
   outline=vtk.vtkActor();outline.SetMapper(mapper);outline.GetProperty().SetColor(.26,.21,.15);outline.GetProperty().SetLineWidth(.8);outline.GetProperty().LightingOff();ren.AddActor(outline)
 if room:
  ren.AddActor(actor(dict(shape=box(-450,-2000,-35,3700,2300,35),kind='floor')))
  ren.AddActor(actor(dict(shape=box(-400,40,0,3500,60,C),kind='paint')))
  # Floorboard joints, deliberately understated.
  for xx in range(-450,3250,180):ren.AddActor(actor(dict(shape=box(xx,-2000,-.5,2,2300,.5),kind='back')))
 camera=ren.GetActiveCamera();camera.SetPosition(*pos);camera.SetFocalPoint(*focus);camera.SetViewUp(0,0,1);camera.ParallelProjectionOn();camera.SetParallelScale(scale)
 ren.ResetCameraClippingRange()
 ren.RemoveAllLights()
 for loc,intensity in [((-1500,-4500,6500),1.1),((6000,-1500,3500),.65)]:
  light=vtk.vtkLight();light.SetPosition(*loc);light.SetFocalPoint(*focus);light.SetIntensity(intensity);ren.AddLight(light)
 ren.SetUseSSAO(False);ren.SetSSAORadius(100);ren.SetSSAOBias(2);ren.SetSSAOKernelSize(64)
 win=vtk.vtkRenderWindow();win.SetOffScreenRendering(1);win.SetMultiSamples(8);win.AddRenderer(ren);win.SetSize(*size);win.Render()
 grab=vtk.vtkWindowToImageFilter();grab.SetInput(win);grab.Update();out=vtk.vtkPNGWriter();out.SetFileName(str(O/name));out.SetInputConnection(grab.GetOutputPort());out.Write();win.Finalize()
