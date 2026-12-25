"""Het Spuihuis, Spui 1 / Rijkebuurtstraat 32, Bergen op Zoom (rijksmonument 9243) - FreeCAD-model van de buitenkant.
Draaien: scripts/bouw.sh. Document in mm; hieronder maten in meters. x = langs de voorgevel (links -> rechts vanaf het plein), y = naar achter, z = 0 = plein = NAP + 4,7 m.
[L] laserhoogte AHN + BAG-omtrek, [F] foto's, [A] aangenomen."""
import os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); NAAM='Spuihuis'
for f_ in('gereedschap','bekleding'): exec(compile(open(ROOT+'/scripts/%s.py'%f_).read(),f_+'.py','exec'))
from matplotlib.textpath import TextPath
from matplotlib.font_manager import FontProperties
G1='1 Spuihuis'; G2='2 Wit huis (Rijkebuurtstraat 32)'; G3='3 Klokkentoren'; G4='4 Zonwering (markiezen)'; G5='5 Daken'; G6='6 Achterzijde'; G7='7 Plein'
for n,b in(('bak',('voor0','voor1','voor2')),('zij',('zij0','zij1','zij2')),('panr',('panr0','panr1','panr2'))): TINT[n]=list(b)
STEEN['zij']=STEEN['bak']; STEEN['panr']=STEEN['pan']
def tekst(s,x,z,h,font='DejaVu Serif',b=None,draai=0):
    P=Polygon()
    for p in TextPath((0,0),s,size=100,prop=FontProperties(family=font,weight='bold')).to_polygons():
        if len(p)>3: P=P.symmetric_difference(Polygon(p).buffer(0))
    a=P.bounds; k=h/(a[3]-a[1]); kx=b/(a[2]-a[0]) if b else k; P=shapely.affinity.scale(P,kx,k,origin=(0,0)); a=P.bounds
    return shapely.affinity.translate(shapely.affinity.rotate(P,draai,origin=((a[0]+a[2])/2,(a[1]+a[3])/2)),x-(a[0]+a[2])/2,z-(a[1]+a[3])/2)
mal=lambda P,x,z:shapely.affinity.translate(P,x,z)
lijst=profiel
RB=lambda kl,n=700:[(i*68.,(i+1)*68.,kl) for i in range(n)]
def pannen(pts,soort,groep,buig=None):                     # golvende dakpannen: elke pan in 6 stroken over de breedte
    p=[V(*mm(q)) for q in pts]; n=V(0,0,0)
    for i in range(len(p)): n=n+(p[i]-p[0]).cross(p[(i+1)%len(p)]-p[0])
    n.normalize(); n=n if n.z>0 else n*-1; u=V(0,0,1).cross(n); u.normalize(); v=n.cross(u); o=min(p,key=lambda q:q.z)
    P=Polygon([((q-o).dot(u),(q-o).dot(v)) for q in p]).buffer(0); O_,U,V_,N=[np.array(tuple(a),float) for a in(o,u,v,n)]; x0,y0,x1,y1=P.bounds; B_,R_,K=220.,300.,6; prof=np.array([10,34,46,34,10,0,10.])
    def pt(a,b,i,r): s=(a/B_-np.floor(a[0]/B_+1e-9)) if False else None
    nx=int((x1-x0)/B_)+2; ny=int((y1-y0)/R_)+2; shapely.prepare(P); uit={0:[],1:[],2:[]}
    for r in range(ny):
        for c in range(nx):
            a0,b0=x0+c*B_-60,y0+r*R_; t=int(rng.integers(3))
            if not P.intersects(sbox(a0,b0,a0+B_,b0+R_)): continue
            for k in range(K):
                a,b=a0+k*B_/K,a0+(k+1)*B_/K; bx=sbox(a,b0,b,b0+R_); h=lambda uu,vv:prof[k]+(prof[k+1]-prof[k])*(uu-a)/(b-a)+30*(1-(vv-b0)/R_)+4
                W=lambda uu,vv,z=None:O_+uu*U+vv*V_+(h(uu,vv) if z is None else z)*N
                if P.covers(bx): q=[W(a,b0),W(b,b0),W(b,b0+R_),W(a,b0+R_)]; uit[t]+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])]; z0,z1=W(a,b0,0),W(b,b0,0); uit[t]+=[(z0,z1,q[1]),(z0,q[1],q[0])]
                else:
                    for g in getattr(P.intersection(bx),'geoms',[P.intersection(bx)]):
                        if g.geom_type!='Polygon' or g.area<50: continue
                        for d in shapely.constrained_delaunay_triangles(g).geoms: uit[t].append(tuple(W(*q) for q in list(shapely.geometry.polygon.orient(d).exterior.coords)[:3]))
    for t in uit:
        if uit[t]:
            q=np.array(uit[t],float)
            if buig: q[...,2]+=buig(q[...,0],q[...,1])-(O_[2]-((q[...,0]-O_[0])*N[0]+(q[...,1]-O_[1])*N[1])/N[2])
            naar_buf((groep,TINT[soort][t]),q)
# ================================================================ vensters en deur
def raam(w,h,kalf=.62,n=2):
    """schuifraam met witte kozijnen, middenstijl en kalf; oorsprong midden onder [F]"""
    zk=h*kalf; q=[box(-w/2,w/2,-12,150,0,h).cut(box(-w/2+95,w/2-95,-60,200,95,h-95)),box(-w/2+90,w/2-90,65,125,zk-32,zk+32)]
    q+=[box(-w/2+90+(w-180)*i/n-13,-w/2+90+(w-180)*i/n+13,75,118,95,h-95) for i in range(1,n)]+[box(-w/2+90,-w/2+140,60,120,95,zk),box(w/2-140,w/2-90,60,120,95,zk),box(-w/2+90,w/2-90,60,120,90,150)]
    if h>2100: q.append(box(-w/2+90,w/2-90,75,118,zk/2+30,zk/2+56))
    return [('kozijn',comp(q),'creme'),('glas',box(-w/2+60,w/2-60,100,106,60,h-60),'glas'),('dorpel',lijst([(-85,-95),(-85,-20),(60,10),(60,-95)],-w/2-70,w/2+70),'hardsteen')]
def zetraam(nm,w,h,mats,groep,**k):
    for dn,s,kl in raam(w,h,**k): reeks('%s - %s'%(nm,dn),s,mats,groep,kl)
def strek(w,h0=230):                             # gemetselde strek, licht waaierend
    n=max(9,round(w/78)); r=[]
    for i in range(n): a,b=[-w/2-10+(w+20)*k/n for k in(i,i+1)]; f=1+.13; r.append(Polygon([(a+3,6),(b-3,6),(b*f-3,h0),(a*f+3,h0)]))
    return comp([pp(p,-11-(i%3)*1.5,30) for i,p in enumerate(r)])
# ================================================================ 1. voorgevel [F]
L=14610.; M,_,_=vlak((0,0),(14.61,0)); ASX=[1870.,4610.,7350.,10090.,12830.]; WR=[(780,2680,1550),(4300,2640,1550),(7720,1760,1550)]; PX=[3240.,5980.,8720.,11460.]
gat=[]; vrij=[]; GV=G1+'/Voorgevel'; GR=G1+'/Vensters en deur'; XD=ASX[2]
for i,(z,h,w) in enumerate(WR):
    XX=[x for x in ASX if i or x!=XD]
    for x in XX: gat.append(box(x-w/2,x+w/2,-200,330,z,z+h)); vrij+=[sbox(x-w/2,z,x+w/2,z+h),sbox(x-w*.565-6,z+h,x+w*.565+6,z+h+232)]
    zetraam('Schuifraam %s'%('begane grond','verdieping 1','verdieping 2')[i],w,h,[M*schuif(x,0,z) for x in XX],GR,kalf=(.66,.66,.5)[i])
reeks('Strek boven raam',strek(1550),[M*schuif(x,0,z+h) for i,(z,h,w) in enumerate(WR) for x in ASX if i or x!=XD],GV,'strek')
gat.append(box(XD-790,XD+790,-300,420,0,3560)); vrij.append(sbox(XD-1000,0,XD+1000,3960))
W=sbox(0,0,L,9900).difference(shapely.union_all(vrij)); bekleed(assen(M),W.difference(sbox(0,0,L,600)).difference(shapely.union_all([sbox(x-370,600,x+370,9900) for x in PX])),RB('bak'),GV)
# geblokte pilasters: blokken van 7 lagen met een teruggelegde voeg
bl=[]; z=600.; P=[]
while z<9890: t=min(z+476,9900); bl.append(box(-370,370,-105,20,z,t)); P.append(sbox(-370,z,370,t)); z=t+68
MP=[M*schuif(x,0,0) for x in PX]; reeks('Pilaster - kern',comp(bl+[box(-335,335,-62,20,600,9900)]),MP,GV,'bakvoeg')
def eigen(f):
    global BUF; o,BUF=BUF,{}; f(); r,BUF=BUF,o; return r
def bk():
    U_=(V(0,-105,0),V(1,0,0),V(0,0,1),V(0,-1,0)); bekleed(U_,shapely.union_all(P),RB('bak'),'x')
    for e in(-1,1): bekleed((V(e*370,-105 if e>0 else 0,0),V(0,e,0),V(0,0,1),V(e,0,0)),shapely.union_all([sbox(0,p.bounds[1],105,p.bounds[3]) for p in P]),RB('bak'),'x')
for (_,kl),l in eigen(bk).items(): mesh('Pilaster - %s'%kl,np.concatenate(l).reshape(-1,3,3),GV,kl,MP)
# plint
pl=[(0,PX[0]-370),*[(a+370,b-370) for a,b in zip(PX,PX[1:])],(PX[-1]+370,L)]; q=[]
for a,b in pl:
    for c,d in(((a,XD-1000),(XD+1000,b)) if a<XD<b else ((a,b),)):
        if d-c>5: q.append(lijst([(-45,0),(-45,560),(-10,610),(20,610),(20,0)],c,d))
zet('Plint',_tr(comp(q+[box(x-400,x+400,-150,20,0,610) for x in PX]),M),GV,'plint')
# hoofdgestel met verkropping boven de pilasters, kroonlijst en fronton
FRZ=[(0,9900),(-60,9900),(-60,10060),(-85,10075),(-85,10230),(-110,10260),(-60,10290),(-60,10640),(-120,10700),(-120,10740),(0,10740)]; KR=[(0,10700),(-120,10700),(-190,10790),(-420,10800),(-420,10870),(-470,10960),(-500,11040),(-500,11075),(0,11130)]
sh=lambda pr,d:[(y-d if y<0 else y,z) for y,z in pr]
zet('Hoofdgestel',_tr(comp([lijst(FRZ,-20,L+20)]+[lijst(sh(FRZ,95),x-385,x+385) for x in PX]),M),GV,'creme'); zet('Kroonlijst',_tr(lijst(KR,-480,L+300),M),GV,'creme')
zet('Kroonlijst - omgezet om de hoeken',comp([box(-470,40,-60,900,10800,11080),box(-120,40,0,820,9900,10740)]),GV,'creme')
fa,fb,fz=PX[0]-870,PX[-1]+870,12830.; xm=(fa+fb)/2; PF=Polygon([(fa,11050),(fb,11050),(xm,fz)]); rk=(fz-11050)/(xm-fa)
tz=lambda a,b:Polygon([(fa,11050+a),(xm,fz+a),(fb,11050+a),(fb,11050+b),(xm,fz+b),(fa,11050+b)]).intersection(sbox(fa-1,11050,fb+1,2e4))
zet('Fronton - schuine lijsten',_tr(comp([pp(tz(-420,-120),-115,60),pp(tz(-300,-60),-240,60),pp(tz(-130,40),-440,60),pp(tz(-40,75),-500,60)]),M),GV,'creme'); IN_=Polygon([(fa,11050),(fb,11050),(xm,fz)]).difference(tz(-400,300))
KL_=shapely.Point(XD,11800).buffer(610,quad_segs=24); bekleed(assen(M*schuif(0,-40,0)),IN_.difference(KL_),RB('bak'),GV); zet('Fronton - achterwand',_tr(pp(PF,-38,330),M),GV,'bakvoeg')
zet('Fronton - loden afdekking',_tr(pp(Polygon([(fa-20,11120),(xm,fz+70),(fb+20,11120),(fb+20,11145),(xm,fz+100),(fa-20,11145)]),-505,350),M),GV,'lood')
# uurwerk
MK=M*schuif(XD,0,11800); uk=lambda p:shapely.affinity.scale(p,.885,.885,origin=(0,0)); ri=lambda a,b:shapely.Point(0,0).buffer(b,quad_segs=24).difference(shapely.Point(0,0).buffer(a,quad_segs=24)); zet('Uurwerk - wijzerplaat',_tr(pp(shapely.Point(0,0).buffer(610,quad_segs=24),-90,0),M*schuif(XD,0,11800)),GV,'zwart')
q=[ri(645,672),ri(410,416)]; BR=dict(XII=165,I=45,II=85,III=125,IIII=165,V=95,VI=130,VII=165,VIII=200,IX=130,X=95,XI=130)
for i,s in enumerate(('XII','I','II','III','IIII','V','VI','VII','VIII','IX','X','XI')): t=math.radians(90-30*i); q.append(tekst(s,520*math.cos(t),520*math.sin(t),150,b=BR[s],draai=-30*i))
q+=[sbox(-5,600,5,640)]+[shapely.affinity.rotate(sbox(-4,612,4,642),-6*i,origin=(0,0)) for i in range(60)]
wz=lambda l,g:shapely.affinity.rotate(Polygon([(-22,-110),(22,-110),(14,l*.6),(34,l*.7),(0,l),(-34,l*.7),(-14,l*.6)]),-g,origin=(0,0)); zet('Uurwerk - cijfers en wijzers',_tr(comp([pp(uk(p),-102,-88) for p in q]+[pp(uk(wz(370,40)),-118,-106),pp(uk(wz(560,108)),-130,-119),pp(shapely.Point(0,0).buffer(40),-134,-100)]),MK),GV,'goud')
# ingang [F]
MD=M*schuif(XD,0,0); q=[box(min(e*790,e*990),max(e*790,e*990),-150,60,0,3330) for e in(-1,1)]+[box(min(e*770,e*1010),max(e*770,e*1010),-175,60,0,330) for e in(-1,1)]+[box(min(e*830,e*950),max(e*830,e*950),-168,-140,420,3120) for e in(-1,1)]
q+=[lijst([(-150,3330),(-150,3420),(-175,3435),(-175,3560),(-150,3575),(-150,3760),(-210,3800),(-330,3815),(-350,3900),(-370,3950),(60,3990),(60,3330)],-1010,1010),box(-790,790,90,200,2520,2600)]+[box(min(e*700,e*790),max(e*700,e*790),40,220,0,3330) for e in(-1,1)]
bo=Polygon([(p.x,p.z) for p in BG(640,3270,600,2600).discretize(60)]); q.append(pp(sbox(-700,2600,700,3330).difference(bo.buffer(-1)),60,200)); st=shapely.union_all([shapely.LineString([(0,2610),(640*math.cos(t),2670+600*math.sin(t))]).buffer(17) for t in(.55,1.05,math.pi/2,math.pi-1.05,math.pi-.55)]+[shapely.Point(0,2640).buffer(230).difference(shapely.Point(0,2640).buffer(195)).intersection(sbox(-900,2600,900,3e3))]); q.append(pp(st.intersection(bo),95,150))
zet('Ingang - omlijsting',_tr(comp(q),MD),GR,'creme'); zet('Ingang - bovenlicht',_tr(pp(bo,125,131),MD),GR,'glas'); pn=[(e,z0,z1) for e in(-1,1) for z0,z1 in((230,820),(960,1500),(1620,2380))]
zet('Ingang - deuren',_tr(box(-700,700,130,190,60,2520).cut([box(-4,4,100,150,0,2600)]+[box(min(e*110,e*600),max(e*110,e*600),120,146,a,b) for e,a,b in pn]).fuse([box(min(e*150,e*560),max(e*150,e*560),134,150,a+40,b-40) for e,a,b in pn]),MD),GR,'deurgroen'); zet('Ingang - beslag',_tr(comp([Part.makeSphere(38,V(-60,95,1120)),box(-480,-230,122,134,900,950)]),MD),GR,'goud'); zet('Ingang - stoep',_tr(comp([box(-1150,1150,-620,60,0,110),box(-790,790,-60,200,0,160)]),MD),GR,'hardsteen')
zet("Ingang - naam 't Spuihuis",_tr(pp(tekst("'t Spuihuis",0,3665,120),-156,-148),MD),GR,'goud')
gl=comp([box(-15,15,-10,0,-90,120),buis((0,0,60),(0,-170,60),9),Part.makeCone(150,20,150,V(0,-190,240),V(0,0,1),360),Part.makeCone(70,60,30,V(0,-190,-110))]+[buis((62*math.cos(t),-190+62*math.sin(t),-90),(115*math.cos(t),-190+115*math.sin(t),240),6) for t in[i*math.pi/2+.78 for i in range(4)]]); MG=[M*schuif(x,-105,2950) for x in(PX[1]+130,PX[2]-130)]; reeks('Wandlantaarn ingang',gl,MG,GR,'ijzer'); reeks('Wandlantaarn ingang - glas',Part.makeCone(58,108,325,V(0,-190,-85)),MG,GR,'lamp')
mu=box(0,L,0,330,0,11050); mu.transformShape(M); zet('Voorgevel - muur',mu.cut([_tr(g,M) for g in gat]),G1+'/Muren','bakvoeg'); log('voorgevel')
# ================================================================ overige muren hoofdhuis [L]
Zs=9.05; VL=[(0,0),(14.61,0),(16.98,6.58),(6.44,10.39),(6.13,8.55),(.62,8.62)]; GM=G1+'/Zij- en achtergevels'
massa('Spuihuis',[(.03,.33),(14.72,.33),(16.98,6.58),(6.44,10.36),(6.13,8.55),(.62,8.62)],Zs,G1+'/Muren'); PL=[]
def wand(nm,A,B,z0,z1,ops,groep,kl='zij',P=None):
    M_,L_,_=vlak(A,B); P=P if P is not None else sbox(0,z0*1000,L_,z1*1000); g=[]
    for u,z,w,h in ops: g.append(sbox((u-w/2)*1000,z*1000,(u+w/2)*1000,(z+h)*1000)); GAT.setdefault(nm,[]).append(_tr(pp(g[-1],-250,330),M_)); PL.append((round(w*1000),round(h*1000),M_*schuif(u*1000,0,z*1000),groep))
    if kl: bekleed(assen(M_),P.difference(shapely.union_all(g)) if g else P,RB(kl),groep)
    return M_,L_
hoek=lambda l:Polygon([(0,0),(l*1000,0),(l*1000,11050),((l-.33)*1000,11050),((l-.33)*1000,9150),(0,9050)])
l_=math.hypot(8.62,.62); Mn,Ln=wand('Spuihuis',(.62,8.62),(0,0),0,Zs,[(2.2,1.75,.8,1.35)],GM,P=hoek(l_)); wand('Spuihuis',(6.13,8.55),(.62,8.62),0,Zs,[(1.9,5.0,.95,1.35),(3.9,5.2,.9,1.2)],GM); wand('Spuihuis',(6.44,10.36),(6.13,8.55),0,Zs-.4,[],GM); wand('Spuihuis',(16.98,6.58),(6.44,10.36),0,Zs,[(4.0,5.0,.95,1.35),(7.6,5.0,.95,1.35),(9.8,1.1,1.0,2.1)],GM)
Mr,Lr=wand('Spuihuis',(14.61,0),(16.98,6.58),8.2,Zs,[],GM); bekleed(assen(vlak((14.61,0),(14.72,.33))[0]),sbox(0,8200,340,11050),RB('zij'),GM)
zet('Zijgevel - goot en regenpijp',comp([_tr(comp([box(0,Ln-330,-200,20,8960,9110),buis((180,-80,150),(180,-80,8950),45),box(80,280,-160,10,7900,8250)]),Mn),_tr(box(0,vlak((6.13,8.55),(.62,8.62))[1],-160,20,8960,9090),vlak((6.13,8.55),(.62,8.62))[0]),_tr(box(0,vlak((16.98,6.58),(6.44,10.36))[1],-160,20,8960,9090),vlak((16.98,6.58),(6.44,10.36))[0])]),G5+'/Goten','lood')
ank=[Mn*schuif(u*1000,0,z*1000) for u,z in((1.6,8.1),(4.2,8.1),(6.8,8.1),(1.6,3.9),(4.2,3.9),(6.0,3.9))]; reeks('Muuranker',comp([box(-20,20,-32,5,-330,330),box(-42,42,-26,5,-18,18)]),ank,GM,'ijzer')
# ================================================================ 3. klokkentoren [F][L]
tx,ty_=7.35,1.78; h_=1.15; tz0,tz1=11.6,15.45; TP=[(tx-h_,ty_-h_),(tx+h_,ty_-h_),(tx+h_,ty_+h_),(tx-h_,ty_+h_)]; GAL=Polygon([(p.x,p.z) for p in BG(400,14720,400,13250).discretize(40)]); sn=[]; lm=[]; lw=[]
for i in range(4):
    Mt,Lt,_=vlak(TP[i],TP[(i+1)%4]); Pt=sbox(0,tz0*1000,Lt,tz1*1000); g=mal(GAL,Lt/2,0); sn.append(_tr(pp(g,-50,420),Mt)); LS_=[sbox(0,13000,330,tz1*1000),sbox(Lt-330,13000,Lt,tz1*1000),sbox(0,12900,Lt,13060),sbox(0,14960,Lt,tz1*1000)]; sb=shapely.union_all(LS_)
    bekleed(assen(Mt),Pt.difference(g.buffer(120).intersection(sbox(0,13250,9e3,9e4))).difference(sb),RB('bak'),G3); lw.append(_tr(pp(sb,-55,10),Mt)); bekleed(assen(Mt*schuif(0,-55,0)),sb,RB('bak'),G3); lw.append(_tr(pp(g.buffer(120).difference(g).intersection(sbox(0,13250,9e3,9e4)),-22,40),Mt))
    lm+=[_tr(staaf((Lt/2-400,60,z),(Lt/2+400,60,z),30,190) if False else profiel([(20,z),(170,z+110),(190,z+90),(40,z-20)],Lt/2-410,Lt/2+410),Mt) for z in range(13760,14640,215)]+[_tr(box(Lt/2-400,Lt/2+400,100,140,13560,13590),Mt)]
kern=prisma([mm(p) for p in TP],tz0*1000,tz1*1000).cut(box((tx-.85)*1000,(tx+.85)*1000,(ty_-.85)*1000,(ty_+.85)*1000,13100,15300)); zet('Toren - romp',kern.cut(sn),G3,'bakvoeg'); zet('Toren - lisenen en bogen',comp(lw),G3,'bakvoeg'); zet('Toren - galmborden',comp(lm).common(comp([_tr(pp(mal(GAL,Lt/2,0),0,300),vlak(TP[i],TP[(i+1)%4])[0]) for i in range(4)])),G3,'galm')
def vier(pr):                                    # vierkante profielring uit (halve breedte, z)
    f=[]; r=[[(-a,-a,z),(a,-a,z),(a,a,z),(-a,a,z)] for a,z in pr]
    for a,b in zip(r,r[1:]): f+=[(a[i],a[(i+1)%4],b[(i+1)%4],b[i]) for i in range(4)]
    s=veelvlak([r[0][::-1],r[-1]]+f); s.translate(V(tx*1000,ty_*1000,0)); return s
zet('Toren - kroonlijst',vier([(1180,15300),(1230,15330),(1230,15420),(1330,15500),(1400,15510),(1440,15600),(1440,15640)]),G3,'creme')
sp=[(1470,15640),(1465,15670),(1120,15890),(830,16210),(560,16700),(300,17340),(90,18000)]; zet('Toren - spits onderlaag',vier(sp),G3,'leidonker')
tk=[]; zz=[]; rr=[]; 
for (a,z),(b,zb) in zip(sp[1:],sp[2:]):
    n=max(1,round(math.hypot(a-b,zb-z)/130)); zz+=[z+(zb-z)*i/n for i in range(n)]; rr+=[a+(b-a)*i/n for i in range(n)]
zz.append(18000); rr.append(90); lt={0:[],1:[],2:[]}
for j in range(len(zz)-1):
    m=max(1,round(2*rr[j]/200)); o=.5*(j%2)
    for sd in range(4):
        c,s=[(1,0),(0,1),(-1,0),(0,-1)][sd]
        for i in range(-1,m+1):
            a0,a1=[min(max((i+o+e)/m,0),1)*2-1 for e in(.012,.988)]
            if a1-a0<.02: continue
            p=[(a0*(rr[j]+14),-(rr[j]+14),zz[j]+6),(a1*(rr[j]+14),-(rr[j]+14),zz[j]+6),(a1*(rr[j+1]+3),-(rr[j+1]+3),zz[j+1]+4),(a0*(rr[j+1]+3),-(rr[j+1]+3),zz[j+1]+4)]; p=[(tx*1000+x*c-y*s,ty_*1000+x*s+y*c,z) for x,y,z in p]; lt[int(rng.integers(3))]+=[(p[0],p[1],p[2]),(p[0],p[2],p[3])]
for k in lt: mesh('Toren - leien %d'%k,np.array(lt[k]),G3,'lei%d'%k)
o=(tx*1000,ty_*1000); zet('Toren - piron',_tr(draai([(125,17930),(95,18060),(42,18160),(30,18560),(24,18570),(24,18640),(16,18900),(12,19750)]),schuif(*o,0)),G3,'lood'); zet('Toren - vergulde bol',Part.makeSphere(115,V(*o,18750)),G3,'goud')
haan=Polygon([(-300,0),(-120,-60),(60,-70),(150,30),(190,150),(260,190),(215,215),(205,265),(160,280),(110,230),(60,110),(-60,80),(-150,150),(-210,270),(-330,300),(-390,200),(-360,90)]).buffer(12); hs=pp(haan,-9,9); zet('Toren - windhaan',_tr(comp([hs,box(-10,10,-10,10,-140,-40)]),App.Placement(V(*o,19750),App.Rotation(V(0,0,1),35)).toMatrix()),G3,'goud')
for i,(y,r) in enumerate(((-280,290),(330,240))): k=draai([(0,0),(20,0),(20,-30),(r,-15),(r*.97,30),(r*.78,r*.45),(r*.66,r*1.15),(r*.55,r*1.55),(r*.3,r*1.7),(0,r*1.72)]); k.translate(V(o[0],o[1]+y,13560)); zet('Toren - klok %d'%(i+1),k,G3,'brons')
zet('Toren - klokkenstoel',comp([box(o[0]-800,o[0]+800,o[1]+y-60,o[1]+y+60,14080,14200) for y in(-280,330)]),G3,'hout'); zet('Toren - vloer',box(o[0]-860,o[0]+860,o[1]-860,o[1]+860,13090,13130),G3,'hout'); zet('Toren - loodslabben',vier([(1165,11600),(1185,12420),(1160,12440)]),G3,'lood'); log('toren')
# ================================================================ 5. daken [L]
ZN=14.7; GD=G5+'/Hoofddak'; A,A1,B1,B,C,E0,D1,D=(0,0,9.1),(1.2,.05,11.0),(13.35,.05,11.0),(14.61,0,9.1),(16.98,6.58,9.1),(6.44,10.36,8.65),(6.13,8.55,9.2),(.62,8.62,9.1); R0,Rm,R1=(3.45,4.1,ZN),(6.2,4.1,ZN),(11.7,4.1,ZN)
def dak(nm,vlakken,extra,soort,groep):
    f=[]
    for v in list(vlakken)+list(extra): f+=[(v[0],v[i],v[i+1]) for i in range(1,len(v)-1)]
    pts=np.array([p for t in f for p in t]); zb=min(p[2] for p in pts)-.02
    # solid: per driehoek een prisma tot net onder de goot
    S=[]
    for t in f:
        a=[V(p[0]*1000,p[1]*1000,zb*1000-60) for p in t]; b=[V(*mm(p)) for p in t]
        if abs((a[1]-a[0]).cross(a[2]-a[0]).z)<2e4: continue
        S.append(veelvlak([[tuple(q) for q in a],[tuple(q) for q in b]]+[[tuple(a[i]),tuple(a[(i+1)%3]),tuple(b[(i+1)%3])] for i in range(3)]+[[tuple(a[i]),tuple(b[(i+1)%3]),tuple(b[i])] for i in range(3)]))
    zet(nm,comp(S),groep,'pan' if soort=='pan' else 'panr')
    for v in vlakken: pannen(v,soort,groep)
def uitb(v,d=.16):                               # onderrand iets over de goot laten steken
    return v
tus=lambda p,q,t:tuple(a+(b-a)*t for a,b in zip(p,q)); SCH=[]   # achterschild rechts is scheluw (goot niet evenwijdig aan de nok), laser -0,12 m
for i in range(12): e0,e1,n0,n1=tus(E0,C,i/12),tus(E0,C,(i+1)/12),tus(Rm,R1,i/12),tus(Rm,R1,(i+1)/12); SCH+=[[e0,e1,n1],[e0,n1,n0]]
def scheluw(x,y):                                # hoogte (mm) van het regelvlak goot E0-C / nok Rm-R1
    e,c,m,n=[np.array(p)*1000 for p in(E0,C,Rm,R1)]; lo,hi=np.full(x.shape,-.1),np.full(x.shape,1.1)
    def kr(t): a=e+(c-e)*t[...,None]; b=m+(n-m)*t[...,None]; return a,b,(b[...,0]-a[...,0])*(y-a[...,1])-(b[...,1]-a[...,1])*(x-a[...,0])
    s0=np.sign(kr(lo)[2])
    for _ in range(30): t=(lo+hi)/2; k=np.sign(kr(t)[2])==s0; lo=np.where(k,t,lo); hi=np.where(k,hi,t)
    a,b,_=kr(lo); return a[...,2]+(b[...,2]-a[...,2])*(y-a[...,1])/(b[...,1]-a[...,1])
dak('Hoofddak',[[A1,B1,R1,Rm,R0],[A,A1,R0],[D,A,R0],[B1,B,R1],[B,C,R1],[D1,D,R0,Rm]],SCH,'pan',GD); q=np.array([E0,C,R1,Rm]); k_=np.linalg.lstsq(np.c_[q[:,:2],np.ones(4)],q[:,2],rcond=None)[0]   # eerst plat vlak op dezelfde x,y, daarna buigen
pannen([(x,y,float(np.dot(k_,(x,y,1)))) for x,y,_ in q],'pan',GD,scheluw)
nok=lambda l,r=80:comp([s for a,b in l for s in(buis(mm(a),mm(b),r),Part.makeSphere(r,V(*mm(a))))]); zet('Hoofddak - vorsten',nok([(R0,R1),(D,R0),(A1,R0),(B1,R1),(C,R1)]),GD,'pan'); zet('Hoofddak - loodstrook',comp([buis(mm(E0),mm(Rm),45)]),GD,'lood')
def schoor(nm,x,y,a,b,z0,z1,kl,g):
    zet(nm,comp([box((x-a/2)*1000,(x+a/2)*1000,(y-b/2)*1000,(y+b/2)*1000,z0*1000,z1*1000),box((x-a/2)*1000-45,(x+a/2)*1000+45,(y-b/2)*1000-45,(y+b/2)*1000+45,z1*1000-160,z1*1000)]),g,'bakvoeg'); q=[(x-a/2,y-b/2),(x+a/2,y-b/2),(x+a/2,y+b/2),(x-a/2,y+b/2)]
    for i in range(4): m_,ll,_=vlak(q[i],q[(i+1)%4]); bekleed(assen(m_),sbox(0,z0*1000,ll,z1*1000-160),RB(kl),g)
schoor('Schoorsteen wit huis',16.05,3.05,.75,.5,11.2,14.55,'bak',G5+'/Schoorstenen')
KD=[(1.35,3.4)]; zet('Dakraam zijschild',_tr(comp([box(-330,330,-450,450,0,90).cut(box(-270,270,-390,390,-10,100))]),App.Placement(V(1450,5200,11480),App.Rotation(V(0,1,0),-58.8)).toMatrix()),GD,'lood')
# ================================================================ 2. wit huis [F][L]
WP=[(14.61,0),(25.11,-2.56),(27.04,3.39),(16.98,6.58)]; massa('Wit huis',WP,8.25,G2); Mw,Lw,_=vlak(WP[0],WP[1])
wand('Wit huis',WP[0],WP[1],0,8.25,[(1.95,4.75,1.35,2.4),(4.3,4.75,1.35,2.4),(9.2,4.75,1.35,2.4),(1.95,.85,1.35,2.45),(4.3,.85,1.35,2.45),(9.2,.85,1.35,2.45)],G2,None); Mz,Lz=wand('Wit huis',WP[1],WP[2],0,8.25,[(1.5,4.75,1.2,2.4),(4.6,4.75,1.2,2.4),(1.5,.85,1.2,2.45)],G2,None); wand('Wit huis',WP[2],WP[3],0,8.25,[(3,4.9,1.0,1.6),(7,4.9,1.0,1.6)],G2,None)
q=[_tr(comp([lijst([(-70,7840),(-70,7880),(-40,7900),(-40,8060),(-160,8120),(-300,8130),(-330,8270),(20,8270),(20,7840)],-30,l+30)]),m) for m,l in((Mw,Lw),(Mz,Lz))]; zet('Wit huis - gootlijst',comp(q),G2,'pleister'); zet('Wit huis - plint',comp([_tr(box(0,l,-25,10,0,420),m) for m,l in((Mw,Lw),(Mz,Lz))]),G2,'plint')
def bg_(w=1500,h=300):
    R=(w*w/4+h*h)/(2*h); a=math.asin(w/2/R); r=[]
    for i in range(17): t0,t1=[math.pi/2+a-2*a*k/17 for k in(i,i+1)]; r.append(Polygon([(q*math.cos(t),h-R+q*math.sin(t)) for q,t in((R,t0),(R,t1),(R+230,t1),(R+230,t0))]).buffer(-5,join_style=2))
    return comp([pp(p,-9-(i%3),20) for i,p in enumerate(r)])
reeks('Wit huis - ontlastingsboog',bg_(),[Mw*schuif(u*1000,0,3420) for u in(1.95,4.3)],G2,'boogbak')
zet('Wit huis - deur zijkant',_tr(comp([box(3900,5100,-30,60,0,2700).cut(box(4010,4990,-60,20,60,2590))]),Mz),G2,'creme'); zet('Wit huis - deurblad',_tr(box(4010,4990,0,30,60,2590).cut([box(a,b,-10,14,c,d) for a,b in((4110,4460),(4540,4890)) for c,d in((250,1050),(1250,2350))]),Mz),G2,'deurgroen')
zet('Wit huis - kelderluik',_tr(comp([box(6300,7500,-420,0,0,60),staaf((6900,-400,80),(6900,-20,560),1150,50)]),Mw),G2,'plint'); zet('Wit huis - regenpijpen',_tr(comp([buis((130,-75,100),(130,-75,7850),42),buis((Lw-150,-75,100),(Lw-150,-75,7850),42)]),Mw),G5+'/Goten','lood')
gl2=[Mw*schuif(3120,0,4150),Mw*schuif(6900,0,4150)]; reeks('Wandlantaarn wit huis',gl,gl2,G2,'ijzer'); reeks('Wandlantaarn wit huis - glas',Part.makeCone(58,108,325,V(0,-190,-85)),gl2,G2,'lamp')
r0,r1=(15.85,3.2,13.4),(22.85,1.25,13.4); W4=[(*p,8.28) for p in WP]; dak('Dak wit huis',[[W4[0],W4[1],r1,r0],[W4[1],W4[2],r1],[W4[2],W4[3],r0,r1]],[],'panr',G5+'/Dak wit huis'); zet('Dak wit huis - vorsten',nok([(r0,r1),(W4[1],r1),(W4[2],r1)]),G5+'/Dak wit huis','panr'); pt=Polygon([(0,8200),(Lr,8200),(vlak(WP[0],r0[:2])[1],13400)]); Mq=vlak((16.98,6.58),(14.61,0))[0]; zet('Wit huis - topgevel tussen de daken',_tr(pp(Polygon([(0,8200),(Lr,8200),(Lr-math.dist(WP[0],r0[:2])*1000,13430)]),0,240),Mq),G2,'pleister')
zet('Dakramen wit huis',comp([_tr(comp([box(-300,300,-390,390,-40,75).cut(box(-245,245,-335,335,40,200))]),App.Placement(V(*mm(p)),App.Rotation(V(1,0,0),52).multiply(App.Rotation(V(0,1,0),0))).toMatrix()) for p in((16.6,.75,10.05),)]),G5+'/Dak wit huis','lood')
# ================================================================ 4. markiezen: gestreepte kappen [F]
def markies(w,h,d,n):
    """ronde kap: boog in y,z van bovenkant raam naar voren; n banen om en om; met opstaande zijkanten en volant"""
    m=12; ar=[(-d*math.sin(t)-25,h*math.cos(t)-0) for t in np.linspace(0,math.pi/2,m)]; ar=[(y,z-h) for y,z in ar]; ar=[(y,z) for y,z in ar]+[(ar[-1][0],ar[-1][1]-150)]; gr=[];wi=[]
    for i in range(n):
        a,b=-w/2+w*i/n,-w/2+w*(i+1)/n; t=gr if i%2==0 else wi
        for (y0,z0),(y1,z1) in zip(ar,ar[1:]): p=[(a,y0,z0),(a,y1,z1),(b,y1,z1),(b,y0,z0)]; t+=[(p[0],p[1],p[2]),(p[0],p[2],p[3]),(p[2],p[1],p[0]),(p[3],p[2],p[0])]
    c=(-25,-h); kk=6
    for e in(-1,1):                              # zijkanten in waaiervormige banen vanuit het scharnierpunt
        for i,((y0,z0),(y1,z1)) in enumerate(zip(ar[:-1],ar[1:-1])): t=gr if (i//2)%2==0 else wi; q=((e*w/2,*c),(e*w/2,y0,z0),(e*w/2,y1,z1)); t+=[q,q[::-1]]
    fr=comp([buis((e*(w/2-12),*c),(e*(w/2-12),ar[k][0],ar[k][1]),9) for e in(-1,1) for k in(4,8,m-1)]+[buis((-w/2,ar[k][0]+8,ar[k][1]-8),(w/2,ar[k][0]+8,ar[k][1]-8),9) for k in(4,8,m-1)]+[box(-w/2-30,w/2+30,-60,0,-20,45)])
    return np.array(gr),np.array(wi),fr
T4=[('begane grond',1720,1250,900,14,[M*schuif(x,0,WR[0][0]+WR[0][1]+20) for x in ASX if x!=XD]),('verdieping 1',1720,1120,850,14,[M*schuif(x,0,WR[1][0]+WR[1][1]+20) for x in ASX]),('verdieping 2',1720,700,620,14,[M*schuif(x,0,WR[2][0]+WR[2][1]+10) for x in ASX]),('wit huis',1520,1150,850,12,[Mw*schuif(u*1000,0,z) for u in(1.95,4.3,9.2) for z in(7170,3320)])]
for nm,w,h,d,n,mt in T4: g_,w_,f_=markies(w,h,d,n); mesh('Markies %s - groene banen'%nm,g_,G4,'mgroen',mt); mesh('Markies %s - witte banen'%nm,w_,G4,'mwit',mt); reeks('Markies %s - frame'%nm,f_,mt,G4,'creme')
# ================================================================ 6. achterzijde [L]
massa('Aanbouw achter',[(8.3,9.65),(16.98,6.58),(18.1,7.58),(15.72,8.41),(16.15,9.53),(9.23,11.99)],3.1,G6); wand('Aanbouw achter',(16.15,9.53),(9.23,11.99),0,3.1,[(2,.9,1.1,1.5),(5.2,.1,1.0,2.2)],G6); wand('Aanbouw achter',(9.23,11.99),(8.3,9.65),0,3.1,[],G6); wand('Aanbouw achter',(15.72,8.41),(16.15,9.53),0,3.1,[],G6); wand('Aanbouw achter',(18.1,7.58),(15.72,8.41),0,3.1,[],G6)
zet('Aanbouw - platte dak',prisma([mm(p) for p in((8.35,9.7),(16.98,6.62),(18.0,7.55),(15.62,8.38),(16.05,9.47),(9.28,11.88))],3100,3130),G6,'dakgrijs')
massa('Tuinmuur',[(5.15,8.6),(5.45,8.6),(5.9,16.6),(5.6,16.6)],2.5,G6); wand('Tuinmuur',(5.6,16.6),(5.15,8.6),0,2.5,[],G6,'bak'); wand('Tuinmuur',(5.45,8.6),(5.9,16.6),0,2.5,[],G6,'bak'); zet('Tuinmuur - ezelsrug',prisma([mm(p) for p in((5.08,8.6),(5.52,8.6),(5.97,16.65),(5.53,16.65))],2500,2580),G6,'hardsteen')
zet('Schoorsteenkanaal achtergevel',_tr(box(1100,1600,-260,20,0,9000),vlak((6.13,8.55),(.62,8.62))[0]),G6,'bakvoeg'); m_=vlak((6.13,8.55),(.62,8.62))[0]*schuif(1100,-260,0); bekleed(assen(m_),sbox(0,0,500,8950),RB('zij'),G6)
# vensters zij- en achterkant en wit huis, massa's uitsnijden
for (w,h) in sorted({p[:2] for p in PL}): 
    mt=[p[2] for p in PL if p[:2]==(w,h)]; zetraam('Raam %dx%d'%(w/10,h/10),w,h,mt,'8 Overige vensters')
for nm,(g,l) in MAS.items(): s=fuse(l); c=GAT.get(nm,[]); zet(nm+' - massa',s.cut(c) if c else s,g,'pleister' if nm=='Wit huis' else 'bakvoeg')
BD=0
for (g,kl),l in sorted(BUF.items()): t=np.concatenate(l); BD+=len(t); mesh('%s - %s'%(g.split(' ',1)[1].replace('/',' '),kl),t,g,kl)
log('%d driehoeken bekleding'%BD)
# ================================================================ 7. plein [F]
zet('Plein - rode klinkers',prisma([mm(p) for p in((-3.3,-13.5),(33,-13.5),(33,12),(18.2,12),(18.2,7),(16.9,6.4),(-3.3,6.4))],-150,0),G7,'klinker')
pv=[]
for i in range(-1,9):
    for j in range(3): x=-.2+i*3.05; y=-3.6-j*3.1; pv.append((x,y))
pv=[(x,y) for x,y in pv if not(6.2<x+1.3<8.5) and x<27]; zet('Plein - vakken kinderkopjes',comp([box(x*1000,x*1000+2600,(y-2.45)*1000,y*1000,0,12) for x,y in pv]),G7,'keien'); zet('Plein - hardstenen band',comp([box(-3500,33000,-13750,-13500,-300,30),box(-3500,-3300,-13500,6400,-300,30)]),G7,'hardsteen')
bk_=comp([box(-650,650,-650,650,60,620).cut(box(-590,590,-590,590,120,700))]+[box(-670,670,-670,670,z,z+16) for z in(200,340,480)]+[box(a-60,a+60,b-60,b+60,0,60) for a in(-560,560) for b in(-560,560)]); MB=[schuif((7.35+e*2.45)*1000,-1700,0) for e in(-1,1)]; reeks('Plantenbak',bk_,MB,G7,'bakhout'); reeks('Plantenbak - aarde',box(-590,590,-590,590,120,560),MB,G7,'hout')
lan=comp([draai([(150,0),(150,60),(110,90),(110,700),(75,760),(60,900),(45,3300),(70,3330),(40,3400),(40,3450)]),Part.makeCone(95,185,420,V(0,0,3470)).cut(Part.makeCone(85,175,420,V(0,0,3470))).common(comp([box(-300,300,a-10,a+10,3400,3950) for a in(-120,0,120)]+[box(a-10,a+10,-300,300,3400,3950) for a in(-120,0,120)])),Part.makeCone(230,50,200,V(0,0,3890)),Part.makeCone(40,10,130,V(0,0,4090)),Part.makeCone(60,100,30,V(0,0,3445))]); ML=[schuif(x*1000,y*1000,0) for x,y in((-1.8,-7.2),(16.6,-6.4),(27.5,-7.5))]; reeks('Lantaarnpaal',lan,ML,G7,'lantgroen'); reeks('Lantaarnpaal - glas',Part.makeCone(82,172,410,V(0,0,3475)),ML,G7,'lamp')
bn=comp([box(-900,900,-200,200,430,470)]+[box(a-40,a+40,-190,190,0,430) for a in(-750,750)]); reeks('Bank',bn,[schuif(3.3e3,-520,0),schuif(11.4e3,-520,0)],G7,'hout')
_dub=[(round(p_.intersection(t_).area/1e6,2),tuple(round(k/1000,1) for k in a__[0])) for i_,(a__,p_) in enumerate(VLK) for b__,r__ in VLK[:i_] for t_ in[invlak(a__,b__,r__)] if t_ is not None and p_.intersection(t_).area>5e4]; log('DUBBEL: %d %s'%(len(_dub),_dub[:9]))
opslaan()
