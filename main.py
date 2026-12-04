import json,os,re
f=re.compile(r'[^\W_]+').findall
k='hap sad tir anx ang exc lon bor'.split()
v='yay sorry rest breathe vent woohoo beside game'.split()
def n(t):return[w for w in f(t)if w[0].isupper()and w!='I']
def g(t):return{w.lower()for w in f(t)if len(w)>2}
def s(d):
 q=d['message'];w=g(q);r=[]
 for h in d['history']:
  if h[0]=='u'and w&g(h[6:]):r+=[x for x in n(h[6:])if x not in r]
 p='Oh '+d['name']+', '+v[k.index(d['mood'][:3])]+'!'
 p+=(' I remember '+' and '.join(r)+'.')if r else" I'm here to listen."
 l=[h[11:]for h in d['history']if h[0]=='c']
 if l and f(p.lower())==f(l[-1].lower()):p+=' again'
 return{'reply':p,'remember':list(dict.fromkeys(n(q)))}
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');os.makedirs(o,exist_ok=1)
for x in os.listdir(i):
 d=json.load(open(i+'/'+x,'rb'))
 open(o+'/'+x[:-3]+'.out','w').write(json.dumps(s(d))+'\n')
