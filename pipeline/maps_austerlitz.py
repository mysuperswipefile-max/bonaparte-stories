"""Maps for the Austerlitz series. Run from repo root: python pipeline/maps_austerlitz.py
Needs Natural Earth geojson in geo/ (see pipeline/maps.py)."""
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"maps.py")).read().split("# ---- Map 1")[0]
exec(src)
SERIF="DejaVu Serif"
from matplotlib.patches import Ellipse
AL=AU; RU="#1f7a3a"
os.makedirs("assets/maps",exist_ok=True)
def save(fig,n): fig.savefig(f"assets/maps/{n}.png",facecolor=SEA); print(n)
def badge(ax,x,y,t,c,s=12): ax.text(x,y,t,fontsize=s,family=SANS,weight="black",color="white",ha="center",va="center",zorder=10,bbox=dict(boxstyle="round,pad=0.4",fc=c,ec="none"))
# ---- 1. Europe 1805: Boulogne to Austerlitz (opening map of part 1)
ext=(-5,24,40,57); fig,ax=base(ext,LAND50,RIV50,LAK50)
region(ax,2.0,46.4,"FRANCE",30,FR,0.75)
region(ax,-1.8,52.8,"BRITAIN",16,AL,0.75); region(ax,16.6,46.6,"AUSTRIA",19,AL,0.8); region(ax,22.0,54.0,"RUSSIA",17,AL,0.8)
city(ax,2.35,48.86,"Paris",big=True,dx=-0.3,ha="right")
city(ax,1.61,50.73,"BOULOGNE",dx=-0.3,dy=0.5,ha="right",size=15,big=True,color=FR)
city(ax,9.99,48.40,"ULM",dx=-0.3,dy=-0.45,ha="right",size=15,big=True,color=INK)
city(ax,16.37,48.21,"Vienna",dx=0.3,dy=-0.4,size=14,big=True)
city(ax,16.76,49.15,"AUSTERLITZ",dx=-0.2,dy=1.0,ha="right",size=16,big=True,color=AU)
arrow(ax,[(2.0,50.5),(6.0,49.6),(9.6,48.6)],FR,lw=8,rad=-0.1,label="AUG-OCT 1805",lpos=(5.5,51.6),lsize=13)
arrow(ax,[(10.4,48.3),(14.0,48.4),(16.0,48.25)],FR,lw=6,rad=0.1)
arrow(ax,[(16.4,48.5),(16.65,48.95)],FR,lw=6)
arrow(ax,[(23.5,51.0),(20.5,50.3),(17.4,49.4)],AL,lw=7,label="RUSSIANS",lpos=(21.0,51.2),lsize=13)
title(ax,ext,"1805 · EUROPE AGAINST NAPOLEON")
save(fig,"a1_europe"); plt.close(fig)
# ---- 2. Ulm: the envelopment, October 1805
ext=(6.8,13.2,46.9,50.6); fig,ax=base(ext,LAND10,RIV10,LAK10)
region(ax,12.2,49.6,"BAVARIA",15,INK,0.4)
city(ax,9.99,48.40,"ULM",dx=-0.1,ha="right",size=17,big=True,color=AU)
ax.plot(9.99,48.40,"o",ms=46,mfc="none",mec=AU,mew=3,zorder=6)
city(ax,10.78,48.72,"Donauwörth",dx=0.08,size=13); city(ax,11.58,48.14,"Munich",dx=0.08,size=13)
city(ax,8.40,49.01,"Karlsruhe",dx=0.08,size=13); city(ax,9.18,48.78,"Stuttgart",dx=-0.08,ha="right",size=13)
arrow(ax,[(8.0,49.8),(9.8,49.3),(10.7,48.85)],FR,lw=8,rad=-0.1,label="NAPOLEON",lpos=(8.6,50.15),lsize=13)
arrow(ax,[(10.8,48.6),(10.6,48.1),(10.25,48.15)],FR,lw=7,rad=-0.3)
badge(ax,10.0,47.6,"20 OCT 1805\nMACK SURRENDERS",AU,13)
title(ax,ext,"OCTOBER 1805 · THE TRAP OF ULM")
save(fig,"a2_ulm"); plt.close(fig)
# ---- 3. Vienna to Austerlitz, November 1805
ext=(14.6,18.4,47.4,50.2); fig,ax=base(ext,LAND10,RIV10,LAK10)
region(ax,16.0,49.7,"MORAVIA",17,INK,0.45)
city(ax,16.37,48.21,"VIENNA",dx=0.08,dy=-0.08,size=16,big=True,color=FR)
city(ax,16.61,49.19,"Brünn",dx=-0.08,ha="right",size=14)
city(ax,17.25,49.59,"Olmütz",dx=0.08,size=14)
city(ax,16.876,49.153,"AUSTERLITZ",dx=0.08,dy=-0.12,size=15,big=True,color=AU)
arrow(ax,[(16.5,48.35),(16.6,49.05)],FR,lw=7,label="NAPOLEON",lpos=(15.6,48.7),lsize=13)
arrow(ax,[(16.9,48.55),(17.15,49.45)],AL,lw=6,rad=0.2,label="KUTUZOV",lpos=(17.75,48.9),lsize=13)
badge(ax,16.3,47.75,"13 NOV: VIENNA'S BRIDGE TAKEN",FR,12)
title(ax,ext,"NOVEMBER 1805 · INTO MORAVIA")
save(fig,"a3_moravia"); plt.close(fig)
# ---- battlefield base (schematic): Goldbach stream, Pratzen plateau, ponds
def field(t):
    ext=(16.62,16.92,49.05,49.23); fig,ax=base(ext,LAND10,RIV10,LAK10)
    ax.add_patch(Ellipse((16.77,49.13),0.11,0.05,angle=60,fc="#a8915f",ec="#7a6640",lw=1.5,alpha=0.75,zorder=4))
    region(ax,16.80,49.165,"PRATZEN\nHEIGHTS",13,INK,0.85)
    gx=[16.745,16.735,16.72,16.715,16.71,16.72,16.735]; gy=[49.21,49.18,49.15,49.13,49.11,49.09,49.07]
    ax.plot(gx,gy,color=RIVER,lw=3,zorder=4); ax.text(16.70,49.175,"Goldbach",fontsize=11,family=SERIF,style="italic",color="#3d5a75",ha="right",zorder=5)
    for (x,y,w,h) in [(16.745,49.085,0.035,0.012),(16.785,49.09,0.03,0.010)]:
        ax.add_patch(Ellipse((x,y),w,h,fc="#9fc3dd",ec="#5b7f9b",lw=1.2,zorder=4))
    for x,y,n,dx in [(16.72,49.10,"Telnitz",-0.006),(16.72,49.12,"Sokolnitz",-0.006),(16.61,49.19,"",0),(16.776,49.19,"Santon",0.006)]:
        if n: city(ax,x,y,n,dx=dx,ha="right" if dx<0 else "left",size=13)
    city(ax,16.876,49.153,"Austerlitz",dx=0.006,dy=-0.006,size=13)
    city(ax,16.735,49.08,"Satschan ponds",dx=0.0,dy=-0.012,size=11,ha="center")
    title(ax,ext,t); return fig,ax,ext
# ---- 4. The bait: morning of 2 December
fig,ax,ext=field("2 DEC 1805 · 8 AM · THE BAIT")
arrow(ax,[(16.79,49.12),(16.75,49.105),(16.73,49.10)],AL,lw=8,rad=0.1,label="ALLIED COLUMNS",lpos=(16.85,49.10),lsize=12)
arrow(ax,[(16.80,49.14),(16.76,49.125),(16.73,49.12)],AL,lw=7,rad=0.1)
arrow(ax,[(16.66,49.06),(16.70,49.095)],FR,lw=6,label="DAVOUT",lpos=(16.66,49.075),lsize=12)
badge(ax,16.675,49.15,"SOULT\nHIDDEN IN FOG",FR,12)
badge(ax,16.675,49.185,"NAPOLEON",FR,12)
save(fig,"a4_bait"); plt.close(fig)
# ---- 5. The blow: Soult takes the Pratzen
fig,ax,ext=field("9 AM · ONE SHARP BLOW")
arrow(ax,[(16.69,49.15),(16.75,49.14),(16.775,49.135)],FR,lw=9,rad=-0.1,label="SOULT",lpos=(16.69,49.165),lsize=13)
arrow(ax,[(16.73,49.10),(16.725,49.11)],AL,lw=5)
badge(ax,16.86,49.125,"ALLIED ARMY\nCUT IN TWO",AL,12)
save(fig,"a5_blow"); plt.close(fig)
# ---- 6. The trap closes: the ponds
fig,ax,ext=field("AFTERNOON · THE TRAP CLOSES")
arrow(ax,[(16.78,49.13),(16.77,49.105),(16.76,49.095)],FR,lw=9,rad=0.1,label="NAPOLEON",lpos=(16.84,49.115),lsize=13)
arrow(ax,[(16.69,49.115),(16.712,49.118)],FR,lw=6)
arrow(ax,[(16.73,49.105),(16.745,49.088),(16.77,49.07)],AL,lw=6,rad=0.1)
badge(ax,16.80,49.065,"RETREAT ON THE ICE",AL,12)
save(fig,"a6_ponds"); plt.close(fig)
