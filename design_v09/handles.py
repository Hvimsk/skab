"""Rounded timber pull study inspired by the user's Nordiska Kok reference.

Not manufacturer geometry or a drilling template. Dimensions are chosen for
the visual study; matching finished timber pulls can be purchased separately.
"""
import cadquery as cq
def add_handles(items):
    out=items[:]
    for v in items:
        if v['group']!='doors':continue
        b=v['shape'].BoundingBox(); index=int(v['name'].split('_')[-1])
        x=b.xmax-32 if index==0 else b.xmin+32
        z=1120;length=350;width=22;thickness=18;stand_off=28;centres=240
        face=cq.Workplane('XZ').center(x,z).slot2D(length,width,angle=90).extrude(thickness).translate((0,-1000-stand_off,0)).val()
        out.append(dict(name=v['name']+'_timber_pull',shape=face,kind='handle_wood',group='handle_study'))
        for i,dz in enumerate([-centres/2,centres/2]):
            post=cq.Solid.makeCylinder(5,stand_off,cq.Vector(x,-1000,z+dz),cq.Vector(0,-1,0))
            out.append(dict(name=v['name']+'_pull_post_'+str(i),shape=post,kind='handle_wood',group='handle_study'))
    return out
