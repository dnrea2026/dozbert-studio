// Original 3D cast: Mimi (the inventor), Zip (brave, clumsy), Bobo (small, mischievous) and Biscuit the tiger.
import * as T from 'three';
export const V=(x,y,z)=>new T.Vector3(x,y,z),PI=Math.PI,{sin,cos,sqrt,abs,max,min}=Math;
let SOFT=null;const soft=()=>{if(SOFT)return SOFT;const c=document.createElement('canvas');c.width=4;c.height=128;const x=c.getContext('2d'),g=x.createLinearGradient(0,128,0,0);g.addColorStop(0,'#fff');g.addColorStop(.35,'#bbb');g.addColorStop(1,'#000');x.fillStyle=g;x.fillRect(0,0,4,128);return SOFT=new T.CanvasTexture(c)};
export const mat=(c,o={})=>new T.MeshPhysicalMaterial({color:c,roughness:.62,sheen:.12,sheenRoughness:.5,sheenColor:new T.Color('#ffffff'),...o});
const skin=c=>mat(c,{roughness:.5,sheen:.2,sheenColor:new T.Color('#ff9a70'),clearcoat:.06,emissive:new T.Color(c),emissiveIntensity:.07});
const cloth=c=>mat(c,{roughness:.86,sheen:.35,sheenColor:new T.Color(c).lerp(new T.Color('#fff'),.25)}),gloss=c=>mat(c,{roughness:.12,clearcoat:1,sheen:0}),DARK='#2a1a2e';
export function add(P,g,m,p=[0,0,0],s=1,r=[0,0,0]){const o=new T.Mesh(g,m);o.position.set(...p);Array.isArray(s)?o.scale.set(...s):o.scale.setScalar(s);o.rotation.set(...r);o.castShadow=o.receiveShadow=true;P.add(o);return o}
const sph=(r=1,n=48)=>new T.SphereGeometry(r,n,n);
// tapered tube through points; w(u) gives the radius, flat squashes it
export function tube(P,m,pts,w,n=28,k=16,flat=1){const c=new T.CatmullRomCurve3(pts.map(p=>V(...p))),F=c.computeFrenetFrames(n),pos=[],id=[];
  for(let i=0;i<=n;i++){const p=c.getPointAt(i/n),r=max(w(i/n),.0008);for(let j=0;j<=k;j++){const a=j/k*2*PI,v=p.clone().addScaledVector(F.normals[i],cos(a)*r).addScaledVector(F.binormals[i],sin(a)*r*flat);pos.push(v.x,v.y,v.z)}}
  for(let i=0;i<n;i++)for(let j=0;j<k;j++){const a=i*(k+1)+j,b=a+k+1;id.push(a,a+1,b,b,a+1,b+1)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setIndex(id);g.computeVertexNormals();m.side=T.DoubleSide;const o=add(P,g,m);
  const e=(q,r)=>r>.012&&add(P,sph(r,20),m,q.toArray());e(c.getPointAt(0),w(0));e(c.getPointAt(1),w(1));return o}
// surface from f(u,v) -> [x,y,z]
export function surf(P,m,f,nu=64,nv=48,keep=null){const pos=[],id=[],uv=[];for(let i=0;i<=nv;i++)for(let j=0;j<=nu;j++){pos.push(...f(j/nu,i/nv));uv.push(j/nu,i/nv)}
  for(let i=0;i<nv;i++)for(let j=0;j<nu;j++){const a=i*(nu+1)+j,b=a+nu+1;if(keep&&!keep((j+.5)/nu,(i+.5)/nv))continue;id.push(a,b,a+1,b,b+1,a+1)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(pos,3));g.setAttribute('uv',new T.Float32BufferAttribute(uv,2));g.setIndex(id);g.computeVertexNormals();m.side=T.DoubleSide;return add(P,g,m)}
// everything on a face is projected on the head ellipsoid
const HX=.54,HY=.5,HZ=.5,hz=(x,y,o=0)=>{const q=1-(x/HX)**2-(y/HY)**2;return HZ*sqrt(max(q,.02))+o};
const patch=(P,m,f,o=.006,n=36)=>surf(P,m,(u,v)=>{const[x,y]=f(u*2*PI);const[cx,cy]=f.c||[0,0],X=cx+(x-cx)*v,Y=cy+(y-cy)*v;return[X,Y,hz(X,Y,o+.004*(1-v))]},n,8);
const line=(P,m,pts,w,o=.008)=>tube(P,m,pts.map(([x,y])=>[x,y,hz(x,y,o)]),u=>w*(.35+.65*sin(PI*min(max(u,.02),.98))**.6),24,10);
function face(H,S){const e=S.expr||'smile',sk=skin(S.skin),Ln=mat(S.line||DARK,{roughness:.7,sheen:0});
  const h=add(H,sph(1,72),sk,[0,0,0],[HX,HY,HZ]);add(H,sph(1,64),sk,[0,-.2,.035],[S.jaw||.40,.285,.385]);
  add(H,sph(1),sk,[0,-.045,.5],[.062,.05,.055]);
  const lk=S.look||[0,0],es=S.eye||1;
  for(const d of[-1,1]){const E=new T.Group();E.position.set(d*.195,.055,hz(.195,.055,-.045));E.rotation.y=d*.3;H.add(E);
    add(E,sph(1),gloss('#fffdf8'),[0,0,0],[.128*es,.15*es,.085]);const ix=lk[0]*.035-d*.012,iy=lk[1]*.04;
    add(E,sph(1),gloss(S.iris||'#4a2a1a'),[ix,iy,.05],[.085*es,.092*es,.045]);add(E,sph(1),gloss('#140a12'),[ix,iy,.068],[.05*es,.056*es,.034]);
    const W=new T.MeshBasicMaterial({color:'#fff'});add(E,sph(1,16),W,[ix+.03,iy+.038,.099],[.02,.022,.008]);add(E,sph(1,16),W,[ix-.028,iy-.032,.096],[.009,.01,.006]);
    const lid=S.lid??.03,L0=new T.Group(),L=new T.Group();L0.scale.set(.139*es,.161*es,.105);E.add(L0);L0.add(L);L.rotation.x=-1.3+lid*1.75;add(L,new T.SphereGeometry(1,40,24,0,2*PI,0,PI/2),sk);tube(L,Ln,Array.from({length:13},(_,i)=>{const a=PI*(i/12);return[cos(a),0,sin(a)*1.01]}),u=>.06+.035*sin(PI*u),30,8);
    if(S.lash)for(const k of[0,1])tube(L,Ln,[[d*(.90+.06*k),.0,.42-.3*k],[d*(1.13+.08*k),.06,.5-.3*k],[d*(1.32+.06*k),.24,.46-.3*k]],u=>.06*(1-u),8,6);
    const b=S.brow??-.45,by=.27+(S.browUp||0);line(H,mat(S.hair,{roughness:.8}),[[d*.095,by-.012-b*.05],[d*.19,by+.028],[d*.3,by-.018+b*.045]],S.browW||.021,.012)}
  const bl=mat('#ff7a66',{transparent:true,opacity:.62,sheen:0,alphaMap:soft()});bl.depthWrite=false;for(const d of[-1,1]){const f=a=>[d*.325+.115*cos(a),-.125+.085*sin(a)];f.c=[d*.325,-.125];const o=patch(H,bl,f,.016);o.castShadow=o.receiveShadow=false}
  if(e==='grin'||e==='laugh'){const w=e==='grin'?.17:.16,dp=e==='grin'?.1:.17,my=-.175;const f=a=>[w*cos(a),my+(sin(a)>0?.022*sin(a)-.018*(1-cos(a)**2)+.02*abs(cos(a))**3:dp*sin(a))];f.c=[0,my-.03];patch(H,mat('#6b1c2e',{roughness:.4}),f,.022);
    const g=a=>[w*.55*cos(a),my-dp*.72+dp*.25*sin(a)];g.c=[0,my-dp*.72];patch(H,mat('#f0707e',{roughness:.4}),g,.028);
    const t=a=>[w*.8*cos(a),my-.012+(sin(a)>0?.012:.034)*sin(a)];t.c=[0,my-.012];patch(H,gloss('#ffffff'),t,.032);
    if(S.gap){const q=a=>[.018*cos(a),my-.022+.03*sin(a)];q.c=[0,my-.022];patch(H,mat('#6b1c2e'),q,.04)}
    line(H,Ln,[[-w-.012,my+.028],[-w*.55,my-.0],[0,my-.006],[w*.55,my-.0],[w+.012,my+.028]],.0095,.026)}
  else if(e==='smirk')line(H,Ln,[[-.11,-.205],[0,-.215],[.09,-.185],[.15,-.14]],.0125,.014);
  else if(e==='oh'){const f=a=>[.055*cos(a),-.2+.07*sin(a)];f.c=[0,-.2];patch(H,mat('#6b1c2e'),f,.02)}
  else line(H,Ln,[[-.13,-.165],[-.07,-.2],[0,-.21],[.07,-.2],[.13,-.165]],.0125,.014);
  return sk}
const ears=(H,sk)=>{for(const d of[-1,1]){add(H,sph(1),sk,[d*.545,-.02,-.02],[.065,.105,.08],[0,d*.3,0]);add(H,sph(1),mat('#d9805f',{sheen:0}),[d*.58,-.02,.018],[.03,.055,.04],[0,d*.3,0])}};
const lathe=(P,m,pr,sz=.86,f=null)=>{const c=new T.CatmullRomCurve3(pr.map(([r,y])=>V(r,y,0)));return surf(P,m,(u,v)=>{const p=c.getPoint(v),a=u*2*PI,r=max(p.x,.001)*(1+(f?f(a,v):0));return[r*sin(a),p.y,r*cos(a)*sz]},72,40)};
function hand(P,sk,p,r,s=1,d=1,open=0){const G=new T.Group();G.position.set(...p);G.rotation.set(...r);G.scale.setScalar(s);P.add(G);add(G,sph(1),sk,[0,-.045,0],[.068,.075,.05]);for(let i=0;i<4;i++){const x=(i-1.5)*.032;tube(G,sk,[[x,-.09,0],[x*(1.2+open*.5),-.135,.006-.03*(1-open)],[x*(1.3+open),-.165+.02*abs(i-1.5),.02-.05*(1-open)*-1]],u=>.021-.004*u,8,10)}tube(G,sk,[[d*.045,-.03,.02],[d*.085,-.06,.035],[d*.095,-.095,.04]],u=>.022-.004*u,8,10);return G}
function shoe(P,p,ry,c,sole='#ffffff',lace=1){const G=new T.Group();G.position.set(...p);G.rotation.y=ry;P.add(G);const m=cloth(c);add(G,sph(1),m,[0,.075,.045],[.095,.08,.155]);add(G,sph(1),m,[0,.12,-.03],[.082,.085,.085]);add(G,sph(1),mat(sole,{roughness:.5}),[0,.028,.04],[.106,.036,.172]);add(G,sph(1),mat(sole,{roughness:.5}),[0,.06,.15],[.078,.05,.06]);if(lace)for(const z of[.03,.075])tube(G,mat('#ffffff'),[[-.05,.142-z*.22,z],[0,.16-z*.2,z],[.05,.142-z*.22,z]],()=>.0095,8,8);return G}
const star=(P,m,p,r,rot=[0,0,0],t=.025)=>{const s=new T.Shape();for(let i=0;i<10;i++){const a=i*PI/5+PI/2,q=i%2?r*.48:r;s[i?'lineTo':'moveTo'](q*cos(a),q*sin(a))}s.closePath();return add(P,new T.ExtrudeGeometry(s,{depth:t,bevelEnabled:true,bevelSize:.012,bevelThickness:.012,bevelSegments:4}),m,p,1,rot)};
// arm: shoulder, elbow, wrist in body space
function arm(B,m,sk,S,E,W,r=[.088,.075],hr=[0,0,0],d=1,open=0,cuff=null){tube(B,m,[S,E,W],u=>r[0]+(r[1]-r[0])*u,22,18);if(cuff)add(B,new T.TorusGeometry(r[1]*.92,.022,14,32),cuff,W,1,[PI/2+hr[0],hr[1],hr[2]]);return hand(B,sk,W,hr,1.05,d,open)}
// ---------------------------------------------------------------- Mimi
export function mimi(S={}){const G=new T.Group(),B=new T.Group();G.add(B);S={skin:'#c98d63',hair:'#33201c',lash:1,iris:'#5a3420',browW:.017,...S};
  const teal='#1fa39a',tl=cloth(teal),dress=cloth('#ffb637'),in_=cloth('#fff3dc'),leg=cloth('#4b3a7c');
  for(const d of[-1,1]){tube(B,leg,[[d*.12,.45,0],[d*.125,.28,.01],[d*.125,.12,0]],()=>.075,12,16);shoe(B,[d*.13,0,0],d*.18,'#e0526e','#fff3dc')}
  lathe(B,dress,[[.02,.4],[.36,.38],[.375,.42],[.33,.6],[.265,.82],[.22,1.0],[.13,1.09]],.84,(a,v)=>v<.5?.045*cos(a*11)*(1-v*2):0);
  lathe(B,cloth('#f0852d'),[[.372,.385],[.392,.4],[.392,.44],[.365,.455]],.84,a=>.045*cos(a*11)*.9);
  const pk=new T.Group();pk.position.set(0,.68,.262);pk.rotation.x=-.18;B.add(pk);add(pk,new T.CapsuleGeometry(.05,.13,8,20),cloth('#f0852d'),[0,0,0],[1.4,1,.45],[0,0,PI/2]);tube(pk,mat('#c9ced9',{metalness:.8,roughness:.25,sheen:0}),[[.05,.02,.02],[.06,.14,.03]],()=>.014,6,10);add(pk,new T.TorusGeometry(.03,.012,10,24,PI*1.5),mat('#c9ced9',{metalness:.8,roughness:.25}),[.062,.175,.03],1,[0,0,-.8]);tube(pk,mat('#e0526e'),[[-.04,.02,.02],[-.05,.13,.03]],()=>.014,6,10);tube(pk,mat('#ffe9c9'),[[-.05,.13,.03],[-.053,.16,.032]],u=>.013*(1-u),6,10);
  const H=new T.Group();H.position.set(0,1.52,0);H.rotation.set(...(S.head||[0,0,0]));B.add(H);const sk=face(H,S);
  const a=S.arms||[[[-.22,.98,0],[-.4,.8,.06],[-.37,.6,.16]],[[.22,.98,0],[.42,.8,.06],[.38,.62,.18]]];arm(B,in_,sk,...a[0],[.085,.08],S.hr?.[0]||[-.3,0,-.1],1,S.open?.[0]||0,cloth('#f0852d'));arm(B,in_,sk,...a[1],[.085,.08],S.hr?.[1]||[-.3,0,.1],-1,S.open?.[1]||0,cloth('#f0852d'));
  // scarf: shell with a face opening, rim, folds and a soft cape
  const fx=.405,fy=.425,cy=-.015,R=[.605,.585,.585],shell=(u,v)=>{const th=v*PI,a=u*2*PI,x=sin(th)*sin(a),y=cos(th),z=sin(th)*cos(a),f=1+.012*sin(a*3+y*9)*(z<.3)+.05*max(0,-z)*(1-abs(y));return[x*R[0]*f,y*R[1]*f+.01,z*R[2]*f-.02]};
  surf(H,tl,shell,150,110,(u,v)=>{const[x,y,z]=shell(u,v);return!(z>0&&(x/fx)**2+((y-cy)/fy)**2<1)});
  const rim=[];for(let i=0;i<=40;i++){const q=i/40*2*PI,x=fx*sin(q)*1.0,y=cy+fy*cos(q);rim.push([x,y,R[2]*sqrt(max(.04,1-(x/R[0])**2-((y-.01)/R[1])**2))-.02])}
  tube(H,cloth('#38c2b6'),rim,()=>.032,90,14);
  const cape=(k,h,r0,r1,m,ph)=>surf(B,m,(u,v)=>{const a=u*2*PI,t=v,fr=.5+.5*cos(a),r=r0+(r1-r0)*sin(t*PI*.5)+.024*t*sin(a*7+ph)+.012*t*sin(a*13+ph*2);return[r*sin(a)*1.04,1.17-t*(h+.12*fr*k+.02*sin(a*5+ph)),r*cos(a)*.88+.02]},120,30);
  cape(1,.25,.33,.455,tl,.4);cape(.2,.13,.35,.41,cloth('#27b1a6'),2.1);
  star(B,mat('#ffd84a',{metalness:.35,roughness:.25,clearcoat:1}),[-.2,1.02,.375],.062,[-.35,-.4,.2]);
  // goggles pushed up on the head
  tube(H,cloth('#5a4034'),Array.from({length:25},(_,i)=>{const q=i/24*2*PI,y=.30+.10*cos(q),k=sqrt(1-(y/.585)**2)*1.035;return[.605*k*sin(q),y+.01,.6*k*cos(q)-.02]}),()=>.026,70,10,1);
  for(const d of[-1,1]){const g=new T.Group();g.position.set(d*.155,.43,.475);g.rotation.set(-.62,d*.28,0);H.add(g);add(g,new T.TorusGeometry(.105,.032,18,44),mat('#f2b445',{metalness:.75,roughness:.28,clearcoat:.6}));add(g,sph(1),mat('#8fe3ff',{roughness:.05,clearcoat:1,transparent:true,opacity:.75}),[0,0,0],[.1,.1,.045]);add(g,sph(1,16),new T.MeshBasicMaterial({color:'#fff'}),[-.035,.04,.045],[.022,.014,.006],[0,0,.6])}
  add(H,sph(1),mat('#f2b445',{metalness:.75,roughness:.28}),[0,.435,.51],[.045,.022,.022]);
  G.userData={B,H};return G}
// ---------------------------------------------------------------- Zip
export function zip(S={}){const G=new T.Group(),B=new T.Group();G.add(B);S={jaw:.44,browUp:.0,skin:'#b97a50',hair:'#241a2b',iris:'#3a2418',browW:.026,...S};const hood=cloth('#e8433f'),wh=cloth('#fff6e6'),sh=cloth('#2c3f7d'),sk0=skin(S.skin);
  const lg=S.legs||[[[-.12,.62,0],[-.135,.4,.02],[-.14,.14,0]],[[.12,.62,0],[.135,.4,.02],[.14,.14,0]]],ft=S.feet||[[-.145,0,0,-.2],[.145,0,0,.2]];
  lg.forEach((l,i)=>{tube(B,sk0,l,()=>.062,16,16);tube(B,sh,[l[0],[(l[0][0]*.45+l[1][0]*.55),(l[0][1]*.45+l[1][1]*.55),(l[0][2]*.45+l[1][2]*.55)],[l[1][0],l[1][1]+.0,l[1][2]]],u=>.105+.012*u,12,18);const k=.78,p=[0,1,2].map(j=>l[1][j]*(1-k)+l[2][j]*k);tube(B,wh,[p,l[2]],()=>.073,6,16);const f=ft[i];shoe(B,f.slice(0,3),f[3],'#ffcf3f','#ffffff')});
  add(B,sph(1),mat('#ffd9b0'),[lg[1][1][0]+.0,lg[1][1][1]-.045,lg[1][1][2]+.058],[.035,.016,.008],[0,0,.5]);
  lathe(B,sh,[[.02,.52],[.2,.53],[.245,.6],[.24,.7]],.82);lathe(B,hood,[[.2,.66],[.262,.68],[.275,.8],[.25,1.0],[.2,1.15],[.12,1.22]],.82);add(B,new T.TorusGeometry(.243,.03,16,60),cloth('#c22f35'),[0,.675,0],[1,.82,1],[PI/2,0,0]);
  const bolt=new T.Shape();[[.03,.12],[-.075,-.02],[-.01,-.02],[-.035,-.13],[.08,.03],[.012,.03]].forEach(([x,y],i)=>bolt[i?'lineTo':'moveTo'](x,y));add(B,new T.ExtrudeGeometry(bolt,{depth:.02,bevelEnabled:true,bevelSize:.01,bevelThickness:.01}),mat('#ffd84a',{roughness:.4}),[0,.92,.205],1.05,[-.12,0,0]);
  tube(B,hood,Array.from({length:20},(_,i)=>{const q=(i/19-.5)*2*PI*.93+PI;return[.225*sin(q),1.2+.035*cos(q)*-1,.2*cos(q)-.0]}),u=>.045+.045*sin(PI*u),50,14);for(const d of[-1,1])tube(B,wh,[[d*.075,1.17,.2],[d*.08,1.08,.235],[d*.075,1.0,.24]],u=>.011,8,8);
  const H=new T.Group();H.position.set(0,1.66,0);H.rotation.set(...(S.head||[0,0,0]));H.scale.setScalar(.95);B.add(H);const sk=face(H,S);ears(H,sk);
  const a=S.arms||[[[-.22,1.1,0],[-.4,.93,.02],[-.42,.72,.12]],[[.22,1.1,0],[.4,.93,.02],[.42,.72,.12]]];arm(B,hood,sk,...a[0],[.09,.08],S.hr?.[0]||[-.2,0,-.1],1,S.open?.[0]||0,cloth('#c22f35'));arm(B,hood,sk,...a[1],[.09,.08],S.hr?.[1]||[-.2,0,.1],-1,S.open?.[1]||0,cloth('#c22f35'));
  const hr=mat(S.hair,{roughness:.42,sheen:.4,sheenColor:new T.Color('#7a6aff')});add(H,new T.SphereGeometry(1,64,40,0,2*PI,0,PI*.6),hr,[0,.02,-.045],[HX*1.07,HY*1.1,HZ*1.08],[-.86,0,0]);
  // wind-swept spikes, all leaning to one side
  const R=(i,s)=>{const x=sin(i*127.1+s*311.7)*43758.5;return x-Math.floor(x)};
  for(let i=0;i<24;i++){const ring=i<9?0:i<18?1:2,n=[9,9,6][ring],q=(i%9)/n*2*PI+ring*.35,th=[1.02,.62,.22][ring],dx=sin(th)*sin(q),dy=cos(th),dz=sin(th)*cos(q);if(ring===0&&dz>.35)continue;const b=[dx*HX,dy*HY+.02,dz*HZ-.04],l=.13+.05*R(i,1),lean=.13;tube(H,hr,[[b[0]*.8,b[1]*.8,b[2]*.8],[b[0]*1.12+lean*.3,b[1]*1.13+.04,b[2]*1.13],[b[0]*1.18+lean+dx*l*.6,b[1]*1.14+.05+dy*l,b[2]*1.16+dz*l*.5]],u=>.155*sqrt(max(0,1-u**1.7))+.004,18,14,.85)}
  for(let i=0;i<5;i++){const x=-.33+i*.135;tube(H,hr,[[x-.06,.44,.17],[x-.01,.47,.33],[x+.08,.42,hz(min(x+.08,.35),.42,.07)],[x+.16,.355+.02*(i%2),hz(min(x+.16,.38),.355,.035)]],u=>.105*sqrt(max(0,1-u**1.8))+.004,18,14,.7)}
  // plaster on the cheek
  const f=q=>{const c=.055*cos(q),s=.022*sin(q);return[.33+c*.9-s*.4,-.06+c*.4+s*.9]};f.c=[.33,-.06];patch(H,mat('#ffe0b8',{roughness:.7}),f,.02);
  G.userData={B,H};return G}
// ---------------------------------------------------------------- Bobo
export function bobo(S={}){const G=new T.Group(),B=new T.Group();G.add(B);S={skin:'#cf956b',hair:'#4a2c1e',iris:'#4a2a1a',gap:1,browW:.022,eye:1.06,...S};const gr=cloth('#7ccb4f'),cr=cloth('#fff0c4'),or_=cloth('#ff8a3c');
  for(const d of[-1,1]){tube(B,gr,[[d*.11,.36,0],[d*.13,.2,.01],[d*.13,.1,.01]],()=>.105,10,16);add(B,sph(1),gr,[d*.135,.06,.05],[.115,.075,.16]);for(const k of[-1,0,1])add(B,sph(1,20),cr,[d*.135+k*.055,.045,.185],[.026,.026,.03])}
  lathe(B,gr,[[.02,.26],[.24,.27],[.31,.38],[.3,.55],[.24,.75],[.17,.86],[.1,.9]],.88);add(B,sph(1),cr,[0,.5,.185],[.205,.215,.1],[-.12,0,0]);
  tube(B,gr,[[0,.34,-.22],[0,.2,-.4],[.05,.16,-.58],[.14,.26,-.7]],u=>.13*(1-u)**.8+.012,26,18);
  const spike=(P,p,s,r)=>add(P,new T.ConeGeometry(.075,.13,20),or_,p,[s*.45,s,s],r);[[0,.78,-.235,.9,-1.0],[0,.6,-.3,1,-1.3],[0,.42,-.3,1,-1.7],[0,.3,-.41,.8,-.9],[.02,.27,-.52,.6,-.6]].forEach(([x,y,z,s,r])=>spike(B,[x,y,z],s,[r,0,0]));
  const H=new T.Group();H.position.set(0,1.27,0);H.rotation.set(...(S.head||[0,0,0]));B.add(H);const sk=face(H,S);
  const a=S.arms||[[[-.22,.74,0],[-.37,.6,.05],[-.36,.44,.15]],[[.22,.74,0],[.37,.6,.05],[.36,.44,.15]]];arm(B,gr,sk,...a[0],[.09,.082],S.hr?.[0]||[-.3,0,-.1],1,S.open?.[0]||0,or_);arm(B,gr,sk,...a[1],[.09,.082],S.hr?.[1]||[-.3,0,.1],-1,S.open?.[1]||0,or_);
  // dino hood, worn up
  const fx=.43,fy=.42,cy=-.03,R=[.615,.6,.6],sh=(u,v)=>{const th=v*PI,q=u*2*PI;return[sin(th)*sin(q)*R[0],cos(th)*R[1]+.02,sin(th)*cos(q)*R[2]-.03]};surf(H,gr,sh,150,110,(u,v)=>{const[x,y,z]=sh(u,v);return!(z>0&&(x/fx)**2+((y-cy)/fy)**2<1)&&y>-.5});
  const rim=[];for(let i=0;i<=40;i++){const q=i/40*2*PI,x=fx*sin(q),y=cy+fy*cos(q);rim.push([x,y,R[2]*sqrt(max(.04,1-(x/R[0])**2-((y-.02)/R[1])**2))-.03])}tube(H,or_,rim,()=>.03,90,14);
  for(const d of[-1,1]){add(H,sph(1),gr,[d*.27,.56,.1],[.125,.125,.12]);add(H,sph(1),gloss('#ffffff'),[d*.28,.575,.18],[.083,.083,.06]);add(H,sph(1),gloss('#1b1020'),[d*.275,.58,.225],[.04,.046,.025]);add(H,sph(1,14),new T.MeshBasicMaterial({color:'#fff'}),[d*.275+.014,.596,.247],[.012,.012,.006])}
  [[.63,-.05,1.15,-.1],[.55,-.32,1.1,-.65],[.36,-.52,1.05,-1.1],[.1,-.63,1,-1.55]].forEach(([y,z,s,r])=>spike(H,[0,y+.03,z],s*1.2,[r,0,0]));
  const hm=mat(S.hair,{roughness:.45});for(let i=0;i<5;i++){const x=-.2+i*.1;tube(H,hm,[[x,.45,hz(x,.42,-.02)],[x+.02,.39,hz(x+.02,.39,.04)],[x+.05-.03*i*.3,.325+.012*(i%2),hz(x+.04,.325,.03)]],u=>.075*sqrt(max(0,1-u**1.7))+.003,12,12,.6)}
  G.userData={B,H};return G}
// ---------------------------------------------------------------- Biscuit
export function biscuit(S={}){const G=new T.Group(),B=new T.Group();G.add(B);const or_=mat('#ff9a3d',{roughness:.8,sheen:.4,sheenColor:new T.Color('#ffc080')}),cr=mat('#fff1da',{roughness:.8,sheen:.3}),st=mat('#4a2430',{roughness:.8});
  const by=.5;add(B,sph(1,64),or_,[0,by,-.12],[.43,.42,.56]);add(B,sph(1),cr,[0,by-.1,.07],[.34,.33,.42]);
  for(const[x,z]of[[-.24,.22],[.24,.22],[-.26,-.42],[.26,-.42]]){tube(B,or_,[[x,.4,z],[x*1.02,.2,z],[x*1.02,.1,z+.01]],()=>.125,10,18);add(B,sph(1),or_,[x*1.02,.075,z+.05],[.145,.085,.175]);for(const k of[-1,0,1])add(B,sph(1,20),cr,[x*1.02+k*.062,.055,z+.19],[.04,.045,.045]);tube(B,st,[[x-.12*1.02,.25,z+.03],[x*1.02,.24,z+.128],[x+.12*1.02,.25,z+.03]],u=>.02*sin(PI*u),14,8)}
  const on=(q,z,o=.0)=>{const k=sqrt(max(0,1-((z+.12)/.56)**2));return[.432*k*sin(q),by+.422*k*cos(q)+o,z]};for(const z of[-.02,-.2,-.38,-.54])for(const d of[-1,1])tube(B,st,[.12,.4,.75,1.12+.12*sin(z*30)].map(q=>on(d*q,z+.02*sin(q*5))),u=>.036*sin(PI*(.12+.86*u))**.8,22,10,.7);
  const tl=[[0,.62,-.62],[.05,.62,-.86],[.24,.8,-.98],[.22,1.06,-.96],[.06,1.12,-.9]];tube(B,or_,tl,u=>.075,40,16);const tc=new T.CatmullRomCurve3(tl.map(p=>V(...p)));for(const u of[.35,.55,.75]){const a=tc.getPointAt(u-.03),b=tc.getPointAt(u+.03);tube(B,st,[a.toArray(),b.toArray()],()=>.081,4,16)}add(B,sph(1),st,[.045,1.12,-.895],[.09,.09,.09]);
  const H=new T.Group();H.position.set(0,.98,.42);H.rotation.set(...(S.head||[0,0,0]));B.add(H);const X=.5,Y=.42,Z=.42,z_=(x,y,o=0)=>Z*sqrt(max(.03,1-(x/X)**2-(y/Y)**2))+o;add(H,sph(1,72),or_,[0,0,0],[X,Y,Z]);
  for(const d of[-1,1]){add(H,sph(1),cr,[d*.115,-.15,.35],[.165,.125,.125]);add(H,sph(1),or_,[d*.36,.33,-.02],[.15,.15,.08],[0,0,-d*.4]);add(H,sph(1),mat('#ffb9a8'),[d*.355,.325,.04],[.09,.095,.045],[0,0,-d*.4]);add(H,sph(1),cr,[d*.44,-.12,.05],[.13,.14,.14]);
    const E=new T.Group();E.position.set(d*.185,.07,z_(.185,.07,-.035));E.rotation.y=d*.35;H.add(E);add(E,sph(1),gloss('#fffdf2'),[0,0,0],[.095,.1,.07]);const lk=S.look||[0,0];add(E,sph(1),gloss('#5a8f3a'),[lk[0]*.03,lk[1]*.03-.01,.042],[.06,.064,.035]);add(E,sph(1),gloss('#140a12'),[lk[0]*.03,lk[1]*.03-.01,.056],[.03,.044,.026]);add(E,sph(1,14),new T.MeshBasicMaterial({color:'#fff'}),[lk[0]*.03+.02,lk[1]*.03+.02,.08],[.013,.014,.006]);
    const L0=new T.Group(),L=new T.Group();L0.scale.set(.107,.112,.09);L0.rotation.z=-d*(S.tilt??.16);E.add(L0);L0.add(L);L.rotation.x=-1.3+(S.lid??.5)*1.75;add(L,new T.SphereGeometry(1,36,20,0,2*PI,0,PI/2),or_);tube(L,st,Array.from({length:11},(_,i)=>{const a=PI*i/10;return[cos(a),0,sin(a)*1.01]}),()=>.085,20,8);
    for(const[y,l]of[[.05,.13],[-.05,.15],[.14,.09]])tube(H,st,[[d*.485*sqrt(1-(y/Y)**2),y,.02],[d*(.485*sqrt(1-(y/Y)**2)-l*.45),y+.012,z_(.485-l*.45,y,.0)*.9],[d*(.47-l),y,z_(.47-l,y,.004)]],u=>.026*(1-u)**.8+.002,14,10,.7);
    for(const k of[0,1,2])add(H,sph(1,10),st,[d*(.12+k*.045),-.14-.03*(k%2),.465-.02*k],.0095);tube(H,mat('#ffffff'),[[d*.2,-.14,.42],[d*.42,-.12,.44],[d*.6,-.07,.38]],u=>.006*(1-u*.7),10,6);tube(H,mat('#ffffff'),[[d*.2,-.18,.42],[d*.41,-.2,.44],[d*.58,-.21,.38]],u=>.006*(1-u*.7),10,6)}
  add(H,sph(1),mat('#ff8fa0',{roughness:.3,clearcoat:.6}),[0,-.055,.475],[.065,.045,.04]);tube(H,st,[[0,-.09,.485],[0,-.15,.482]],()=>.009,6,8);tube(H,st,[[-.12,-.2,.445],[-.055,-.185,.482],[0,-.15,.482],[.055,-.185,.482],[.12,-.2,.445]],()=>.0095,24,8);
  for(const[x,l]of[[0,.19],[-.1,.13],[.1,.13]])tube(H,st,[[x*.9,.40,z_(x*.9,.40,-.0)],[x,.31,z_(x,.31,.004)],[x*.95,.40-l-.03,z_(x*.95,.37-l,.006)]],u=>.03*(1-u)**.7+.002,14,10,.7);
  add(B,new T.TorusGeometry(.3,.035,16,50),cloth('#2c6fd6'),[0,.72,.24],[1,.9,1],[1.15,0,0]);star(B,mat('#ffd84a',{metalness:.4,roughness:.25,clearcoat:1}),[0,.5,.5],.075,[-.25,0,0]);
  G.userData={B,H};return G}
