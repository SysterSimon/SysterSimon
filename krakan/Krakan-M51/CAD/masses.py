"""M47 assembly in mm/g. Converts CAD data to points and inertia tensors. Rebuild uses M43 and M46."""
from system17 import *
import trimesh
D=out/'Data'
geo=D/'Detaljer'
def table(name):return list(csv.reader(open(D/name),delimiter=';'))
def write(name,rows):
 with open(D/name,'w') as f:csv.writer(f,delimiter=';').writerows(rows)
