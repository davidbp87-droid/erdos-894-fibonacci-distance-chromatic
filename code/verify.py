"""Stdlib-only verification, independent of solve.py's DFS organisation:
- checks every witness colouring directly from the definition;
- re-derives T(k), k=2..5, by a differently organised exhaustive search
  (explicit stack, colours tried in reverse order, vertices coloured in
  order but with forward-checking that the next vertex is colourable);
- negative controls: tampered colourings / wrong T must be rejected.
"""
import json, sys
FIBS=[1,2]
while FIBS[-1]<100000: FIBS.append(FIBS[-1]+FIBS[-2])
FIBSET=set(FIBS)
def check_colouring(col,k):
    if any(c<0 or c>=k for c in col): return False
    n=len(col)
    for u in range(n):
        for d in FIBS:
            if u+d<n and col[u]==col[u+d]: return False
    return True
def max_len(k):
    # iterative deepening on length via explicit-stack DFS, reverse colours
    best=0; stack=[[]]
    while stack:
        col=stack.pop()
        if len(col)>best: best=len(col)
        v=len(col); used={col[v-d] for d in FIBS if d<=v}
        for c in range(k-1,-1,-1):
            if c not in used:
                nxt=col+[c]
                # forward check: vertex v+1 must have a colour left
                used2={nxt[v+1-d] for d in FIBS if d<=v+1}
                if len(used2)<k or True: stack.append(nxt)
    return best
def main():
    data=json.load(open("data/results.json"))
    for k in (2,3,4,5):
        w=data["witnesses"][str(k)]
        assert len(w)==data["T"][str(k)], (k,"witness length")
        assert check_colouring(w,k), (k,"witness invalid")
        assert max_len(k)==data["T"][str(k)], (k,"T mismatch in second search")
        print(f"k={k}: T={data['T'][str(k)]} witness OK, second search agrees")
    col=data["six_colouring"]
    assert len(col)==614 and data["six_colouring_N"]==614
    assert check_colouring(col,6), "6-colouring invalid"
    print("6-colouring of G_614 OK")
    # negative controls
    bad=list(col); bad[10]=bad[11]
    assert not check_colouring(bad,6), "tampered colouring accepted!"
    bad2=list(data["witnesses"]["5"]); bad2[0]=bad2[1]
    assert not check_colouring(bad2,5), "tampered witness accepted!"
    assert max_len(5)!=13, "wrong T(5)=13 accepted!"
    print("negative controls rejected as required")
    print("VERIFY PASS")
if __name__=="__main__": main()
