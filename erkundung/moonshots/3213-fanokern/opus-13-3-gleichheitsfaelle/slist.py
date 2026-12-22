# Außerhalb der Stufen, ungeprüft, kein Status.
"""Write the colour-0 configurations (counting filters only) with their Omega counts m_P."""
import sys
from configs import configs, admissible, l0_list

pp = (int(sys.argv[1]), int(sys.argv[2]))
for S in configs(pp):
    if admissible(S, pp):
        l0 = l0_list(S, pp)
        print(*S, *[l0.count(P) for P in range(1, 8)])
