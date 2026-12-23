exec(open('/home/hatch/workspace/theory/scripts/cpqr_staircase_drawings.py').read().split('fig,axes')[0])
fig,ax=plt.subplots(figsize=(11,13.75),dpi=220)
fig.patch.set_facecolor('#010208'); ax.set_facecolor('#010208')
rng=np.random.default_rng(5)
ax.scatter(rng.uniform(-1.25,1.25,1400),rng.uniform(-1.25,1.25,1400),s=rng.uniform(0.3,5,1400)**2/7,color='#d7e6ff',alpha=rng.uniform(0.04,0.45,1400),edgecolors='none',zorder=0)
total=0
for name,xy,mult,color in panels:
    if 'U(1)' in name or 'nothing' in name: continue
    n=len(xy); seg=[(xy[i],xy[k]) for i in range(n) for k in range(i+1,n)]; total+=len(seg)
    ax.add_collection(LineCollection(seg,colors=color,linewidths=0.9,alpha=0.08,zorder=1))
    ax.add_collection(LineCollection(seg,colors=color,linewidths=0.34,alpha=0.20,zorder=2))
    ax.scatter(xy[:,0],xy[:,1],s=300*mult,color=color,alpha=0.20,edgecolors='none',zorder=3)
    ax.scatter(xy[:,0],xy[:,1],s=44*mult,color='#ffffff',edgecolors=color,linewidths=1.2,zorder=4)
    print(name,len(seg))
print('total lines',total)
ax.scatter([0],[0],s=1600,color='#ffffff',alpha=0.20,edgecolors='none',zorder=5)
ax.scatter([0],[0],s=260,color='#ffffff',edgecolors='#ffe600',linewidths=2,zorder=6)
ax.set_xlim(-1.25,1.25); ax.set_ylim(-1.25,1.25); ax.set_aspect('equal'); ax.axis('off')
fig.text(0.5,0.945,'THE WHOLE STAIRCASE, OVERLAID',ha='center',color='#ffffff',fontsize=27,weight='bold',family='serif')
fig.text(0.5,0.915,f'E3 to E8 · six steps · {total:,} true lines · one center',ha='center',color='#cfe2ff',fontsize=13)
fig.text(0.5,0.03,'Crystal Prism Quantum Relativity — Cory Stephen Brent',ha='center',color='#9fb8dd',fontsize=11.5)
plt.tight_layout(rect=[0,0.05,1,0.90])
out='/home/hatch/workspace/theory/posters/cpqr-whole-staircase-overlay-2026-12-22.png'
plt.savefig(out,facecolor=fig.get_facecolor()); print(out)
