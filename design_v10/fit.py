"""Static CAD footprint studies. Dimensions in mm; no real-bike fit guarantee."""
from pathlib import Path
import sys, json, math
import numpy as np
from scipy.spatial import ConvexHull
from scipy.optimize import linprog
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'design_v08'))
from bicycle import make_bicycle, sampled_vertices
P = json.loads((Path(__file__).parent / 'parameters.json').read_text())
N = np.array([340, 280]) / math.hypot(340, 280)

def rotate_xy(points, degrees):
    a = math.radians(degrees)
    return points @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])

def solve(points, width, depth=1000, pocket=0, yaw=0):
    """Maximise the minimum clearance, also to the CLOSED door inner surface.

    For the L-shaped pocket the forbidden lower-left rectangle is disjunctive.
    Select a conservative half-plane for each surface vertex, then optimise
    those branches. All final vertices are checked against the actual region;
    the CAD build additionally checks solid intersections.
    """
    q = rotate_xy(points, yaw)
    left = 2700 - width
    rear_left = left - pocket
    A = [[-1,0,1],[1,0,1],[0,1,1],[0,-1,1],[N[0],N[1],1]]
    B = [q[:,0].min()-rear_left-18, 2682-q[:,0].max(),
         -9-q[:,1].max(), depth-18+q[:,1].min(),
         N[0]*2420-18-np.max(q@N)]
    r = linprog([0,0,-1], A_ub=A, b_ub=B, bounds=[(None,None)]*3, method='highs')
    if not r.success: raise ValueError(r.message)
    if pocket:
        # The neighbour ends at -380; a separate 18 mm bike-box return
        # occupies y=-380..-362. The actual pocket starts behind -362.
        # Try different translation differences so branch selection cannot
        # simply lock onto the unconstrained placement's local solution.
        xlo=rear_left+18-q[:,0].min(); xhi=2682-q[:,0].max()
        ylo=-depth+18-q[:,1].min(); yhi=-9-q[:,1].max()
        candidates=[]
        for difference in np.linspace(xlo-yhi,xhi-ylo,41):
            use_x = q[:,0]-q[:,1]+difference >= left+18+362
            aa = A.copy(); bb = B.copy()
            if np.any(use_x):
                aa.append([-1,0,1]); bb.append(q[use_x,0].min()-left-18)
            if np.any(~use_x):
                aa.append([0,-1,1]); bb.append(q[~use_x,1].min()+362)
            candidate = linprog([0,0,-1], A_ub=aa, b_ub=bb, bounds=[(None,None)]*3, method='highs')
            if candidate.success:candidates.append(candidate)
        if not candidates:raise ValueError('No pocket placement found')
        r=max(candidates,key=lambda c:c.x[2])
    x,y,margin = r.x; placed = q + [x,y]
    clear = {
        'rear_left': placed[:,0].min()-rear_left-18,
        'right': 2682-placed[:,0].max(),
        'back': -9-placed[:,1].max(),
        'closed_door': placed[:,1].min()+depth-18,
        'chamfer': N[0]*2420-18-np.max(placed@N)
    }
    if pocket:
        # max(dx,dy) >= 0 characterises the outside of the blocked rectangle.
        clear['return_conservative'] = np.maximum(placed[:,0]-left-18, placed[:,1]+362).min()
    assert min(clear.values()) >= margin - .001
    return {'yaw_degrees': yaw, 'translation_mm': [float(x),float(y),20],
            'minimum_clearance_mm': float(margin),
            'clearances_mm': {k:float(v) for k,v in clear.items()},
            'projected_width_mm': float(np.ptp(q[:,0])),
            'projected_depth_mm': float(np.ptp(q[:,1])),
            'static_model_fits': bool(margin>0),
            'real_bicycle_fit_verified': False, 'holder_included': False,
            'insertion_path_verified': False}

def analyse():
    points = sampled_vertices(make_bicycle(P['bicycle_model']))
    xy = points[:,:2]
    hull = xy[ConvexHull(xy).vertices]
    result = {'measurement_note': P['measurement_note'],
              'confirmed_bicycle_dimensions_mm': P['confirmed_bicycle_dimensions_mm'],
              'sampled_model_dimensions_mm': [float(v) for v in np.ptp(points,axis=0)],
              'mesh_tolerance_mm': .6,
              'status': P['status'], 'cases': {}, 'ordinary_1000mm_deep_bays': {}}
    for key,c in P['cases'].items():
        result['cases'][key] = solve(xy,c['widths_mm'][-1],c['bike_depth_mm'],c['rear_pocket_width_mm'],c['yaw_degrees'])
    for width in [600,650,700,750,800,850]:
        best = max((solve(hull,width,yaw=float(a)) for a in np.arange(-180,180,.5)),
                   key=lambda r:(r['minimum_clearance_mm'],-abs(r['yaw_degrees'])))
        result['ordinary_1000mm_deep_bays'][str(width)] = best
    return result

if __name__ == '__main__':
    out = ROOT/'deliverables'/'v10';out.mkdir(parents=True,exist_ok=True)
    result = analyse()
    (out/'fit_analysis.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k: {'yaw':v['yaw_degrees'],'minimum_clearance_mm':v['minimum_clearance_mm']} for k,v in result['cases'].items()},indent=2))
