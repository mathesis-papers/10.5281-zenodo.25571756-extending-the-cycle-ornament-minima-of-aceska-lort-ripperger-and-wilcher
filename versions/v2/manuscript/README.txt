Square ornaments on difference distance magic oriented graphs
Haobo Ma and Wenlin Zhang (2026). CC BY 4.0.

Build the article with Tectonic 0.17.0 by running
    tectonic note.tex
Alternatively, run pdflatex note.tex twice. The references are inline.

Run the finite tests with Python 3 and assertions enabled
    python3 check.py

For each s from 1 to 256 the program checks the construction for
n in {s, s+1, 3s+7} and p in {s, s+1, 2s+3}. It computes all weights,
checks label coverage and signed sums, and evaluates the triangle
deficit using exact integers. It checks every partial sum for the extremal pairings over the
same s range. For s from 1 to 3 it examines every perfect matching on
4s positions and checks the sum bound and equality condition for each
matching with s distinct gaps, each repeated twice. At n = 8 it compares
the two-node sets for two squares obtained by direct cyclic labeling
and by matching. Rotations and interchange of the squares are redundant.

The article gives general proofs. The linked Lean declaration
square_ornaments_and_diagonal proves the square count criteria and
the lower bound on the common length for equal cycle and node counts.
