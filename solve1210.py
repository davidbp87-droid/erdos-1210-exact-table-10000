import sys, time, json
from fractions import Fraction
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy import sparse

NMAX=10000
sieve=[True]*(NMAX+1); primes=[]
for i in range(2,NMAX+1):
    if sieve[i]:
        primes.append(i)
        if i*i<=NMAX:
            for j in range(i*i,NMAX+1,i): sieve[j]=False

def solve(n):
    ps=[p for p in primes if p<n]
    rows=[];cols=[]
    for r,p in enumerate(ps):
        for a in range(p,n,p):
            rows.append(r); cols.append(a-1)
    M=sparse.csr_matrix((np.ones(len(rows)),(rows,cols)),shape=(len(ps),n-1))
    obj=np.array([-1.0/(n-a) for a in range(1,n)])
    res=milp(obj, integrality=np.ones(n-1), bounds=Bounds(0,1),
             constraints=LinearConstraint(M,-np.inf,np.ones(len(ps))),
             options={'time_limit':120,'mip_rel_gap':0.0})
    assert res.x is not None, (n,res.message)
    sel=[a for a in range(1,n) if res.x[a-1]>0.5]
    val=sum(Fraction(1,n-a) for a in sel)
    psum=sum(Fraction(1,p) for p in ps)
    return {"n":n,"status":int(res.status),"gap":float(res.mip_gap) if res.mip_gap is not None else None,
            "dual_bound":float(-res.mip_dual_bound) if res.mip_dual_bound is not None else None,
            "M_num":val.numerator,"M_den":val.denominator,
            "D_float":float(val-psum),"A":sel}

if __name__=="__main__":
    lo,hi,step=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
    out=open(sys.argv[4],"w")
    t0=time.time(); cnt=0
    for n in range(lo,hi+1,step):
        r=solve(n); out.write(json.dumps(r)+"\n"); out.flush(); cnt+=1
        if cnt%200==0: print(lo,cnt,"n=",n,"elapsed",round(time.time()-t0,1),flush=True)
    print("done",lo,hi,cnt,round(time.time()-t0,1),flush=True)
