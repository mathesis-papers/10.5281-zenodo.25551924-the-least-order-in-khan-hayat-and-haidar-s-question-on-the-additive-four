/* Independent scan of every outer graph for each of five prescribed bases.
   Output lines give the number of centres followed by the decimal edge mask. */
#include <stdio.h>

int main(void) {
    unsigned adj[12] = {0}, basis[5] = {0};
    int a[28], b[28], e = 0;
    for (int i = 8; i < 12; ++i) {
        for (int j = 0; j < i; ++j) {
            if (j / 2 == i - 8) continue;
            adj[i] |= 1u << j;
            adj[j] |= 1u << i;
        }
    }
    for (int i = 0; i < 8; ++i) {
        for (int j = i + 1; j < 8; ++j) {
            a[e] = i;
            b[e++] = j;
        }
    }
    for (int m = 0; m <= 4; ++m)
        for (int i = 0; i < 4; ++i)
            basis[m] |= (1u << (2*i)) | (1u << (i < m ? 8+i : 2*i+1));

    /* Consecutive binary reflected Gray codes differ in bit ctz(t). */
    for (unsigned t = 0; t < (1u << 28); ++t) {
        if (t) {
            int edge = __builtin_ctz(t);
            adj[a[edge]] ^= 1u << b[edge];
            adj[b[edge]] ^= 1u << a[edge];
        }
        for (int m = 0; m <= 4; ++m) {
            /* Two centres always have four distinguishers. For every other
               pair, take both endpoints and the symmetric difference. */
            for (int i = 0; i < 8; ++i) {
                for (int j = 0; j < 12; ++j) {
                    if (j >= i && j < 8) continue;
                    unsigned d = (adj[i] ^ adj[j]) | (1u << i) | (1u << j);
                    if (__builtin_popcount(basis[m] & d) < 4) goto reject;
                }
            }
            printf("%d %u\n", m, t ^ (t >> 1));
        reject: ;
        }
    }
    return 0;
}
