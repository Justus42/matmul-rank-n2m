Außerhalb der Stufen, ungeprüft, kein Status.

# Programme zu `erkundung/fable-grundfragen.md`

Zwei Programme, beide brauchen nur Python 3 und numpy (gelaufen mit Python 3.13.18, numpy 2.5.3). Alle Ränge sind Ränge modulo p = 2³¹ − 1 an einer zufälligen Stelle; jeder Lauf rechnet mit zwei Zufallsstartwerten und verlangt gleiche Ergebnisse. Das sind Rechnungen an Beispielen, keine Beweise.

## `kernel_ledger.py` – Kernbuchführung eines Verfahrens

Eingabe: Zerlegungen von ⟨n,2,m⟩ im JSON-Format von `verfahren/README.md` (Einträge dürfen Zeichenketten „a/b“ sein). Das Programm prüft zuerst alle Brent-Gleichungen modulo p, bildet dann die generische Scheibe aus `erkundung/n2n/chatgpt-n4-beweisfassung.md` §2.1 (z und die Basis x₀, …, x₍ₙ₋₁₎ zufällig) und gibt aus:

| Ausgabe | Bedeutung |
|---|---|
| `e` | r − (n+2)m |
| `rho`, `l`, `h`, `delta` | ρ, Rang von L, Rang von H, δ wie in der Beweisfassung §2 |
| `lam` | λ = m + e − l |
| `ups` | υ = (n−1)e − (h − l), der Schlupf in Yangs Gleichung (1) |
| `indep` | ob die r Bilinearformen α_t ⊗ β_t linear unabhängig sind |
| `s`, `p*` | dim D und dim U_* |
| `g` | Ränge der G_x für die Basisrichtungen |
| `chain` | dim D₁, dim D₂, … mit D₀ = D und D₍ⱼ₊₁₎ = {y ∈ Dⱼ : E_y(X) ⊆ Dⱼ} |
| `pair` | kleinster und größter Wert von dim(E_y(X) + E_y′(X)) über die getesteten Paare in D |
| `growth` | dim Σ_{y ∈ D′} E_y(X) für zufällige D′ ⊆ D der Dimension 1, 2, 3, … |

Bei n = 3 kommt σ = 5m − r dazu und die Kontrolle der Identität s = 3σ + λ + υ.

Aufruf (aus dem Wurzelverzeichnis des Repos), wie für den Bericht gelaufen:

```
P=erkundung/steigung-fuenf/pappus
python3 erkundung/grundfragen-programme/kernel_ledger.py \
  verfahren/3x2x5-r25-hk71.json verfahren/3x2x6-r30-hk71.json \
  verfahren/3x2x7-r35-hk71.json verfahren/3x2x8-r40-hk71.json \
  verfahren/4x2x4-r26-s001.json \
  $P/3x2x13-r64-q-from3.json $P/3x2x13-r64-q-from11.json $P/3x2x13-r64-q-from13.json \
  $P/3x2x14-r69-q-m7.json $P/3x2x15-r74-q.json $P/3x2x16-r79-q.json \
  $P/3x2x25-r123-q-f27.json $P/3x2x27-r133-q-g2.json $P/3x2x27-r133-q-23.json \
  $P/3x2x99-r486-q-f108.json
```

Laufzeit etwa 4 Sekunden, Exitcode 0. Erwartete Ausgabe (gekürzt auf drei Zeilen; die volle Tabelle steht im Bericht, §7):

```
3x2x5-r25-hk71.json: n=3 m=5 r=25 e=0 | rho=4 l=5 h=4 delta=0 lam=0 ups=1 indep=yes | s=1 p*=2 g=[1, 1] chain=[0] pair=None growth=[3] | sigma=0, s = 3 sigma + lam + ups: ok
4x2x4-r26-s001.json: n=4 m=4 r=26 e=2 | rho=4 l=6 h=11 delta=0 lam=0 ups=1 indep=yes | s=0 p*=0 g=[] chain=[] pair=None growth=[]
3x2x99-r486-q-f108.json: n=3 m=99 r=486 e=-9 | rho=72 l=90 h=72 delta=0 lam=0 ups=0 indep=yes | s=27 p*=54 g=[27, 27] chain=[0] pair=(6, 6) growth=[3, 6, 9, 12, 15, 18] | sigma=9, s = 3 sigma + lam + ups: ok
```

Der Exitcode ist 1, wenn eine Datei die Brent-Gleichungen nicht erfüllt, die beiden Startwerte verschiedene Zahlen liefern (`UNSTABLE between seeds`), λ oder υ negativ ist oder die Identität bei n = 3 verletzt ist (`FAIL`). Optionen: `--seeds 1,2`, `--growth 6`.

## `rm_model.py` – abgeschnittenes Polynommodell

Kein Verfahren, sondern ein Modell der Scheibe: a(X) sind die Polynome vom Grad ≤ 1 in n − 1 Variablen, b(Y) die vom Grad ≤ D, ausgewertet an zufälligen Punkten. Es gibt darin keine Ableitungsfamilien und keine Abbildung W. Das Programm rechnet dieselben Größen wie `kernel_ledger.py` (über dessen Funktion `slice_invariants`), vergleicht sie mit den geschlossenen Formeln aus dem Bericht (§3.6) und prüft (P_s), (HK), (Qshort) und, bei n = 4, (S_t). `e_min` ist das kleinste e, das Yangs Gleichung (1) und l ≤ m + e zulassen.

Aufruf, wie für den Bericht gelaufen:

```
python3 erkundung/grundfragen-programme/rm_model.py 4:1 4:2 4:3 4:4 4:5 4:6 3:2 3:3 3:5 3:8 5:2 5:3 6:2
```

Laufzeit unter 10 Sekunden, Exitcode 0. Erwartete Ausgabe (zwei von 13 Zeilen):

```
n=4 D=2: m=10 | rho=6 l=10 h=15 delta=0 t=3 | s=4 p*=6 g=[3, 3, 3] chain=[1, 0] pair=(7, 7) growth=[4, 7, 9, 10] | e_min=2 r_min=62 lam=2 | formulas: match | Ps:ok HK:ok Qshort:ok St:ok
n=4 D=5: m=56 | rho=21 l=28 h=48 delta=0 t=6 | s=35 p*=21 g=[15, 15, 15] chain=[20, 10, 4, 1, 0] pair=(7, 8) growth=[4, 8, 12, 16] | e_min=7 r_min=343 lam=35 | formulas: match | Ps:ok HK:ok Qshort:ok St:ok
```

Der Exitcode ist 1 bei `MISMATCH` (Formel und Rechnung weichen ab), `FAIL` (eine der Bedingungen verletzt) oder `UNSTABLE between seeds`.
