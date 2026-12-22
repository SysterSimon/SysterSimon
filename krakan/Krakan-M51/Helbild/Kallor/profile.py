import os
exec(open(os.environ['S']+'/studio.py').read())
aim(20,7.5,.752,-.015,.243)
s.cycles.adaptive_threshold=.03
s.cycles.adaptive_min_samples=9
render(1920,1536,28,S/'hero.png')
