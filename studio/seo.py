"""Checks an episode before scheduling. Run: python3 studio/seo.py episodes/NNN-name   Prints OK or a list of problems."""
import json,os,re,sys,glob
d=sys.argv[1].rstrip('/');S=json.load(open(d+'/seo.json'));M=json.load(open(d+'/meta.json'));L=M['l'];bad=[];warn=[]
def need(ok,msg):
    if not ok:bad.append(msg)
T=S['title'];D=S['description'];K=S['keyword'].lower();say=' '.join(l['x'] for l in L);n=int(re.search(r'(\d{3})',os.path.basename(d)).group(1))
emo=re.findall('[\U0001F300-\U0001FAFF\u2600-\u27BF]',T);plain=re.sub('[^\\x20-\\x7e]','',T).strip()
need(len(T)<=60,f'title is {len(T)} characters, 60 at most')
if len(T)>50:warn.append(f'title is {len(T)} characters, 50 or fewer is better')
need(K in plain.lower() and plain.lower().find(K)+len(K)<=40,'keyword must end within the first 40 characters of the title')
need(len(emo)<=1,'one emoji at most in the title')
need(not re.search(r'!!|\?\?|\b[A-Z]{4,}\b',T),'no shouting in the title')
tags=re.findall(r'#\w+',D);need(len(tags)==3 and '#shorts' in tags and '#whatif' in tags,'description needs exactly 3 hashtags: #shorts, #whatif and one topic tag')
need(any(w in D.lower() for w in K.split() if len(w)>3),'description must mention the topic')
need('?' in D or n<4,'description needs a question for viewers')
need(S['pillar'] in('everyday','body','earth','space','animals','history'),'unknown pillar')
need(S['hook'] in('consequence','question','number','contradiction'),'unknown hook')
if n>=4:
    need(bool(S.get('demand')),'no demand evidence saved')
    need(not re.search(r'kilomet|celsius|\bmeters?\b|\bcentimet|kilogram|\bkm\b',say+' '+D,re.I),'use US units')
    need(not re.search(r'subscribe|thanks for watching|like this video',say,re.I),'no begging in the narration')
    need(len(L[0]['x'].split())<=12 and L[0]['b']<=3.2,'first sentence must be 12 words or fewer and end within 3.2 s')
need(20<=M['total']<=45,f"length {M['total']:.1f} s is outside 20-45 s")
for f in glob.glob(os.path.join(os.path.dirname(d) or '.','*','seo.json')):
    o=json.load(open(f));m=int(re.search(r'(\d{3})',os.path.basename(os.path.dirname(f))).group(1))
    if m==n:continue
    need(o['title'].lower()!=T.lower() and o['keyword'].lower()!=K,f'same title or keyword as episode {m}')
    if m==n-1 and n>=5:need(o['pillar']!=S['pillar'],'same pillar as the previous episode')
for w in warn:print('NOTE',w)
if bad:print('\n'.join('FIX '+b for b in bad));sys.exit(1)
print('OK',d)
