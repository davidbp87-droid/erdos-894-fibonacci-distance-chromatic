"""Erdos #894 finite shadow: Fibonacci distance graph thresholds.
D = distinct Fibonacci numbers {1,2,3,5,8,...} (lacunary, ratio -> phi).
G_N: vertices {0,...,N-1}, edge iff |u-v| in D.
Compute T(k)=max N such that G_N is k-colourable, for k=2..5, by exhaustive
sequential DFS (colour vertices in order; a vertex's forbidden colours are
those used at Fibonacci distances behind it -- this enumerates ALL
colourings up to the order, so exhaustion proves non-colourability).
Also find an explicit 6-colouring of G_614 by the same DFS with a cap.
"""
import json, sys, time
sys.setrecursionlimit(100000)
FIBS=[1,2]
while FIBS[-1]<100000: FIBS.append(FIBS[-1]+FIBS[-2])

def search(k,cap,node_limit=50_000_000):
    col=[]; best=[]; nodes=[0]
    def bt():
        nodes[0]+=1
        if nodes[0]>node_limit: raise TimeoutError
        if len(col)>len(best): best.clear(); best.extend(col)
        if len(col)>=cap: return True
        v=len(col); used={col[v-d] for d in FIBS if d<=v}
        for c in range(k):
            if c not in used:
                col.append(c)
                if bt(): return True
                col.pop()
        return False
    try:
        bt(); exhausted=True
    except TimeoutError:
        exhausted=False
    return exhausted,best,nodes[0]

def main():
    out={"fibonacci_distances_up_to_1000":[d for d in FIBS if d<=1000],"T":{},"witnesses":{},"nodes":{}}
    for k in (2,3,4,5):
        t=time.time(); exhausted,best,nodes=search(k,cap=10000)
        assert exhausted, f"k={k} search did not exhaust"
        out["T"][str(k)]=len(best); out["witnesses"][str(k)]=best; out["nodes"][str(k)]=nodes
        print(f"T({k})={len(best)} nodes={nodes} t={time.time()-t:.2f}s witness={''.join(map(str,best))}",flush=True)
    # 6-colouring witness to N=614 (cap; no claim that 615 is impossible)
    t=time.time(); exhausted,best,nodes=search(6,cap=614)
    assert len(best)==614
    out["six_colouring_N"]=614; out["six_colouring"]=best; out["six_nodes"]=nodes
    print(f"6-colouring of G_614 found, nodes={nodes} t={time.time()-t:.2f}s",flush=True)
    with open("data/results.json","w") as f: json.dump(out,f)
    print("wrote data/results.json")
if __name__=="__main__": main()
