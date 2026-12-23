// Independent rebuild of the finite test in chatgpt-m19-f2-kopplungspreis-abschluss.md, sections 3-4.
// Written without Dot's image.cpp. Different representation and enumeration:
//  * vector quadrics are full 18-bit coefficient vectors (3 components x 6 monomials);
//    the gauge X*l is divided out by a reduced-echelon reduction, not by deleting monomials;
//  * line admissibility is tested by the formal cubic (sX a + tX b) x Q(s a + t b) == 0
//    (all four coefficients), not by reading off l from one coordinate;
//  * the mixed coefficient is the X0X1X2 coefficient of the formal cubic X x Q(X),
//    computed by polynomial multiplication; the Fano sum is only compared against it;
//  * Part A enumerates image spaces as sums of arbitrary subspaces of the seven W_P
//    and deduplicates by reduced echelon form (no local graph choices);
//  * Part B enumerates the full six-coordinate model directly: every multiset of six
//    classes from U = union of the W_P, 21 columns, all 63 nonzero H-rows on all
//    seven lines. It does not use the image reduction; it checks it.
use std::collections::HashMap;
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::{Arc, Mutex};
use std::thread;

const MONS: [(usize, usize); 6] = [(0, 0), (1, 1), (2, 2), (0, 1), (0, 2), (1, 2)];
const NBITS: usize = 18;

fn xb(x: u32, i: usize) -> u32 { (x >> i) & 1 }

// value of the vector quadric q at the point x (x in F2^3 as 3 bits)
fn eval(q: u32, x: u32) -> u32 {
    let mut r = 0;
    for c in 0..3 {
        for (m, &(i, j)) in MONS.iter().enumerate() {
            if xb(q, c * 6 + m) == 1 && xb(x, i) == 1 && xb(x, j) == 1 { r ^= 1 << c; }
        }
    }
    r
}

// lift convention bil(X_i X_j)(y, x) = y_i x_j for i <= j
fn bil(q: u32, y: u32, x: u32) -> u32 {
    let mut r = 0;
    for c in 0..3 {
        for (m, &(i, j)) in MONS.iter().enumerate() {
            if xb(q, c * 6 + m) == 1 && xb(y, i) == 1 && xb(x, j) == 1 { r ^= 1 << c; }
        }
    }
    r
}

fn cross(u: u32, v: u32) -> u32 {
    let mut r = 0;
    for z in 0..3 {
        let (i, j) = ((z + 1) % 3, (z + 2) % 3);
        r |= ((xb(u, i) & xb(v, j)) ^ (xb(u, j) & xb(v, i))) << z;
    }
    r
}

// formal cubic X x Q(X): returns the full coefficient table, key = exponent code e0+4e1+16e2
fn formal_cross(q: u32) -> HashMap<u32, u32> {
    let mut poly: HashMap<u32, u32> = HashMap::new();
    for z in 0..3 {
        let (i, j) = ((z + 1) % 3, (z + 2) % 3);
        // (X x Q)_z = X_i Q_j + X_j Q_i  (char 2)
        for &(lin, comp) in &[(i, j), (j, i)] {
            for (m, &(a, b)) in MONS.iter().enumerate() {
                if xb(q, comp * 6 + m) == 1 {
                    let mut e = [0u32; 3];
                    e[lin] += 1; e[a] += 1; e[b] += 1;
                    let key = e[0] + 4 * e[1] + 16 * e[2];
                    *poly.entry(key).or_insert(0) ^= 1 << z;
                }
            }
        }
    }
    poly
}

fn mixed_formal(q: u32) -> u32 { *formal_cross(q).get(&(1 + 4 + 16)).unwrap_or(&0) }

fn rref(vs: &[u32]) -> Vec<u32> {
    let mut piv = [0u32; 32];
    for &v0 in vs {
        let mut v = v0;
        for b in (0..32).rev() {
            if (v >> b) & 1 == 0 { continue; }
            if piv[b] != 0 { v ^= piv[b]; } else { piv[b] = v; break; }
        }
    }
    // full reduction
    for b in 0..32 {
        if piv[b] == 0 { continue; }
        for c in (b + 1)..32 {
            if piv[c] != 0 && (piv[c] >> b) & 1 == 1 { piv[c] ^= piv[b]; }
        }
    }
    let mut out: Vec<u32> = piv.iter().cloned().filter(|&x| x != 0).collect();
    out.sort();
    out
}

fn rank_of(vs: &[u32]) -> usize { rref(vs).len() }

#[allow(dead_code)]
struct Ctx {
    canon: Vec<u32>,        // canonical class representative of each 18-bit vector
    line_n: [u32; 7],       // normal of line L
    tab: Vec<u8>,           // tab[v*8+L] = 0xFF if not admissible on L, else phi (3 bits)
    mixed: Vec<u32>,        // mixed coefficient (formal) of each 18-bit vector
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let do_full = !args.iter().any(|a| a == "--no-full");
    let nthreads: usize = 4;

    // ---------- gauge and canonical representatives ----------
    let mut gauge = vec![];
    for k in 0..3 {
        let mut g = 0u32;
        for c in 0..3 {
            let (a, b) = if c <= k { (c, k) } else { (k, c) };
            let m = MONS.iter().position(|&p| p == (a, b)).unwrap();
            g |= 1 << (c * 6 + m);
        }
        gauge.push(g);
    }
    let gr = rref(&gauge);
    assert_eq!(gr.len(), 3);
    let reduce = |v0: u32| -> u32 {
        let mut v = v0;
        for &g in gr.iter().rev() {
            let p = 31 - g.leading_zeros();
            if (v >> p) & 1 == 1 { v ^= g; }
        }
        v
    };
    let n = 1usize << NBITS;
    let canon: Vec<u32> = (0..n as u32).map(|v| reduce(v)).collect();
    // linearity of the representative map and gauge invariance
    for v in 0..n as u32 {
        for &g in &gauge { assert_eq!(canon[(v ^ g) as usize], canon[v as usize]); }
    }
    for _ in 0..1 {
        for v in (0..n as u32).step_by(97) {
            for w in (0..n as u32).step_by(1013) {
                assert_eq!(canon[(v ^ w) as usize], canon[v as usize] ^ canon[w as usize]);
            }
        }
    }
    let reps: Vec<u32> = (0..n as u32).filter(|&v| canon[v as usize] == v).collect();
    println!("[gauge] quotient A has {} classes (expected 2^15 = 32768)", reps.len());
    assert_eq!(reps.len(), 32768);

    // ---------- mixed coefficient ----------
    let mixed: Vec<u32> = (0..n as u32).map(|v| mixed_formal(v)).collect();
    let mut fano_ok = true;
    for v in 0..n as u32 {
        let mut s = 0;
        for p in 1..8u32 { s ^= cross(p, eval(v, p)); }
        if s != mixed[v as usize] { fano_ok = false; }
    }
    for &g in &gauge { assert!(formal_cross(g).values().all(|&c| c == 0)); }
    println!("[mixed] X0X1X2-coefficient of X x Q equals sum_P P x Q(P) for all 2^18 quadrics: {}", fano_ok);
    assert!(fano_ok);
    // the nine X_i^2 X_j monomials have even evaluation sums over the 7 points, X0X1X2 odd
    {
        let mut odd = vec![];
        for e0 in 0..4u32 { for e1 in 0..4u32 { for e2 in 0..4u32 {
            if e0 + e1 + e2 != 3 { continue; }
            let mut s = 0;
            for p in 1..8u32 {
                let val = (if e0 > 0 { xb(p, 0) } else { 1 }) & (if e1 > 0 { xb(p, 1) } else { 1 }) & (if e2 > 0 { xb(p, 2) } else { 1 });
                s ^= val;
            }
            if s == 1 { odd.push((e0, e1, e2)); }
        }}}
        println!("[mixed] cubic monomials with odd Fano evaluation sum: {:?}", odd);
        assert_eq!(odd, vec![(1, 1, 1)]);
    }

    // ---------- lines ----------
    let mut line_pts = vec![];
    let mut line_n = [0u32; 7];
    for nn in 1..8u32 {
        let pts: Vec<u32> = (1..8u32).filter(|&x| (nn & x).count_ones() % 2 == 0).collect();
        assert_eq!(pts.len(), 3);
        assert_eq!(cross(pts[0], pts[1]), nn);
        line_n[(nn - 1) as usize] = nn;
        line_pts.push(pts);
    }
    // admissibility by the formal cubic, phi from every ordered basis
    let mut tab = vec![0xFFu8; n * 8];
    let mut basis_checks: u64 = 0;
    for v in 0..n as u32 {
        for l in 0..7 {
            let pts = &line_pts[l];
            let mut phi_seen: Option<u32> = None;
            let mut adm_seen: Option<bool> = None;
            for &a in pts { for &b in pts {
                if a == b { continue; }
                let aa = eval(v, a); let bb = eval(v, b);
                let mm = eval(v, a ^ b) ^ aa ^ bb; // st-coefficient of Q(sa+tb)
                let c3 = cross(a, aa);
                let c21 = cross(a, mm) ^ cross(b, aa);
                let c12 = cross(a, bb) ^ cross(b, mm);
                let c03 = cross(b, bb);
                let adm = c3 == 0 && c21 == 0 && c12 == 0 && c03 == 0;
                if let Some(x) = adm_seen { assert_eq!(x, adm); } else { adm_seen = Some(adm); }
                if adm {
                    let la = if aa != 0 { assert_eq!(aa, a); 1 } else { 0 };
                    let lb = if bb != 0 { assert_eq!(bb, b); 1 } else { 0 };
                    assert_eq!(mm, (if lb == 1 { a } else { 0 }) ^ (if la == 1 { b } else { 0 }));
                    let phi = (if la == 1 { b } else { 0 }) ^ bil(v, b, a);
                    if let Some(x) = phi_seen { assert_eq!(x, phi); } else { phi_seen = Some(phi); }
                    basis_checks += 1;
                }
            }}
            if adm_seen.unwrap() { tab[(v as usize) * 8 + l] = phi_seen.unwrap() as u8; }
        }
    }
    println!("[rows] admissibility and phi identical on all 6 ordered bases of each line ({} admissible (quadric,basis) pairs)", basis_checks);
    // gauge elements: admissible everywhere, phi linear in the normal => global column operation
    for &g in &gauge {
        let mut phis = [0u32; 8];
        for l in 0..7 { assert!(tab[g as usize * 8 + l] != 0xFF); phis[line_n[l] as usize] = tab[g as usize * 8 + l] as u32; }
        for n1 in 1..8usize { for n2 in 1..8usize { if n1 != n2 {
            assert_eq!(phis[n1 ^ n2], phis[n1] ^ phis[n2]);
        }}}
    }
    println!("[rows] gauge quadrics X*l are admissible on every line and their phi is linear in N");
    // admissibility and phi are linear (needed for the elimination by subspaces)
    let ctx = Arc::new(Ctx { canon, line_n, tab, mixed });

    // ---------- W_0, W_P ----------
    let eps = |v: u32, p: u32| cross(p, eval(v, p));
    let w0: Vec<u32> = reps.iter().cloned().filter(|&v| (1..8u32).all(|p| eps(v, p) == 0)).collect();
    println!("[W] W_0 = {:?} (dimension {})", w0, rank_of(&w0));
    assert_eq!(w0.len(), 2);
    let wall = w0[1];
    let mut wp: Vec<Vec<u32>> = vec![];
    for p in 1..8u32 {
        let s: Vec<u32> = reps.iter().cloned().filter(|&v| (1..8u32).all(|pp| pp == p || eps(v, pp) == 0)).collect();
        assert_eq!(s.len(), 8);
        let img: Vec<u32> = s.iter().map(|&v| eps(v, p)).collect();
        let mut im = img.clone(); im.sort(); im.dedup();
        assert_eq!(im.len(), 4); // W_P / W_0 = P^perp
        for &x in &im { assert_eq!((x & p).count_ones() % 2, 0); }
        wp.push(s);
    }
    // eps : A -> sum_P P^perp is onto with kernel W_0 (dimension count 15 = 1 + 14)
    {
        let mut images: Vec<u32> = vec![];
        for &v in &reps {
            let mut code = 0u32;
            for p in 1..8u32 { code |= eps(v, p) << (3 * (p - 1)); }
            images.push(code);
        }
        let mut im = images.clone(); im.sort(); im.dedup();
        assert_eq!(im.len(), 1 << 14);
    }
    println!("[W] every W_P has 8 elements (dimension 3) and eps_P maps it onto P^perp; eps: A -> (+)P^perp is onto, kernel W_0");
    let mut uni: Vec<u32> = wp.iter().flatten().cloned().collect();
    uni.sort(); uni.dedup();
    println!("[W] U = union of the W_P has {} classes", uni.len());

    // ---------- Part A: image spaces as sums of subspaces of the W_P ----------
    let mut subs: Vec<Vec<Vec<u32>>> = vec![];
    for s in &wp {
        let mut seen: Vec<Vec<u32>> = vec![];
        for mask in 0u32..256 {
            let gens: Vec<u32> = (0..8).filter(|&i| (mask >> i) & 1 == 1).map(|i| s[i]).collect();
            let r = rref(&gens);
            if !seen.contains(&r) { seen.push(r); }
        }
        assert_eq!(seen.len(), 16);
        subs.push(seen);
    }
    let mut images: HashMap<Vec<u32>, ()> = HashMap::new();
    let mut leaves: u64 = 0;
    fn rec(p: usize, cur: Vec<u32>, subs: &Vec<Vec<Vec<u32>>>, out: &mut HashMap<Vec<u32>, ()>, leaves: &mut u64) {
        if p == 7 { *leaves += 1; out.insert(cur, ()); return; }
        for u in &subs[p] {
            let mut g = cur.clone(); g.extend(u.iter().cloned());
            let r = rref(&g);
            if r.len() > 6 { continue; }
            rec(p + 1, r, subs, out, leaves);
        }
    }
    rec(0, vec![], &subs, &mut images, &mut leaves);
    println!("[A] {} combinations of local subspaces, {} distinct image spaces of dimension <= 6", leaves, images.len());

    // generating functions for the counts claimed by Dot
    let poly_pow = |base: &[u64], e: usize| -> Vec<u64> {
        let mut r = vec![1u64];
        for _ in 0..e {
            let mut nr = vec![0u64; r.len() + base.len() - 1];
            for (i, &x) in r.iter().enumerate() { for (j, &y) in base.iter().enumerate() { nr[i + j] += x * y; } }
            r = nr;
        }
        r
    };
    let gf_no = poly_pow(&[1, 6, 4], 7);
    let gf_w = poly_pow(&[1, 3, 1], 7);

    let image_rank = |basis: &[u32], ctx: &Ctx| -> usize {
        let j = basis.len();
        let mut piv = [0u32; 32];
        let mut rk = 0;
        for l in 0..7 {
            let nn = ctx.line_n[l];
            for eta in 1u32..(1 << j) {
                let mut q = 0u32; let mut row = 0u32;
                for nu in 0..j { if (eta >> nu) & 1 == 1 { q ^= basis[nu]; row |= nn << (3 * nu); } }
                let t = ctx.tab[q as usize * 8 + l];
                if t == 0xFF { continue; }
                let mut v = row | ((t as u32) << (3 * j));
                while v != 0 {
                    let b = 31 - v.leading_zeros() as usize;
                    if piv[b] != 0 { v ^= piv[b]; } else { piv[b] = v; rk += 1; break; }
                }
            }
        }
        rk
    };

    // table: (wall in image, j) -> (count, mixed3, histogram)
    let mut cnt = [[0u64; 7]; 2];
    let mut mix3 = [[0u64; 7]; 2];
    let mut hist = [[[0u64; 24]; 7]; 2];
    let mut img_rank: HashMap<Vec<u32>, u8> = HashMap::new();
    for (b, _) in images.iter() {
        let j = b.len();
        let has_wall = rref(&[b.clone(), vec![wall]].concat()).len() == j;
        let e = has_wall as usize;
        cnt[e][j] += 1;
        let mv: Vec<u32> = b.iter().map(|&q| ctx.mixed[q as usize]).collect();
        if rank_of(&mv) != 3 { continue; }
        mix3[e][j] += 1;
        let r = image_rank(b, &ctx);
        hist[e][j][r] += 1;
        img_rank.insert(b.clone(), r as u8);
        assert!(r < 3 * j + 3, "counterexample to image bound");
    }
    let mut total = 0; let mut total3 = 0;
    for e in 0..2 {
        for j in 0..7 {
            if cnt[e][j] == 0 { continue; }
            let expect = if e == 0 { gf_no[j] } else if j >= 1 { gf_w[j - 1] } else { 0 };
            let mx = (0..24).rev().find(|&r| hist[e][j][r] > 0);
            print!("[A] W0 in image: {} j={} spaces {} (generating function {}) mixed-rank-3 {} max {:?} bound 3j+3={} hist",
                   e, j, cnt[e][j], expect, mix3[e][j], mx, 3 * j + 3);
            for r in 0..24 { if hist[e][j][r] > 0 { print!(" {}:{}", r, hist[e][j][r]); } }
            println!();
            assert_eq!(cnt[e][j], expect);
            total += cnt[e][j]; total3 += mix3[e][j];
        }
    }
    println!("[A] total image spaces {} , with mixed rank 3: {}", total, total3);
    let mut max6 = 0;
    for e in 0..2 { for j in 3..7 { for r in 0..24 { if hist[e][j][r] > 0 { max6 = max6.max(r + 3 * (6 - j)); } } } }
    println!("[A] maximal six-coordinate rank via the image formula: {} (needed 21)", max6);

    if !do_full { return; }
    // ---------- Part B: full six-coordinate model, all multisets of six classes from U ----------
    let u = Arc::new(uni);
    let img_rank = Arc::new(img_rank);
    let next = Arc::new(AtomicUsize::new(0));
    let result = Arc::new(Mutex::new((0u64, 0u64, [0u64; 24], 0u64, [0u64; 24])));
    let mut hs = vec![];
    // N-expansion of an H-row eta on line l
    for _ in 0..nthreads {
        let (u, ctx, img_rank, next, result) = (u.clone(), ctx.clone(), img_rank.clone(), next.clone(), result.clone());
        hs.push(thread::spawn(move || {
            let m = u.len();
            let mut nrow = [[0u32; 64]; 7];
            for l in 0..7 { for eta in 0..64u32 { let mut r = 0; for nu in 0..6 { if (eta >> nu) & 1 == 1 { r |= ctx.line_n[l] << (3 * nu); } } nrow[l][eta as usize] = r; } }
            let (mut seen, mut passed, mut h, mut formula_ok, mut hn) = (0u64, 0u64, [0u64; 24], 0u64, [0u64; 24]);
            loop {
                let i0 = next.fetch_add(1, Ordering::SeqCst);
                if i0 >= m { break; }
                let mut idx = [i0, i0, i0, i0, i0, i0];
                loop {
                    seen += 1;
                    let qs: [u32; 6] = [u[idx[0]], u[idx[1]], u[idx[2]], u[idx[3]], u[idx[4]], u[idx[5]]];
                    let mv: Vec<u32> = qs.iter().map(|&q| ctx.mixed[q as usize]).collect();
                    let m3 = rank_of(&mv) == 3;
                    {
                        if m3 { passed += 1; }
                        let mut comb = [0u32; 64];
                        for eta in 1..64usize { let low = eta.trailing_zeros() as usize; comb[eta] = comb[eta & (eta - 1)] ^ qs[low]; }
                        let mut piv = [0u32; 32];
                        let mut rk = 0usize;
                        for l in 0..7 {
                            for eta in 1..64usize {
                                let t = ctx.tab[comb[eta] as usize * 8 + l];
                                if t == 0xFF { continue; }
                                let mut v = nrow[l][eta] | ((t as u32) << 18);
                                while v != 0 {
                                    let b = 31 - v.leading_zeros() as usize;
                                    if piv[b] != 0 { v ^= piv[b]; } else { piv[b] = v; rk += 1; break; }
                                }
                            }
                        }
                        if !m3 { hn[rk] += 1; assert!(rk < 21, "FULL RANK 21 FOUND WITHOUT FILTER"); }
                        if m3 {
                        h[rk] += 1;
                        let b = rref(&qs);
                        let j = b.len();
                        let ri = *img_rank.get(&b).expect("image space missing from part A") as usize;
                        assert_eq!(rk, ri + 3 * (6 - j), "image formula fails");
                        formula_ok += 1;
                        assert!(rk < 21, "FULL RANK 21 FOUND");
                        }
                    }
                    // next multiset with first index fixed to i0
                    let mut k = 5;
                    loop {
                        if k == 0 { break; }
                        if idx[k] + 1 < m { idx[k] += 1; for t in (k + 1)..6 { idx[t] = idx[k]; } break; }
                        k -= 1;
                    }
                    if k == 0 { break; }
                }
            }
            let mut g = result.lock().unwrap();
            g.0 += seen; g.1 += passed; g.3 += formula_ok;
            for r in 0..24 { g.2[r] += h[r]; g.4[r] += hn[r]; }
        }));
    }
    for h in hs { h.join().unwrap(); }
    let g = result.lock().unwrap();
    print!("[B] multisets of six classes from U: {} ; mixed rank 3: {} ; image formula confirmed in {} ; rank histogram",
           g.0, g.1, g.3);
    for r in 0..24 { if g.2[r] > 0 { print!(" {}:{}", r, g.2[r]); } }
    println!();
    let mx = (0..24).rev().find(|&r| g.2[r] > 0).unwrap();
    println!("[B] maximal augmented rank of the full six-coordinate model: {} (needed 21)", mx);
    assert!(mx <= 20);
    print!("[B] without the mixed-rank filter (mixed rank < 3): rank histogram");
    for r in 0..24 { if g.4[r] > 0 { print!(" {}:{}", r, g.4[r]); } }
    println!();
    println!("NO SIX-COORDINATE MODEL REACHES RANK 21");
}
