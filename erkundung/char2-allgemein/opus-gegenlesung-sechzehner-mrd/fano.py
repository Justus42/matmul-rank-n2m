"""Fano plane over GF(2): points, normals, ordered frames, boxes."""

POINTS = list(range(1, 8))


def pdot(a, b):
    return bin(a & b).count("1") & 1


def line(n):
    return [P for P in POINTS if pdot(P, n) == 0]


# ordered frames e = (n, P0, P1, P2), lexicographic
FRAMES = sorted(
    (n, P0, P1, P0 ^ P1)
    for n in POINTS
    for P0 in line(n)
    for P1 in line(n)
    if P1 != P0
)
assert len(FRAMES) == 42


def box(P, c):
    """Box (P, c) with colour c in {0, 1, 2}; index 0..20."""
    return (P - 1) * 3 + c


BOXES = [(P, c) for P in POINTS for c in range(3)]


def frame_boxes(e):
    n, P0, P1, P2 = e
    return [box(P0, 0), box(P1, 1), box(P2, 2)]


def incident_frames(B):
    """Indices of the ordered frames having box B, in frame order."""
    P, c = BOXES[B]
    return [i for i, e in enumerate(FRAMES) if e[1 + c] == P]
