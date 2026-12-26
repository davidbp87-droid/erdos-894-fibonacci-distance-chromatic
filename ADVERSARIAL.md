# Adversarial self-audit (#894)
- Definition drift: D uses distinct Fibonacci numbers starting 1,2
  (the duplicate 1 in 1,1,2,3,5,... removed); vertices {0,...,N-1}.
  A different convention (starting 1,1 or vertices {1,...,N}) gives an
  isomorphic graph, same T(k).
- DFS completeness: colouring in vertex order, every proper colouring
  restricts to a DFS path; pruning only removes colours conflicting
  with an earlier Fibonacci-distance neighbour. Exhaustion = proof.
- The 6-colouring is a witness only; no optimality/T(6) claim. A
  search to length 615+ was not exhausted, so nothing is claimed.
- Second search in verify.py uses reverse colour order and explicit
  stack; witnesses checked directly from the definition.
- Negative controls: tampered colourings and T(5)=13 rejected.
