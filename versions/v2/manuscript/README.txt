The least order in Khan, Hayat and Haidar's question on the additive four bound for joins
Haobo Ma and Wenlin Zhang, 2026
Creative Commons Attribution 4.0 International (CC BY 4.0)

Build the manuscript from this directory with Tectonic 0.17.0.

    tectonic note.tex

Alternatively, run pdflatex note.tex twice. The bibliography is inline.

Theorem 1 has a written proof and a Lean proof linked in the PDF.
Proposition 2 and Corollary 3 give the written reduction to graphs on
eight vertices with a partition into four pairs. Theorem 4 uses finite
enumeration. To reproduce it with Python 3.10 or newer, run

    python3 classify.py

Rows are numbered i = 0,1,2,3. Centre 8+i is adjacent to all vertices
outside its row and neither of the other two vertices 2i, 2i+1 in its row.
For each hexadecimal mask, bit j (least significant bit first) gives the
edge at position j, starting at zero, in lexicographic order on (u,v)
with 0 <= u < v < 8. A set bit means adjacency. Every representative is
the least mask among the 384 permutations preserving the pairs as a family.

For a prescribed basis with m centres, take 2i from each row, and also
8+i if i < m or 2i+1 otherwise. The numbers of graphs are 14392, 88, 0,
0, 0 for m from 0 through 4. The union of the orbits contains 14968
graphs for the fixed partition. There are 96 orbits. For each least mask,
the program tests all 495 subsets of size eight. Each tuple in the output
lists the number of centres in each basis, with one entry per basis.
The counts for (0,), (1,), (0,1) and (0,1,1,1,1) are 89, 5, 1 and 1.

For a second enumeration, use GCC or Clang with 32-bit unsigned int.

    cc -std=c11 -O3 direct.c -o direct
    ./direct > candidates.txt
    python3 classify.py candidates.txt

The C program scans all 2^28 masks in Gray code order and tests the five
prescriptions directly. For each vertex pair it counts basis members among
the endpoints and the symmetric difference of the open neighbourhoods.
The two centres of any pair of rows have four distinguishers automatically.
The comparison checks the entire set of 14480 (m, mask) pairs before
taking orbits. The SHA-256 of candidates.txt with LF endings is
1ce9726a67d4d890133407edb50985dcc1910359410b7b7112ff9ec4c2dd9adf

For the example of Khan, Hayat and Haidar in Theorem 7.2 of
arXiv:2612.29991v1, run

    python3 example.py

This checks all 4096 subsets of the graph and 8192 subsets of the join.
The minimum generator sizes are 8 and 13.
