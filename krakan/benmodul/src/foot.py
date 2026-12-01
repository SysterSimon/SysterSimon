"""Generate the mirrored, one-piece crow feet from a metric implicit surface."""
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
import vtk
from vtkmodules.util.numpy_support import numpy_to_vtk

# Right leg is x=+50 in assembly space. Coordinates here are relative to that leg.
H = (-24., 97.)
REAR = (-39., 99.)
# Control points from toe base to nail tip: x, forward y, pad centre height,
# transverse radius, vertical radius.
DIGITS = [
    [(0,2,6,9,6.6),(0,14,4.6,6.2,5.6),(1,29,3.8,5.5,4.8),(2,43,4.0,4.5,4.6),(2,54,4.7,3.8,4.2),(2,61,4.1,2.9,3.2)],
    [(-3,4,5.4,6.2,5.8),(-9,14,4.1,5,4.9),(-16,26,3.8,4.6,4.5),(-22,38,4,3.7,4.2),(-25,45,4.0,2.7,3.2)],
    [(4,3,5.6,6.8,5.5),(12,11,4.0,5.3,4.8),(22,24,3.8,4.7,4.6),(28,35,3.8,3.8,4.3),(32,44,4.1,2.8,3.1)],
    [(-1,-1,6.0,7.2,6.3),(-3,-10,4.1,5.9,5.2),(-5.4,-20,3.9,5.2,4.8),(-7,-28,4.1,4.0,4.5),(-7.3,-34,4.8,3.1,3.7)]]
NAILS = [
    [(2,59.5,5.0,3.05,3.1),(2.3,63,5.7,2.55,2.75),(2.1,67,4.8,1.85,2.15),(1.6,71,2.6,1.05,1.25),(1.1,72.8,1.0,.62,.68)],
    [(-24.6,43.7,5.1,2.85,2.9),(-26.5,46.6,5.45,2.25,2.45),(-29,50.2,4.15,1.55,1.85),(-30.8,52.4,2.3,1.0,1.22),(-31.5,53.8,1.0,.62,.68)],
    [(31.6,42.6,5,2.9,3.0),(33.5,45.3,5.35,2.4,2.65),(35.2,49.5,4.3,1.65,1.9),(36.2,52.2,2.35,1.0,1.22),(36.2,53.8,1.0,.62,.68)],
    [(-7.3,-32.8,5.9,3.15,3.4),(-7.4,-36.6,6.35,2.65,2.9),(-7.4,-40.3,5.3,1.88,2.15),(-6.9,-43.1,3.3,1.22,1.5),(-6,-45.5,1.05,.65,.73)]]

def build(directory, spacing=.32):
    directory=Path(directory)
    xs,ys,zs=[np.arange(a,b,spacing,dtype=np.float32) for a,b in
              [(-37.19,42),(-50.13,78),(-2.17,108)]]
    field=np.full((len(zs),len(ys),len(xs)),12.,np.float32)
    def region(bounds,func,combine=np.minimum):
        (xa,xb),(ya,yb),(za,zb)=bounds
        sl=[slice(*v.searchsorted([a,b])) for v,a,b in [(xs,xa,xb),(ys,ya,yb),(zs,za,zb)]]
        i,j,k=sl
        x,y,z=xs[None,None,i],ys[None,j,None],zs[k,None,None]
        view=field[k,j,i]
        combine(view,func(x,y,z),out=view)
    def ell(cx,cy,cz,rx,ry,rz):
        region([(cx-rx-2,cx+rx+2),(cy-ry-2,cy+ry+2),(cz-rz-2,cz+rz+2)],
            lambda x,y,z:(np.sqrt(((x-cx)/rx)**2+((y-cy)/ry)**2+((z-cz)/rz)**2)-1)*min(rx,ry,rz))
    ell(0,0,6.0,10.2,14.4,8.0)
    ell(-1,-4,4.6,8.1,12.4,5.4)
    for n,(toe,nail) in enumerate(zip(DIGITS,NAILS)):
        for path,skin in [(toe,True),(nail,False)]:
            p=np.array(path,float)
            ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[:,:2],axis=0),axis=1))]
            f=PchipInterpolator(ds,p,axis=0)
            for s in np.linspace(0,ds[-1],int(ds[-1]/.36)+2):
                cx,cy,cz,rx,rz=f(s)
                if skin:
                    # Raised transverse digital scutes and broader phalangeal pads.
                    band=(.5+.5*np.cos(2*np.pi*(s/(3.25+.13*n)+.034*np.sin(s*.43))))**1.7
                    joint=(.5+.5*np.cos(2*np.pi*(s/13.4-.14*n)))**3
                    rx*=.90+.13*joint
                    rz*=.88+.20*joint
                    cz+=.25*joint
                    tangent=f.derivative()(s)[:2]
                    tangent/=np.linalg.norm(tangent)
                    # A shallow axial radius preserves the relief of each dorsal scale.
                    tx,ty=tangent
                    def digit(x,y,z):
                        dx=x-cx; dy=y-cy
                        along=dx*tx+dy*ty; across=-dx*ty+dy*tx
                        return (np.sqrt((across/rx)**2+(along/1.65)**2+((z-cz)/(rz+.72*band))**2)-1)*2.8
                    pad=max(rx,2)+2
                    region([(cx-pad,cx+pad),(cy-pad,cy+pad),(cz-rz-3,cz+rz+3)],digit)
                else:
                    ell(cx,cy,cz,rx,rx,rz)
    # Inclined tarsus. Scutes wrap across the front, with a shallower reticulate rear.
    def tarsus(x,y,z):
        t=np.clip((z-7)/88,0,1)
        cy=-23.3*t-1.6*np.sin(t*np.pi); cx=.65*np.sin(2*np.pi*t)
        r=4.75+2.55*(1-t)**4+.95*t**4
        ry=r*1.12
        angle=np.arctan2((x-cx)/r,(y-cy)/ry)
        front=(.5+.5*np.cos(angle))**1.3
        phase=(z/4.7+.17*np.sin(angle*1.7)+.09*np.sin(z*.19))
        scute=((phase%1.)**1.6)*.85
        rear=(.5+.5*np.cos(z*1.21+1.5*np.cos(3*angle)))*(.5+.5*np.cos(7*angle+.3*z))*.36
        ridge=front*scute+(1-front)*rear
        shell=(np.sqrt(((x-cx)/r)**2+((y-cy)/ry)**2)-1)*r-ridge
        return np.maximum(shell,np.maximum(5-z,z-93.4))
    region([(-11,11),(-34,13),(3,96)],tarsus)
    # YZ capsules extruded sideways form the fixed double shear hock fork and follower lug.
    def lug(x0,x1,p0,p1,r0,r1):
        ya,za=p0; yb,zb=p1
        def fn(x,y,z):
            t=np.clip(((y-ya)*(yb-ya)+(z-za)*(zb-za))/((yb-ya)**2+(zb-za)**2),0,1)
            d=np.sqrt((y-ya-t*(yb-ya))**2+(z-za-t*(zb-za))**2)-(r0+(r1-r0)*t)
            return np.maximum(d,np.maximum(x0-x,x-x1))
        region([(x0-1,x1+1),(min(ya,yb)-8,max(ya,yb)+8),(min(za,zb)-8,max(za,zb)+8)],fn)
    lug(-8.0,8.0,(-21.8,83),(-22.8,87),4,4.7)
    for x0,x1 in [(-8.25,-4.45),(4.45,8.25)]:
        lug(x0,x1,(-22.5,85),H,4.0,6.5)
    lug(-12,-7,(-23,87),REAR,5.3,5.4)
    # Positive cutters: pivot bores, relief between the ears and underside pilot holes in toe pads.
    for cy,cz,r in [(*H,1.72),(*REAR,1.72)]:
        region([(-16,12),(cy-4,cy+4),(cz-4,cz+4)],lambda x,y,z:r-np.hypot(y-cy,z-cz),np.maximum)
    # Above this shelf the moving tibia has free swing between the hock ears.
    region([(-5,5),(-35,-12),(89,108)],lambda x,y,z:np.minimum(4.44-np.abs(x),z-89.3),np.maximum)
    for cx,cy in [(1,29),(-5.4,-20)]:
        region([(cx-3,cx+3),(cy-3,cy+3),(-2,20)],lambda x,y,z:np.minimum(1.15-np.hypot(x-cx,y-cy),5.2-z),np.maximum)
    np.maximum(field,-zs[:,None,None],out=field)
    image=vtk.vtkImageData();image.SetDimensions(len(xs),len(ys),len(zs));image.SetOrigin(float(xs[0]),float(ys[0]),float(zs[0]));image.SetSpacing(spacing,spacing,spacing)
    image.GetPointData().SetScalars(numpy_to_vtk(field.ravel(),deep=False))
    surface=vtk.vtkFlyingEdges3D();surface.SetInputData(image);surface.SetValue(0,0);surface.Update()
    clean=vtk.vtkCleanPolyData();clean.SetInputConnection(surface.GetOutputPort());clean.SetTolerance(0);clean.ConvertPolysToLinesOff()
    dec=vtk.vtkDecimatePro();dec.SetInputConnection(clean.GetOutputPort());dec.SetTargetReduction(.60);dec.PreserveTopologyOn();dec.SplittingOff();dec.BoundaryVertexDeletionOff();dec.Update()
    # Reflect before writing, preserving winding and external surface normals.
    for side in ['H','V']:
        tr=vtk.vtkTransform();tr.Scale(1 if side=='H' else -1,1,1)
        xf=vtk.vtkTransformPolyDataFilter();xf.SetTransform(tr);xf.SetInputConnection(dec.GetOutputPort())
        normals=vtk.vtkPolyDataNormals();normals.SetInputConnection(xf.GetOutputPort());normals.ConsistencyOn();normals.AutoOrientNormalsOn();normals.SplittingOff()
        w=vtk.vtkSTLWriter();w.SetFileTypeToBinary();w.SetInputConnection(normals.GetOutputPort());w.SetFileName(str(directory/f'fot_{side}.stl'));w.Write()
if __name__=='__main__':
    import sys
    build(sys.argv[1])
