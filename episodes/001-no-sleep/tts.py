import json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('tts/m.onnx','tts/v.bin')
L=[(0,"This is you, after eleven days without sleep.",1.0,.25),
(1,"Day two.",1.05,.12),(1,"You can't even say a simple tongue twister.",1.12,.3),
(2,"Day three.",1.05,.12),(2,"You feel sick, and your memory starts slipping.",1.12,.3),
(3,"Day five.",1.05,.12),(3,"You see things that aren't there.",1.0,.55),
(4,"Day eleven.",1.05,.12),(4,"You count down from one hundred, by sevens.",1.1,.3),(4,"And at sixty-five, you forget what you're doing.",1.05,.6),
(5,"This really happened.",1.05,.15),(5,"In 1964, seventeen year old Randy Gardner stayed awake for 264 hours.",1.15,.3),
(6,"Then, he slept for fourteen.",1.0,.5),
(7,"Guinness no longer accepts this record.",1.1,.2),(7,"And if you ever wonder why,",1.05,.12)]
SR=24000;t=.06;out=[np.zeros(int(.06*SR))];meta=[]
for s,x,sp,gap in L:
    a,sr=k.create(x,voice='am_michael',speed=sp,lang='en-us');assert sr==SR
    e=np.where(np.abs(a)>.012)[0];a=a[max(0,e[0]-400):e[-1]+1400]
    a=a/np.abs(a).max()*.85
    d=len(a)/SR;meta.append(dict(s=s,x=x,a=round(t,3),b=round(t+d,3)))
    out+=[a,np.zeros(int(gap*SR))];t+=d+int(gap*SR)/SR
v=np.concatenate(out);sf.write('voice.wav',v,SR);json.dump(dict(total=len(v)/SR,l=meta),open('meta.json','w'))
print(len(v)/SR);[print(m) for m in meta]
