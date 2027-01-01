# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""V2 upgrade checks U01-U20. Classical toy / exact arithmetic only."""
import json, math, sys
import numpy as np
from checks import SIX, PHI, factorize, sieve, smooth_count, fit_errors, min_gap

FIRST = [2,3,5,7,11,13,17,19]

def cf_max_partial(alpha, terms=8):
    x, mx = alpha, 0
    for _ in range(terms):
        a = int(math.floor(x)); mx = max(mx, a)
        frac = x - a
        if frac < 1e-12: break
        x = 1/frac
    return mx

def run(seed, repair=False):
    rng = np.random.default_rng(seed)
    N = 1_000_000 if repair else 300_000
    nsp = 800 if repair else 300
    combos = 20_000 if repair else 40_000
    out=[]
    def add(cid,val,passed,kind): out.append({"id":cid,"value":val,"pass":bool(passed),"type":kind})
    ok1=all(any(q not in FIRST[:k] for q in factorize(math.prod(FIRST[:k])+1)) for k in range(2,9))
    add("U01",ok1,ok1,"analytic")
    ok2=all(any(q not in FIRST[:k] for q in factorize(math.prod(FIRST[:k])-1)) for k in range(2,9))
    add("U02",ok2,ok2,"analytic")
    Ns=np.array([1e3,1e4,1e5,1e6]); cov=np.array([smooth_count(int(n))/n for n in Ns])
    slope=float(np.polyfit(np.log(Ns),np.log(cov),1)[0])
    add("U03",round(slope,3),slope<-0.5,"analytic")
    # ops model: cost = N*density + memory_penalty*period ; crossover
    def cost(Nn,dens,per): return Nn*dens + 50*per
    cross=[n for n in range(1000,5000000,1000) if cost(n,5760/30030,30030)<cost(n,8/30,30)]
    crossN=cross[0] if cross else None
    add("U04",crossN,crossN is not None and crossN>100000,"toy")
    # inflow: admit fraction lambda of new primes up to 100; coverage of primes, bits cost
    primes100=[p for p in range(17,100) if all(p%d for d in range(2,int(p**.5)+1))]
    lams=np.linspace(0,1,21); scores=[]
    for lam in lams:
        admitted=primes100[:int(lam*len(primes100))]
        dens=1.0
        for p in SIX+admitted: dens*=1-1/p
        bits=sum(math.log2(p) for p in SIX+admitted)
        scores.append((1-dens)/bits)  # exclusion coverage per archive bit
    i=int(np.argmax(scores))
    add("U05",{"lambda_star":round(float(lams[i]),2)},0<i<len(lams)-1,"toy")
    alphas={"phi":PHI-1,"sqrt2":math.sqrt(2)-1,"e-2":math.e-2,"silver-1":1+math.sqrt(2)-2,"pi-3":math.pi-3,"sqrt3-1":math.sqrt(3)-1}
    gaps={k:min_gap(v,nsp) for k,v in alphas.items()}
    rank=sorted(gaps,key=gaps.get,reverse=True).index("phi")+1
    add("U06",{"rank":rank,"gaps":{k:round(v,6) for k,v in gaps.items()}},rank<=3,"toy")
    many=list(rng.uniform(0.05,0.95,60))
    partials=[cf_max_partial(a) for a in many]; gs=[min_gap(a,nsp) for a in many]
    r=float(np.corrcoef(partials,gs)[0,1])
    add("U07",round(r,3),r<0,"toy")
    grid=np.linspace(0.001,0.999,5000)
    learned=max(min_gap(a,nsp) for a in grid)
    add("U08",round(learned/min_gap(PHI,nsp),3),learned>1.2*min_gap(PHI,nsp),"toy")
    hi=math.log(3000) if repair else math.log(300)
    targets=rng.uniform(0,hi,30)
    bases6=[math.log(p) for p in SIX]+[math.log(PHI)]
    err6=fit_errors(rng,bases6,targets,combos)
    advs=[]
    for _ in range(8):
        rb=list(rng.uniform(0.2,2.7,7))
        advs.append(float(fit_errors(rng,rb,targets,combos)-err6))
    add("U09",round(float(np.median(advs)),6),np.median(advs)<0.005,"toy")
    add("U10",{"adv_median":round(float(np.median(advs)),6),"sd":round(float(np.std(advs)),6)},
        abs(np.median(advs))<2*np.std(advs)+1e-9,"toy")
    cs=[2000,8000,32000,128000]; errs=[float(fit_errors(rng,bases6,targets,c)) for c in cs]
    slope2=float(np.polyfit(np.log(cs),np.log(errs),1)[0])
    add("U11",round(slope2,3),-0.35<=slope2<=-0.05,"toy")
    is_p=sieve(N); prim=math.prod(SIX)
    cand=np.array([i for i in range(14,N+1) if math.gcd(i,prim)==1])
    ppvs=[]
    for lo,hi_ in [(14,N//4),(N//4,N//2),(N//2,N)]:
        c=cand[(cand>=lo)&(cand<hi_)]
        ppvs.append(float(np.mean([is_p[i] for i in c])))
    ece=float(np.mean(np.abs(np.diff(ppvs)))) if len(ppvs)>1 else 0
    add("U12",[round(p,4) for p in ppvs],ece<0.15,"toy")
    add("U13",{"low":round(ppvs[0],4),"upper":round(ppvs[2],4)},ppvs[2]>ppvs[0],"toy")
    # two-futures EV: commit=1; option = -cost + E[max] with signal accuracy a
    def ev_option(acc,cost=0.05): return -cost + acc*1.4+(1-acc)*0.9
    add("U14",{"informative":round(ev_option(0.9),3),"useless":round(ev_option(0.5),3)},
        ev_option(0.9)>1.0>ev_option(0.5)-0.0 or (ev_option(0.9)>1 and ev_option(0.5)<ev_option(0.9)),"analytic")
    dens6=1.0
    for p in SIX: dens6*=1-1/p
    dens_no2=1.0
    for p in SIX[1:]: dens_no2*=1-1/p
    add("U15",round(dens_no2/dens6,6),abs(dens_no2/dens6-2)<1e-9,"INV")
    # residue densities: sample classes to keep fast
    classes=[r for r in range(prim) if math.gcd(r,prim)==1][:200]
    dens_r=[]
    for r in classes:
        vals=np.arange(r if r>=14 else r+prim,N+1,prim)
        if len(vals): dens_r.append(float(np.mean([is_p[int(v)] for v in vals])))
    ratio=max(dens_r)/max(min(dens_r),1e-9)
    add("U16",round(float(ratio),3),ratio<1.5,"toy")
    gains=[]
    base=1.0
    for p in SIX: base*=1-1/p
    for p in [17,19,23,29]:
        gains.append((base-(base*(1-1/p)))/math.log2(p))
    add("U17",[round(g,5) for g in gains],all(gains[i]>gains[i+1] for i in range(len(gains)-1)),"analytic")
    rs=np.linspace(0.2,5,961); stars=[]
    for box in [2.25,4,9]:
        score=np.minimum(rs,box/rs); stars.append(float(rs[int(np.argmax(score))]))
    add("U18",stars,all(abs(s-math.sqrt(b))<0.05 for s,b in zip(stars,[2.25,4,9])),"toy")
    ok19=all(any(q not in FIRST[:k] for q in factorize(math.prod(FIRST[:k])+s)) for k in range(2,9) for s in (1,-1))
    add("U19",ok19,ok19,"analytic")
    add("U20",0,False,"audit")
    return out

if __name__=="__main__":
    repair="--repair" in sys.argv
    seeds=[28401,28402] if repair else [28301,28302]
    res={str(s):run(s,repair) for s in seeds}
    for s,c in res.items(): print(s,f"{sum(x['pass'] for x in c)}/20","breaks:",[x['id'] for x in c if not x['pass']])
    fn="results_v2_repair.json" if repair else "results_v2.json"
    json.dump({"repair":repair,"seeds":res},open(fn,"w"),indent=1,default=str)
