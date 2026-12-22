def group(k):
 if k.startswith(('V-','H-')):
  v=int(k.split('-')[1])
  if v==65 and k.endswith('Bussning'):return 'L'
  if 61<=v<=65:return 'K'
  if v==25:return 'G'
  if v in [3,4,7,13,14,16,18,20,22,55,57]:return 'H'
  return 'S'
 if k.startswith(('K-V-','K-H-')):
  v=int(k.split('-')[2])
  if v in (5,6,16,18,52,53):return 'P'
  if v in (7,8,9,15):return 'L'
 return 'K'
