import gzip,struct,json,math
from pathlib import Path
a,b=[gzip.open(Path.home()/f'Downloads/N37E{n}.hgt.gz').read() for n in [126,127]]
assert len(a)==len(b)==3601**2*2
def get(x,z):
 return struct.unpack_from('>h',a if x<0 else b,2*((1591+z)*3601+(3600+x if x<0 else x)))[0]
grid=[[get(x,z) for x in range(-18,24)] for z in range(-18,19)]
assert min(map(min,grid))>0
json.dump(grid,open('h.json','w'))
for row in grid[8:26:2]:print(*row[10:32])
