from form import *
from shapely.ops import substring
def main(a):
 return tidy(a,.62)
def minus(p,*cuts):
 for a in cuts:
  path=line(a);p=p.difference(path.buffer(.55))
 return p
def finger(n,v=.80):
 # Fine finger overlapping a lower flight feather
 a=pearl(n)
 return a.buffer(-v)
def plates():
 a=body&box(154,-110,350,90)
 a=a & Polygon([(154,-40),(191,-50),(218,-52),(330,-60),(350,-40),(350,90),(154,90)])
 a=minus(a,[(340,-7),(314,-10),(270,-10),(232,-16),(207,-20)],[(321,-28),(260,-30),(229,-26),(200,-27)],[(330,14),(294,14),(245,9),(207,4)],[(314,27),(282,27),(225,24),(195,23)],[(312,49),(264,45),(219,42),(190,41)])
 b1=union_all([finger(n,v) for n,v in zip(['P11','S01','S04','S07'],[2.2,.36,.95,.8])])
 b=body&(b1|box(150,-40,176,40))&box(151,-110,350,90)
 b=minus(b,[(310,-20),(243,-24),(207,-24),(181,-26)],[(332,9),(297,4),(246,-3),(192,-9)],[(314,29),(264,26),(220,23),(190,21)])
 # Shape the wrist join along the end of the secondary feathers.
 c=body&(featherset('T01 T03 T05 T07 P21 M10 M13 P22 P18 P16 P14')|left([(150,-98),(176,-59),(161,-27),(161,9),(174,42),(149,99)]))
 c=c&box(20,-110,218.8,90)
 c=c.difference(box(165,-24,225,27)).union((pearl('P18')|pearl('P16')|pearl('P14')).intersection(box(159,-28,250,27)).intersection(body).intersection(left([(183,-39),(206,-23),(217,-17),(200,-10),(223,-5),(205,4),(218,11),(202,19),(180,27),(158,39)])))
 c=minus(c,[(250,-61),(201,-51),(165,-46),(135,-44)],[(246,-31),(197,-34),(157,-32)],[(255,-18),(211,-11),(178,-9)],[(240,12),(199,6),(168,6)],[(245,37),(196,27),(162,19)])
 c=c.difference(left([(50,-105),(84,-75),(110,-33),(86,9),(134,44),(114,92)]))
 d=(featherset('M01 M04 M07 M08')|box(32,-80,73,-15)) & body
 d=minus(d,[(206,-46),(151,-51),(110,-52),(79,-61)],[(197,-21),(143,-29),(97,-34),(69,-42)],[(189,-9),(138,-12),(100,-11),(68,-18)])
 d=d.difference(left([(8,-100),(33,-78),(57,-39),(30,14)]))
 e=(featherset('M09 M13 P22')|loop([(32,12),(56,1),(82,14),(91,42),(71,53),(41,43)]))&body
 e=minus(e,[(209,39),(160,38),(121,35),(86,26)],[(211,60),(156,53),(123,53),(77,46)])
 f=F
 # Keep the front collar open for the lacing
 g=body.intersection(featherset('T36 T28 T30 T32 T34 T25 T23 T21 T19 T17')|loop([(-43,-45),(-49,-18),(-39,9),(-21,31),(6,2),(27,-25),(38,-54),(26,-69),(-9,-70)]))
 g=minus(g,[(38,-95),(-1,-72),(-21,-68)],[(94,-55),(44,-43),(10,-37),(-12,-38)],[(104,-10),(50,-25),(16,-20),(-9,-23)],[(73,20),(29,6),(8,1),(-9,-5)])
 h=body.intersection(featherset('K01 K06 K10 K14 T12')|loop([(-16,11),(-11,24),(2,30),(20,34),(31,20),(16,11),(0,6)]))
 h=minus(h,[(116,29),(66,28),(42,23),(17,18)],[(124,43),(83,40),(54,33),(28,29)],[(119,61),(77,51),(46,41),(24,38)])
 pp=[main(p) for p in (a,b,c,d,e,f,g,h)]
 return pp
def report(pp):
 u=union_all(pp)
 for i,p in enumerate(pp):
  top=union_all(pp[i+1:]);s=develop(p)
  print(chr(i+65),round(s.area),round(p.difference(top).area),np.round(s.bounds,1),'w/h',(np.array(s.bounds)[2:]-s.bounds[:2]).round(1))
 print('tot',sum(develop(q).area for q in pp),'uncovered',round(body.difference(u).area),'ext',u.bounds)
if __name__=='__main__':
 pp=plates();report(pp);layout(pp,'new')
