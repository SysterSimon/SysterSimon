from pathlib import Path
src=(Path(__file__).parent/'lyft.py').read_text()
src=src.replace('m.Vector3f(0,0,z)','m.Vector3f(min(3.,max(0.,(z-2)*.6)),0,z)').replace("save('Lyft'","save('Lyft-fram'")
exec(src)
