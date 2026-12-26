# Erdos problem #894 - Fibonacci distance graph, exact small chromatic numbers

Finite partial result only. This does not solve Erdos problem #894 and
is not prize-eligible. #894 (finite colouring of Z avoiding monochromatic
differences from a lacunary sequence) was proved by Katznelson (2001)
and Peres-Schlag (2010); declared as prior work.

## Claim (exact finite computation)
Let D={1,2,3,5,8,...} be the distinct Fibonacci numbers (lacunary,
ratio -> golden ratio) and G_N the graph on {0,...,N-1} with edges
between vertices at distance in D. Let T(k) be the largest N with G_N
k-colourable. Then
  T(2)=2, T(3)=3, T(4)=8, T(5)=12 exactly,
and G_614 is 6-colourable (explicit colouring in data/results.json).
Hence chi(G_N)=1 (N=1), 2 (N=2), 3 (N=3), 4 (4<=N<=8), 5 (9<=N<=12),
6 (13<=N<=614). No claim about N>614 or chi of the infinite graph
beyond chi>=6.

## Method and verification
code/solve.py: exhaustive sequential DFS colouring vertices in order
(forbidden colours = colours used at Fibonacci distances behind);
exhaustion proves T(k) for k<=5 (node counts in data/results.json).
code/verify.py (stdlib only): checks witnesses directly, re-derives
T(k) by a differently organised exhaustive search, negative controls.
Run: sh run.sh (nice -n 10, seconds).

Novelty checks (2026-12-26, before computing; rechecked by values
before publishing): OEIS by description and by values (no matching
sequence located for these thresholds, so no b-file/Links values to
duplicate; nearest hit is a Fibonacci-prime distance graph, a
different distance set), Zenodo/DataCite by problem number, and
Erdos Problem a Day Dec-2026 submissions - no record of these exact
finite values located. Negative searches are not a priority proof.

Tools: AI assistance by Muse (Meta) Spark 1.3 wrote and ran the code and
checks. I authorised this work and did not personally check the
mathematics. Not peer reviewed.

Publication consent: yes.

Signed: David Balsa <davidbp87@gmail.com>
