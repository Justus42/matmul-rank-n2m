import Check
namespace H6Scalar
def validShape (c : Card) : Bool :=
  c.eta > 0 && c.eta < 32 &&
  c.rows.all (fun r => r.length == 5) &&
  c.pts.length == 3 && c.pts.all (fun p => 0 < p && p < 8) &&
  c.pts[0]! != c.pts[1]! && c.pts[0]! ^^^ c.pts[1]! == c.pts[2]! &&
  c.f.length == 3 && c.f.all (fun l => l.length == 3) &&
  c.mu.length == 3 && c.mu.all (fun l => l.length == 3) &&
  c.bs.length == 3 && c.bs.all (fun x => x.length == c.ec.length &&
    x.all (fun y => y.length == 3 && y.all (fun z => z.length == 3))) &&
  c.ec.all (fun l => l.length == 9) &&
  c.extra.length == c.ec.length && c.extra.all (fun x => x < 2) &&
  c.js.length == 3 && c.js.all (fun x => x ≤ 1) && c.sig.length == 3 &&
  (c.f.flatten.flatten ++ c.mu.flatten ++ c.bs.flatten.flatten.flatten ++ c.ec.flatten).all
    (fun x => x < c.rows.length)
end H6Scalar
