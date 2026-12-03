import json,os,re,sys
W=re.compile(r'[^\W_]+').findall
N=lambda s:[x for x in W(s)if x[0].isupper()and x!='I']
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
a=sys.argv
i=a[1]if len(a)>1 else'/input/'+[x for x in os.listdir('/input')if x.endswith('.in')][0]
d=json.load(open(i,encoding='utf-8-sig'))
m=d['message'];n=d['name']
w={x.lower()for x in W(m)if len(x)>2}
r=[]
for h in d['history']:
 if h[:6]=='user: 'and any(len(y)>2 and y.lower()in w for y in W(h[6:])):
  r+=N(h[6:])
r=list(dict.fromkeys(r))
c=[x[11:]for x in d['history']if x[:11]=='companion: ']
t=[' Tell me more.',' Tell me everything.',' I am listening.']
for k in t:
 s=f"{n}, {M[d['mood']]}!"+(' I remember '+', '.join(r)+'.'if r else'')+k
 if not c or[x.lower()for x in W(s)]!=[x.lower()for x in W(c[-1])]:break
while len(s)>399 and r:
 r=r[:-1];s=f"{n}, {M[d['mood']]}!"+(' I remember '+', '.join(r)+'.'if r else'')+k
o=a[2]if len(a)>2 else'/output/'+os.path.basename(i)[:-3]+'.out'
open(o,'w').write(json.dumps({'reply':s,'remember':list(dict.fromkeys(N(m)))[:10]})+'\n')
