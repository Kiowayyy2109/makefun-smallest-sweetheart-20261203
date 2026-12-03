import json,os,re,sys
W=re.compile(r'[^\W_]+')
M=dict(zip('happy sad tired anxious angry excited lonely bored'.split(),'yay hug nap calm vent hype alone game'.split()))
E='again today now still'.split()
def w(s):return W.findall(s)
def n(s):return[x for x in w(s)if x!='I'and x[0].isupper()]
f=o=None
if os.path.isdir('/input'):
 a=sorted(os.listdir('/input'))
 if a:f='/input/'+a[0];o='/output/'+a[0][:-2]+'out'
if not f and len(sys.argv)>1:f=sys.argv[1]
d=json.load(open(f,encoding='utf-8'))if f else json.load(sys.stdin)
N=d['name'];H=d['history'];G=d['message']
m={x.lower()for x in w(G)if len(x)>2}
r=[];c=None
for h in H:
 if h[:6]=='user: ':
  t=h[6:]
  if any(len(x)>2 and x.lower()in m for x in w(t)):
   for x in n(t):
    if x not in r:r.append(x)
 elif h[:11]=='companion: ':c=h[11:]
s='%s, %s!'%(N,M[d['mood']])
if r:s+=' i remember '+', '.join(r)+'.'
if c:
 p=[x.lower()for x in w(c)];i=0
 while[x.lower()for x in w(s)]==p:s+=' '+E[i%4];i+=1
b=[]
for x in n(G):
 if x not in b:b.append(x)
a=json.dumps({'reply':s,'remember':b[:10]})+'\n'
if o:os.makedirs('/output',exist_ok=True);open(o,'w',encoding='utf-8').write(a)
else:print(a,end='')
