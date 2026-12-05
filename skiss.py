import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle, Polygon, FancyBboxPatch
fig, ax = plt.subplots(figsize=(10,13))
ax.set_xlim(0,10); ax.set_ylim(-1,13); ax.axis('off')
# ground
ax.add_patch(Rectangle((0,0),10,8.5,color='#b9a888'))
ax.plot([0,10],[8.5,8.5],'k',lw=2)
# hole
hx=4.5; hw=1.0
ax.add_patch(Rectangle((hx,0.6),hw,7.9,color='white',ec='k'))
ax.add_patch(Rectangle((hx,0.6),hw,3.4,color='#9ecbff'))  # water
ax.add_patch(Rectangle((hx,0.6),hw,0.45,color='#8a7a5c',hatch='..'))  # gravel
ax.text(hx+hw+0.15,3.9,'vattenyta\n(tryckgivaren\nslår om)',fontsize=9,va='center')
ax.text(hx+hw+0.15,0.8,'grus/sediment',fontsize=9,va='center')
ax.text(hx-0.15,4.5,'borrhål Ø150 mm\n≈15–16 m',fontsize=9,ha='right',va='center')
# probe
px=hx+hw/2
ax.add_patch(FancyBboxPatch((px-0.3,1.6),0.6,1.4,boxstyle='round,pad=0.03',fc='#ffcc66',ec='k'))
for s in (-1,1):
    ax.plot([px+s*0.3,px+s*0.5],[2.8,3.0],'k',lw=1.5); ax.plot([px+s*0.3,px+s*0.5],[1.8,1.6],'k',lw=1.5)
ax.add_patch(Polygon([[px-0.15,1.6],[px+0.15,1.6],[px,1.3]],fc='#666',ec='k'))
ax.annotate('PROB (3D-print, ballast ≈1 kg)\n• tryckgivare (vattennivå)\n• ultraljud nedåt (sediment)\n• fjäderben centrerar\n• tung spets för bottenstöt',
  xy=(px+0.3,2.3),xytext=(6.6,2.6),fontsize=9,arrowprops=dict(arrowstyle='->'))
ax.plot([px,px-0.3],[1.3,0.95],'w--',lw=0); 
# cable
ax.plot([px,px],[3.0,9.3],'k',lw=2)
ax.text(px+0.08,6.5,'CAT5e\n(+ ev.\nDyneema)',fontsize=8)
# guide funnel
ax.add_patch(Polygon([[px-0.6,9.0],[px+0.6,9.0],[px+0.12,8.5],[px-0.12,8.5]],fc='#888',ec='k'))
ax.annotate('styrtratt vid hålkant',xy=(px-0.5,8.8),xytext=(0.3,9.0),fontsize=9,arrowprops=dict(arrowstyle='->'))
# frame
ax.plot([3.2,3.6,5.8,6.2],[8.5,11.3,11.3,8.5],'#444',lw=4)
# measuring wheel
ax.add_patch(Circle((px,9.6),0.28,fc='#ddd',ec='k',lw=2))
ax.annotate('mäthjul + pulsgivare\n(djup ±1–2 cm)',xy=(px-0.28,9.6),xytext=(0.3,10.0),fontsize=9,arrowprops=dict(arrowstyle='->'))
# drum
ax.add_patch(Circle((px+0.2,10.75),0.45,fc='#c0d8c0',ec='k',lw=2))
ax.plot([px,px],[9.88,10.4],'k',lw=2)
ax.annotate('trumma Ø100 mm + släpring\nmotor m. pulsgivare + broms\n(strömmätning = bottenstöt)',xy=(px+0.65,10.8),xytext=(6.6,11.6),fontsize=9,arrowprops=dict(arrowstyle='->'))
# control box
ax.add_patch(FancyBboxPatch((7.0,8.7),2.4,1.4,boxstyle='round,pad=0.05',fc='#e8e8ff',ec='k'))
ax.text(8.2,9.4,'Styrlåda\nESP32-S3, H-brygga,\nbatteri, display',ha='center',va='center',fontsize=9)
ax.plot([6.0,7.0],[10.6,9.6],'k:',lw=1.5)
ax.set_title('Håldjupsmätare – konceptskiss (ej skala)',fontsize=14,weight='bold')
ax.text(0.2,-0.6,'Djup = mäthjul vid bottenstöt.  Vattennivå = mäthjul när trycket stiger.  Ultraljud = sediment/inbromsning (bara i vatten).',fontsize=9)
plt.savefig('konceptskiss.png',dpi=110,bbox_inches='tight')
