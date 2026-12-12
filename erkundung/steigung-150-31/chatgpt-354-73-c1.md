Außerhalb der Stufen, ungeprüft, kein Status.

# C1 – Exakte Prüfung der Untergrenze 1722/355

**Ergebnis:** Identität, Schlussfolgerung, LP-Optimum und die Anwendung in Charakteristik ≠ 2: jeweils **Ja**. Zusatzprüfung §2: Fables Randstrecke ist korrekt unter ν=0; aus den vier Gleichungen und 14 Zeilen allein folgt ν=0 nicht.

## Lesestand und Umfang

- `main`: `830f50ec7385b5ab4f6f7ff5ab95ed317d157a86`, [Zertifikat](https://github.com/Justus42/matmul-rank-n2m/blob/830f50ec7385b5ab4f6f7ff5ab95ed317d157a86/erkundung/steigung-150-31/lean/paket-354-73/zertifikat_354_73.py) und [Bericht](https://github.com/Justus42/matmul-rank-n2m/blob/830f50ec7385b5ab4f6f7ff5ab95ed317d157a86/erkundung/steigung-150-31/lean/paket-354-73/bericht-354-73.md), insbesondere Punkt 7.
- Fables Notiz war auf `main` noch nicht vorhanden; gelesen aus [PR #998](https://github.com/Justus42/matmul-rank-n2m/pull/998), Head `4d732929309dea0b42344cd699f2757e897685a3`, `erkundung/steigung-150-31/claude/fable-354-73-hebel.md`, §§4, 6 und ergänzend §§2–3 für den Zusatztest.
- Nur Rechnung, keine Repo-Änderung, kein Lean-Bau, keine zusätzlichen strukturellen Hypothesen im LP. SymPy mit exakter rationaler Arithmetik; kein Gleitkomma-Löser.

## 1. Identität und Untergrenze

Mit E_j = rhs − lhs der vier Gleichungen und t_i = rhs − lhs der 14 Ungleichungen in Originalreihenfolge ergibt die Rechnung mit Gewichten

- Gleichungen: (−23, −6, 20, 15),
- Ungleichungen: (12, 19, 19, 49, 30, 4, 0, 4, 4, 4, 0, 5, 19, 11)

exakt

    sum_j w_j E_j + sum_i k_i t_i
    = 71x − 18m + 4δ − 23v − 15ν − 136e − 53h − 10A.

A = aS, δ = dT, T = EE. Die Differenz zum Ziel ist als Polynom identisch null. Auch das ursprüngliche 354/73-Zertifikat wurde exakt reproduziert. Alle k_i sind nichtnegativ; k_11 = 0 (RET-v). Bei δ = 0 liefert die Nichtnegativität von v, ν, e, h, A und t_i die Schranke 71x ≥ 18m. Mit x = 5r − 24m folgt exakt 355r ≥ 1722m.

## 2. Exaktes LP-Optimum

Normierung m = 1 (m > 0), δ = 0, RET-v entfernt, alle Dimensionsvariablen nichtnegativ. Minimiert wird r = (x+24)/5. Die Identität liefert die duale untere Schranke. Ein vollständig zulässiger Punkt in Einheiten m/355 ist:

| Variable | Wert in m/355 |
|---|---:|
| m | 355 |
| x | 90 |
| g | 24 |
| d | 33 |
| n, s, L | 216 |
| B | 180 |
| N = n−B | 36 |
| ε, σ, uS | 90 |
| u | 114 |
| q | 57 |
| DS | 204 |
| v, ν, e, h, A, R, EE, δ, ℓ, qY | 0 |

Alle vier Gleichungen sind erfüllt, alle 13 verbleibenden Ungleichungen sind mit Gleichheit erfüllt. Die entfernte RET-v-Zeile hätte sogar Rest 36m/355 ≥ 0. Der Punkt wurde durch exaktes Lösen der Gleichungen der komplementären Schlupfbedingungen gewonnen. Der zulässige Punkt und das duale Zertifikat ergeben zusammen das globale Optimum 1722/355. Kein Anspruch auf Realisierbarkeit dieses LP-Punkts als Matrixmultiplikationsverfahren. Die kontinuierliche LP-Relaxation ist gemeint, nicht ein ganzzahliges Optimierungsproblem.

## 3. Charakteristik ≠ 2

Bericht Punkt 7 sagt ausdrücklich, dass bei 2 ≠ 0 im existierenden Beweis δ = 0 gewählt wird und LPQ durch `quadratic_dimension_budget` geliefert wird. Die ursprüngliche Zeile ist 6(n−B) ≤ L + qY + 3EE + δ; bei δ = 0 ist dies exakt Fables Form. RET-v wird im bisherigen Beweis aus B ≤ n, v ≥ 0 und EE ≤ 2R gefolgert; im neuen Zertifikat ist diese Zeile gar nicht nötig. δ=0 ist hier die Wahl des Hilfsparameters im Zertifikat, keine Behauptung über das Verschwinden eines charakteristik-2-spezifischen Raums. Nach dem Bericht tragen die übrigen Zeilen in diesem Zweig. Damit ergibt sich die neue Untergrenze mathematisch aus den übernommenen Zeilen. Keine neue Lean-Formalisation oder unabhängige Gegenlese der mathematischen Beweise dieser Zeilen vorgenommen.

## 4. Zusatzprüfung des Randes aus §2 (C1)

Mit S=73r−354m=0 sind im alten Zertifikat alle 14 Schlupfe sowie e,h,A null. Das exakte Gleichungssystem besitzt aber zwei freie Parameter v,ν. Insbesondere qY=ℓ=ν. Erst mit der Zusatzbedingung ν=0 (etwa aus Fables übernommener Zeile G+2ν≤S mit G≥0) reduziert es sich auf seine angegebene Strecke. Die Werte der Strecke und das Intervall 0≤v≤8m/73 werden exakt bestätigt. Ein rationaler Gegenpunkt für die Behauptung, ν=0 folge schon aus den vier Gleichungen und 14 Zeilen, ist m=1,v=0,ν=1/73; sämtliche 18 Residuen sind null und alle Variablen nichtnegativ (siehe Rohausgabe). Dies beeinträchtigt weder (★) noch das neue LP-Optimum.

## 5. Ja/Nein

| Teilaussage | Ergebnis |
|---|---|
| (★) exakt | Ja |
| Alle Ungleichungsgewichte nichtnegativ | Ja |
| RET-v entbehrlich | Ja |
| 355r ≥ 1722m bei δ=0 | Ja |
| LP-Optimum 1722/355 | Ja |
| Fables Optimalpunkt zulässig | Ja |
| δ=0 in Charakteristik ≠2 laut Bericht Punkt 7 | Ja (Wahl des Hilfsparameters) |
| LPQ in angenommener Form | Ja |
| §2 Randstrecke bei ν=0 | Ja |
| ν=0 aus den 14 Zeilen allein | Nein |

Abbruchregel eingehalten; Rechnung abgeschlossen. Kein Eingriff ins Repo.

## Anhang A – Vollständiger ausgeführter Code

```python
#!/usr/bin/env python3
# Exact rational verification. Requires SymPy; no floating-point LP solver.
import sympy as S

names = 'x m v g d e h n s B R EE eps sig nu dT u q us ell DS aS qY L'.split()
x,m,v,g,d,e,h,n,s,B,R,EE,eps,sig,nu,dT,u,q,us,ell,DS,aS,qY,L = z = S.symbols(' '.join(names))
# rhs - lhs, in the order of zertifikat_354_73.py
E = [v+g+2*d+2*e+h-x,
     3*m-8*x+10*g+15*d+15*e+5*h-5*s,
     n-s-v, g+d+q-u-ell]
T = [2*R-EE, eps+sig-B-R, g+2*d-nu-sig,
     g+d-q, d+q-us-nu, u+d+q-DS, aS-R, ell-qY,
     n+5*v-L, L+qY+3*EE+dT-6*n+6*B,
     n-B+4*v+qY+4*R-2*EE+2*nu-dT,
     3*DS+3*nu-2*s-B-R-2*aS, nu+us-eps,
     u+us+ell-DS]
old = [-25,-6,20,15], [5,20,20,50,25,10,5,10,5,5,5,5,20,5]
new = [-23,-6,20,15], [12,19,19,49,30,4,0,4,4,4,0,5,19,11]
def comb(weights):
    a,b=weights
    assert all(i>=0 for i in b)
    return S.expand(sum(i*j for i,j in zip(a,E))+sum(i*j for i,j in zip(b,T)))
def check(label, actual, expected):
    diff=S.expand(actual-expected)
    print(label, 'OK' if diff==0 else 'FAIL', 'difference =',diff)
    assert diff==0
check('354/73 certificate',comb(old),73*x-18*m-140*e-55*h-5*aS)
print('sum k_i t_i =',S.expand(sum(i*j for i,j in zip(new[1],T))))
print('new combination =',comb(new))
check('star',comb(new),71*x-18*m+4*dT-23*v-15*nu-136*e-53*h-10*aS)
r=S.Symbol('r')
check('rank substitution',(71*x-18*m).subs(x,5*r-24*m),355*r-1722*m)
assert new[1][10]==0
print('RET-v weight =',new[1][10])
# Exact primal/dual LP: normalize m=1, fix dT=0. Solve the
# complementary-slackness equations of the already verified dual bound.
active=[t for k,t in zip(new[1],T) if k>0]
sol=S.linsolve(E+active+[m-1,dT,v,nu,e,h,aS],z)
print('optimal face from complementary slackness equations =',sol)
# The remaining zero-weight inequality t7=aS-R>=0, together with
# R>=0 and aS=0, forces R=0 and hence EE=0.
p=dict(zip(z,next(iter(sol))))
# If free parameters remain, take the indicated Fable values and zero others.
free=set().union(*(a.free_symbols for a in p.values()))
fix={a:S.Integer(0) for a in free}
p={a:S.expand(b.subs(fix)) for a,b in p.items()}
print('primal point =', {str(a):p[a] for a in z})
print('equation residuals =',[a.subs(p) for a in E])
print('all 14 slacks (RET-v not required) =',[a.subs(p) for a in T])
assert all(a.subs(p)==0 for a in E)
assert all(a.subs(p)>=0 for i,a in enumerate(T) if i!=10)
assert all(a>=0 for a in p.values())
check('Fable x',p[x],S.Rational(18,71))
check('Fable g',p[g],S.Rational(24,355))
check('Fable d',p[d],S.Rational(33,355))
check('Fable N=n-B',p[n]-p[B],S.Rational(36,355))
opt=(p[x]+24)/5
check('LP optimum',opt,S.Rational(1722,355))
print('exact LP optimum =',opt)
# Extra C1 check: entire 354/73 zero-slack face, normalized m=1.
# Retain v and nu as parameters, rather than silently setting nu=0.
zz=[a for a in z if a not in (v,nu)]
face=S.linsolve(E+T+[m-1,x-S.Rational(18,73),e,h,aS],zz)
f=dict(zip(zz,next(iter(face))))
f.update({v:v,nu:nu})
print('old face parametrized by v,nu =', {str(a):f[a] for a in z})
# Fable's segment uses the extra condition nu=0.
f0={a:b.subs(nu,0) for a,b in f.items()}
print('old face with nu=0 =', {str(a):f0[a] for a in z})
print('old face with nu=0, nonnegative interval =',S.reduce_inequalities([b>=0 for b in f0.values()],v))
for a,b in [(g,6*m/73+v/2),(d,6*m/73-3*v/4),(B,36*m/73-2*v),(n,45*m/73-v/4),(dT,9*m/73+23*v/4)]:
    check('old segment '+str(a),f0[a],b.subs(m,1))
check('old segment N',f0[n]-f0[B],S.Rational(9,73)+7*v/4)
# Test whether nu=0 already follows from the 14 rows alone.
example={a:b.subs({v:0,nu:S.Rational(1,73)}) for a,b in f.items()}
assert all(a>=0 for a in example.values())
assert all(a.subs(example)==0 for a in E+T)
print('14-row old face counterexample to nu=0 =', {str(a):example[a] for a in z})
print('counterexample: all equation residuals and slacks =',[a.subs(example) for a in E+T])
```

## Anhang B – Unveränderte Rohausgabe

```text
354/73 certificate OK difference = 0
sum k_i t_i = -10*aS + 121*d + 4*dT + 15*ell + 68*g - 20*n - 15*nu - 15*q - 10*s + 15*u + 20*v
new combination = -10*aS + 4*dT - 136*e - 53*h - 18*m - 15*nu - 23*v + 71*x
star OK difference = 0
rank substitution OK difference = 0
RET-v weight = 0
optimal face from complementary slackness equations = {(18/71, 1, 0, 24/355, 33/355, 0, 0, 216/355, 216/355, 36/71 - EE/2, EE/2, EE, 18/71, 18/71, 0, 0, 114/355, 57/355, 18/71, 0, 204/355, 0, 0, 216/355)}
primal point = {'x': 18/71, 'm': 1, 'v': 0, 'g': 24/355, 'd': 33/355, 'e': 0, 'h': 0, 'n': 216/355, 's': 216/355, 'B': 36/71, 'R': 0, 'EE': 0, 'eps': 18/71, 'sig': 18/71, 'nu': 0, 'dT': 0, 'u': 114/355, 'q': 57/355, 'us': 18/71, 'ell': 0, 'DS': 204/355, 'aS': 0, 'qY': 0, 'L': 216/355}
equation residuals = [0, 0, 0, 0]
all 14 slacks (RET-v not required) = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 36/355, 0, 0, 0]
Fable x OK difference = 0
Fable g OK difference = 0
Fable d OK difference = 0
Fable N=n-B OK difference = 0
LP optimum OK difference = 0
exact LP optimum = 1722/355
old face parametrized by v,nu = {'x': 18/73, 'm': 1, 'v': v, 'g': -nu/2 + v/2 + 6/73, 'd': nu/4 - 3*v/4 + 6/73, 'e': 0, 'h': 0, 'n': -nu/4 - v/4 + 45/73, 's': -nu/4 - 5*v/4 + 45/73, 'B': -nu - 2*v + 36/73, 'R': 0, 'EE': 0, 'eps': 18/73 - v, 'sig': -nu - v + 18/73, 'nu': nu, 'dT': 15*nu/4 + 23*v/4 + 9/73, 'u': -3*nu/2 - v/2 + 24/73, 'q': -nu/4 - v/4 + 12/73, 'us': -nu - v + 18/73, 'ell': nu, 'DS': -3*nu/2 - 3*v/2 + 42/73, 'aS': 0, 'qY': nu, 'L': -nu/4 + 19*v/4 + 45/73}
old face with nu=0 = {'x': 18/73, 'm': 1, 'v': v, 'g': v/2 + 6/73, 'd': 6/73 - 3*v/4, 'e': 0, 'h': 0, 'n': 45/73 - v/4, 's': 45/73 - 5*v/4, 'B': 36/73 - 2*v, 'R': 0, 'EE': 0, 'eps': 18/73 - v, 'sig': 18/73 - v, 'nu': 0, 'dT': 23*v/4 + 9/73, 'u': 24/73 - v/2, 'q': 12/73 - v/4, 'us': 18/73 - v, 'ell': 0, 'DS': 42/73 - 3*v/2, 'aS': 0, 'qY': 0, 'L': 19*v/4 + 45/73}
old face with nu=0, nonnegative interval = (0 <= v) & (v <= 8/73)
old segment g OK difference = 0
old segment d OK difference = 0
old segment B OK difference = 0
old segment n OK difference = 0
old segment dT OK difference = 0
old segment N OK difference = 0
14-row old face counterexample to nu=0 = {'x': 18/73, 'm': 1, 'v': 0, 'g': 11/146, 'd': 25/292, 'e': 0, 'h': 0, 'n': 179/292, 's': 179/292, 'B': 35/73, 'R': 0, 'EE': 0, 'eps': 18/73, 'sig': 17/73, 'nu': 1/73, 'dT': 51/292, 'u': 45/146, 'q': 47/292, 'us': 17/73, 'ell': 1/73, 'DS': 81/146, 'aS': 0, 'qY': 1/73, 'L': 179/292}
counterexample: all equation residuals and slacks = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
```
