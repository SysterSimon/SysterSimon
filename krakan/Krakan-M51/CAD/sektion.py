from krage import *
def split():
 t=trimesh.load_mesh(D/'41B-Krage.stl')
 a=md.Manifold(md.Mesh64(t.vertices.copy(),t.faces.astype('uint64')))
 # remove camera-side half
 v=a.trim_by_plane((0,-1,0),.21).to_mesh64()
 t=trimesh.Trimesh(v.vert_properties[:,:3].copy(),v.tri_verts.copy(),process=False)
 assert t.is_volume
 t.export(D/"Snitt-visning.stl")
 assert trimesh.load_mesh(D/"Snitt-visning.stl").is_volume
if __name__=='__main__':split()
