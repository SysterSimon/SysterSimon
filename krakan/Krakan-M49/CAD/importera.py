from montera import *
for n,v in (components()|{'59B-Sko':shoe()}).items():
 v.exportStl(str(S/(n+'.stl')),.005,.06)
