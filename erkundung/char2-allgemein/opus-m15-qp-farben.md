Außerhalb der Stufen, ungeprüft, kein Status.

# m=15, u=2, B*=28: Farbstruktur der Y-Stellen und die 30 Modelle

Auftrag: `erkundung/char2-allgemein/auftrag-opus-m15-qp-farben.md`. Grundlage ist `fable-m15-q-merkmal.md` (Fable, nicht gegengelesen). Programm und Gegenproben liegen in `opus-m15-qp-farben/`, Aufruf `sh run.sh`.

Belegarten wie in den Vorberichten: **hergeleitet** (Argument hier ausgeschrieben), **nachgerechnet** (Programm im Ordner, mit Gegenprobe), **übernommen** (aus einem genannten Bericht, hier nicht nachgeprüft), **vermutet** (skizziert oder nur heuristisch gesucht).

## Kurzfassung

| Aussage | Beleg | Geltung |
|---|---|---|
| Bei ε=0 besteht Y aus 27 Graphpaaren. Jedes Paar hat einen Punkt p, ein Label ξ und eine binäre Farbe v, und seine beiden Produkte haben dasselbe ε-Bild π_v(p²⊗ξ) | Paarzerlegung übernommen (GP §4, D₄), Rest hergeleitet, §1.2 | 15.9 (2,1,1), 15.10 (2,2,0) |
| P=⊕_v P^{(v)}, P^{(v)}=⊕_p p²⊗N_p^{(v)}, N_p=⊕_v N_p^{(v)}, ∩_p N_p=0, Σ_p dim N_p=27; der Y-Anteil von 𝓡/Ziel ist E_Y=⊕_v π_v P^{(v)} | hergeleitet, §1.2 (Fables Vermutung aus §4 H1′) | ebenso |
| Ω-Stellen: e_t ≡ Γ(χ_tN_t) modulo E_Y mit injektivem Γ. Eine χ=0-Stelle hat e_t∈E_Y einzeln, der Ω-Anteil jedes Zielelements erfüllt Σc_tχ_tN_t=0 | hergeleitet, §1.3 | u=2, dim K₀=1 |
| Rangschranke: Für jede Formklasse θ und jedes n muss S(θ,n) ≥ 45 − dim(Y₀+W₀) gelten (Satz R) | hergeleitet, §2 | ε=0 |
| Je c=4-Modell: von 227 bestehenden Klassen (2379 Paare (θ,n)) schließt die Schranke 124 Klassen ganz aus und 2130 Paare. Es bleiben 249 Paare in 103 Klassen | nachgerechnet, §3 | 6 Modelle |
| Je c=3-Modell: von 3045 Klassen (32 733 Paare) fallen 2396 Klassen ganz und 31 110 Paare. Es bleiben 1623 Paare in 649 Klassen | nachgerechnet, §3 | 24 Modelle |
| **Kein Modell ist ausgeschlossen.** Alle 30 sind offen, mit genau benannter Restliste | §3, §4 | |
| Eine Regenbogenbedingung für χ=0-Stellen mit N_j=1 (Bedingung (b)) schneidet allein nichts weg. Zusammen mit (a) fand eine lokale Suche keine Färbung, die mehr als 39 Zielrichtungen erreicht | Bedingung hergeleitet, Suche **vermutet** (heuristisch), §4 | |
| Bei ε>0 fehlt die Farbstruktur der Dreier- und Einzelblöcke | §5 | 15.10 (2,0,2), (2,1,1) |

Hängestelle (Abbruchregel, drei Ansätze ohne Entscheidung): Für die Restpaare gibt die Rangschranke den Rest 0 (c=4) bzw. 1 (c=3), und die Regenbogenbedingung ist farbfrei erfüllbar. Entschieden wäre der Rest nur mit einer vollständigen Suche über die Färbungen (N_p^{(v)}) unter (a) und (b) zugleich. Diese Suche habe ich nicht in 30 Minuten zum Abschluss gebracht (§4, `versuche/V-QPF-qp-farben-m15.md`).

## 0. Eingänge

Gelesen (Stand `a06513349458ab0ea79366b041c4fc4564a84db2`):

- `CLAUDE.md`, der Auftrag, `versuche/README.md`, `versuche/V-QM-q-merkmal-m15.md`.
- `erkundung/char2-allgemein/fable-m15-q-merkmal.md` und der Ordner `fable-m15-q-merkmal/` (`src/qmerk.cpp`, `run.sh`, `ref/`).
- `erkundung/char2-allgemein/chatgpt-m15-theta.md` §5.1 (Y-Zählung), `chatgpt-m15-theta-vier.md` §1 (Rahmen, Kodierung), die Zeilentafel in `chatgpt-m15-theta-zwei.md`.
- `erkundung/moonshots/3213-fanokern/gegenlesung-paarzahl.md` §4 (Blockzerlegung als Darstellungen des Köchers D₄; „Graphpaar ⇒ gleiche Pfade“).

Übernommen und hier nicht nachgeprüft: (IH_15), Lemma B, Lemma P, Folgerung P1 und P2, Satz Z, die Typgestalt aus §1.5 und die Tests aus §2.1–2.2 von Fable; die Y-Zählung P_b+T_b=B, T_b+S_b=ε aus `chatgpt-m15-theta.md` §5.1; die D₄-Klassifikation aus GP §4. R₂(15) wird nicht benutzt. `PROTOKOLL.md`, `STATUS.md` und `LOG.md` habe ich nicht gelesen, weil der Auftrag außerhalb der Stufen liegt.

Schreibweise wie bei Fable. Zusätzlich:

- Die drei binären Farben sind v∈{(1,0),(0,1),(1,1)}. κ_c bezeichnet die binäre Linearform, die an der Farbe c verschwindet.
- ε: 𝓡→(A⊗X)³, Produkt ↦ (ℓ(v)⊗ρ(v))_v. π_v ist die Einbettung in die Komponente v, Σ die Summe der drei Komponenten.
- e_t=ε(A_t⊗B_t). E=ε(𝓡), E_Y=span{e_t : t∈Y}.
- Für eine Formklasse θ (Funktional auf dem reinen Potentialraum mit Kern P) ist Np(θ)_p=L_p∩ker θ_p. Der Schlupf ist Σ_p dim Np(θ)_p − 27.

## 1. Die Zerlegung bei ε=0

### 1.1 ε und Ziel (hergeleitet aus Lemma B)

Die Auswertung an den drei binären Farben ist ein Isomorphismus P₂(z)→F₂³. Also sind die Komponenten von ε genau die Funktionale Φ(ℓ(z),ρ(z)) aus Lemma B, nur anders koordiniert. Nach Lemma B ist daher ker ε = Ziel und E ≅ 𝓡/Ziel ≅ K*. Dabei ist e_t die Auswertung k↦k_t auf K.

### 1.2 Graphpaare und P=⊕P^{(v)}

**Übernommen.** Nach `chatgpt-m15-theta.md` §5.1 und GP §4 zerfällt Y nach einem binären Basiswechsel innerhalb jeder Klasse gleicher linker Faktoren κ·p in P_b Graphpaare, T_b Dreier und S_b Einzelblöcke, mit P_b+T_b=B und T_b+S_b=ε. Ein Graphpaar ist der Baustein (1;1,1): zwei Stellen t, t′ am selben Punkt p mit verschiedenen Formen κ_t≠κ_t′, auf denen alle Elemente von K denselben Wert haben („gleiche Pfade“). Der Basiswechsel ändert die Zahl der Produkte nicht.

Bei ε=0 ist T_b=S_b=0 und P_b=B=27. Y besteht also aus 27 Graphpaaren, y=54.

**Hergeleitet.** Sei {t,t′} ein Graphpaar am Punkt p. κ_t verschwinde an der Farbe c, κ_t′ an c′≠c, und v sei die dritte Farbe.

1. Gleiche Werte aller k∈K auf t und t′ heißt e_t=e_t′ in K*≅E (§1.1).
2. Im Sechserraummodell ist ρ_t(z)=p⊗η_t(z) mit η_t∈L_p⊗P₁(z) (Folgerung P1). Also ist e_t=Σ_{w≠c} π_w(p²⊗η_t(w)). Es lebt auf den beiden Farben außer c, e_t′ auf den beiden außer c′.
3. Aus 1 und 2 folgt e_t=e_t′=π_v(p²⊗ξ) mit ξ=η_t(v)=η_t′(v)≠0. Außerdem ist η_t(c′)=0, also η_t=κ_{c′}·ξ, und ebenso η_t′=κ_c·ξ.

Das Paar besteht also aus den Produkten κ_c p⊗κ_{c′}(p⊗ξ) und κ_{c′}p⊗κ_c(p⊗ξ). Seine Summe ist τ(p²⊗ξ), denn κ_c⊗κ_{c′}+κ_{c′}⊗κ_c ist für verschiedene binäre Formen stets z₀⊗z₁+z₁⊗z₀. Das ist die Gestalt, die das Programm als Graphpaar der Farbe v benutzt (`pairProducts`).

Sei N_p^{(v)} der Spann der Labels ξ der Paare der Farbe v am Punkt p und P^{(v)}=Σ_p p²⊗N_p^{(v)}. Dann gilt:

- E_Y ist der Spann der 27 Vektoren π_v(p²⊗ξ_k). Es ist dim E_Y=54−dim(Ziel∩Y-Spann)=54−27=27 (Folgerung P2 mit D=u=2). Also sind diese 27 Vektoren unabhängig, und E_Y=⊕_v π_v P^{(v)} mit dim P^{(v)} = Zahl der Paare der Farbe v.
- Alle Labels der Y-Stellen liegen in den Spannen der ξ_k. Also ist P=Σ_v P^{(v)}. Wegen dim P=27=Σ_v dim P^{(v)} (Lemma P) ist die Summe direkt: **P=⊕_v P^{(v)}**.
- Die einzige Relation der sieben p⊗p ist ihre Summe. Daraus folgt dim Σ_p p²⊗M_p = Σ_p dim M_p − dim ∩_p M_p. Zusammen mit 27 = Σ_v dim P^{(v)} ≤ Σ_{v,p} dim N_p^{(v)} ≤ 27 folgt:
  - die ξ_k sind in jedem N_p^{(v)} unabhängig;
  - P^{(v)}=⊕_p p²⊗N_p^{(v)} und ∩_p N_p^{(v)}=0;
  - mit N_p=Σ_v N_p^{(v)} gilt 27=dim P=Σ_p dim N_p − dim ∩_p N_p ≤ 27 − dim ∩_p N_p. Also ist N_p=⊕_v N_p^{(v)}, ∩_p N_p=0 und Σ_p dim N_p=27.
- Σ ist auf E_Y injektiv, denn Σ(Σ_v π_v x_v)=Σ_v x_v mit x_v∈P^{(v)}, und P=⊕P^{(v)}.
- P ist der Kern von θ, also P=Σ_p p²⊗Np(θ)_p, und N_p⊂Np(θ)_p. Der Schlupf ist dim ∩_p Np(θ)_p.

Eine Färbung ist damit eine Wahl von Teilräumen N_p^{(v)}⊂Np(θ)_p mit diesen Eigenschaften. Sie legt den Y-Spann 𝒴 fest: zwei Produkte je Basisvektor von N_p^{(v)}.

### 1.3 Die Ω-Stellen (hergeleitet)

E/E_Y ist dual zum Teil von K, der auf Y verschwindet, also zu U_r. Bei u=2 ist U_r der Spann der K₀-Zeilen t↦χ_t(s·N_t) (Fable §2.1, übernommen), und alle χ_tN_t liegen in der Ebene N_j=0. Das Bild von e_t in U_r* ist s↦χ_t(s·N_t), also Γ(χ_tN_t) mit Γ(N)=(s↦s·N). Γ ist auf der Ebene injektiv. Daraus folgt:

- An einer χ=0-Stelle liegt e_t einzeln in E_Y.
- Ist x=y+Σ_{t∈Ω}c_t A_t⊗B_t ein Zielelement mit y∈𝒴, so ist Σ_t c_tχ_tN_t=0 (**Γ-Bedingung**).

Die Formbedingung von Fable legt die Ω-Produkte fest. Je Typ (a₀,a₁) gibt es den Raum s0 der χ=0-Lösungen mit Formwert 0 und, falls vorhanden, eine χ=1-Lösung rep mit Formwert n(z)·N. Also liegt der Ω-Anteil jedes Zielelements in

    P0(θ,n) = Σ_Typen s0 + {Σ c_τ rep_τ : Σ c_τ N_τ = 0}.

Die Gestalt der χ=0-Lösungen (Fable §1.5) ist Q_τ(η)=(a₀,a₁; a₁⊗η, a₀⊗η). Ihr ε-Bild ist Σ_v π_v(ℓ(v)²⊗η). Das Programm prüft an jeder Formklasse, dass s0 von den Q_τ(η) aufgespannt wird (Probe Z), und dass der Zielanteil von Q_τ(η) minus der drei Paarprodukte modulo P nur von der Geraden ⟨a₀,a₁⟩ und η abhängt (Probe PSI). Beide Proben sind bei allen 30 Modellen ohne Ausnahme (nachgerechnet).

## 2. Der Test (hergeleitet)

Fest seien θ und n. Sei 𝔈=ε(P0), W₀=τ⁻¹(Ziel∩P0), Y_max der Spann aller Paarprodukte zu allen Labels von Np(θ) in allen Farben und Y₀=τ⁻¹(Ziel∩Y_max)⊇P. Sei P³⊂(A⊗X)³ der Spann der Slots π_v(p²⊗η), η∈Np(θ)_p, und S(θ,n)=dim Σ(𝔈∩P³).

**Satz R.** Gibt es zu θ und n eine Zerlegung mit ε=0, so ist S(θ,n) ≥ 45 − dim(Y₀+W₀).

Herleitung. Sei 𝒴 der Y-Spann der Zerlegung. Nach §1.3 ist Ziel ⊂ 𝒴+P0, also Ziel = ker ε auf 𝒴+P0. Es ist dim 𝒴=54, dim ε(𝒴)=27 und Ziel∩𝒴=τ(P) (§1.2). Ausgezählt:

    45 = dim(𝒴+P0) − dim ε(𝒴+P0)
       = 27 + dim W₀ − dim(𝒴∩P0) + dim(E_Y∩𝔈).

- Es ist dim(𝒴∩P0) ≥ dim(Ziel∩𝒴∩P0). Also sind die ersten drei Summanden höchstens dim(Ziel∩𝒴 + Ziel∩P0) ≤ dim(Y₀+W₀).
- E_Y liegt in P³, und Σ ist auf E_Y injektiv. Also ist dim(E_Y∩𝔈) = dim Σ(E_Y∩𝔈) ≤ S.

Zusammen ist 45 ≤ dim(Y₀+W₀)+S. ∎

Im Programm heißt 27−S die Untergrenze base für den Rang von E_Y in Ω′=P³/(𝔈∩P³), und dim(Y₀+W₀)−18 heißt rmax. Satz R sagt base ≤ rmax. Der Rest rem=rmax−base ist der Spielraum, den eine Färbung noch hat. Bei rem=0 muss E_Y∩𝔈 die volle Dimension S haben, und 𝒴∩P0 muss ganz im Ziel liegen.

Der Test braucht keine Färbung. Er ist eine Bedingung an das Paar (θ,n) und wird für jede Formklasse des Registers und jedes der 64 n gerechnet.

## 3. Ergebnis (nachgerechnet, `qpf rank`)

Gerechnet für alle 30 Modelle und je Modell alle Klassen von Fables Register (Vertreter modulo Symmetrie wie in `qmerk.cpp`), jeweils für alle 64 n. Das Register und die Zahl der bestehenden Klassen stimmen mit `fable-m15-q-merkmal/ref/u2.sum` überein. Die Γ-Bedingung allein schließt kein Paar aus.

| Tafel | c | Modelle | Klassen | bestehen Fables Test (Klassen / Paare) | Rangschranke schließt aus (Paare) | Klassen ganz ausgeschlossen | Rest (Paare / Klassen) |
|---|---:|---:|---:|---|---:|---:|---|
| {32,1024,65536} | 4 | 6 | 544 | 227 / 2379 | 2130 | 124 | **249 / 103** |
| {16,512,32768} | 3 | 24 | 4678 | 3045 / 32 733 | 31 110 | 2396 | **1623 / 649** |

Alle Modelle einer Tafel haben genau dieselben Zahlen, auch dieselbe Verteilung des Rests.

Verteilung der Restpaare je Modell (rem, Schlupf, chi1; chi1 ist die Zahl der χ=1-Vertreter, die über ihre Normalen hinausgehen):

| Tafel | rem | Schlupf 0 | Schlupf 1 | Schlupf 2 |
|---|---:|---|---|---|
| c=4 | 0 | chi1=6: 66, chi1=7: 72 | chi1=6: 66, chi1=7: 42 | chi1=6: 3 |
| c=3 | 1 | chi1=6: 438, chi1=7: 720 | chi1=6: 240, chi1=7: 216 | chi1=6: 9 |

Die Restpaare stehen als Zeilen `R` in der Ausgabe von `qpf rank`. Im Ordner liegt ihre Prüfsumme (`ref/rest.cksum`).

### Tafel der 30 Modelle

Familienindex und p-Vektor wie in `ref/models.txt`. Jedes Modell ist **offen**. Genaue Stelle: die Restpaare der Zeile, in der Suche über die Färbungen unter (a) und (b) (§4).

| Tafel | Modelle (Familie p…) | Ergebnis | Rest je Modell |
|---|---|---|---|
| {32,1024,65536} | 10 2 6; 13 3 2; 16 3 6; 31 6 2; 32 6 3; 7 2 3 | offen | 249 Paare (θ,n) in 103 Klassen, rem=0 |
| {16,512,32768} | 124 6 2 1; 125 6 2 3; 126 6 2 5; 127 6 2 7; 128 6 3 1; 129 6 3 2; 130 6 3 4; 131 6 3 7; 28 2 3 4; 29 2 3 5; 30 2 3 6; 31 2 3 7; 40 2 6 1; 41 2 6 3; 42 2 6 5; 43 2 6 7; 52 3 2 4; 53 3 2 5; 54 3 2 6; 55 3 2 7; 64 3 6 1; 65 3 6 2; 66 3 6 4; 67 3 6 7 | offen | 1623 Paare in 649 Klassen, rem=1 |

## 4. Was offen bleibt: der Rest

Für die Restpaare habe ich drei Wege versucht. Keiner hat entschieden (Einzelheiten in `versuche/V-QPF-qp-farben-m15.md`).

1. **Vollständige Suche über die Färbungen.** Je Punkt gibt es 116 bis 207 175 zulässige Wahlen (N_p^{(v)})_v. Die Tiefensuche über sieben Punkte mit Defizitschranke war nicht in 30 Minuten fertig. Die Rangschranke greift erst, wenn alle Punkte festgelegt sind.
2. **Bedingung (b), Regenbogen (hergeleitet).** Eine Ω-Stelle mit N_j=1 hat χ=0 (Ebene). Ihr Produkt ist Q_τ(η), und e_t∈E_Y verlangt π_v(ℓ(v)²⊗η)∈π_v P^{(v)} für alle drei Farben. Wegen der einen Relation der p⊗p heißt das η ∈ N_{ℓ(v)}^{(v)} + ∩_{q≠ℓ(v)} N_q^{(v)} für v=(1,0),(0,1),(1,1). Zählt man die 20 Ω-Stellen, so müssen die χ=0-Produkte mindestens 18−chi1 = 11 bzw. 12 neue Zielrichtungen bringen. Farbfrei (jede Gerade mit ihrem besten Labelraum) sind bis zu 13 erreichbar (**vermutet**, Wegwerfprogramm). Bedingung (b) allein schließt also nichts aus.
3. **(a) und (b) zusammen, lokale Suche.** Modus `strong` setzt für die Typen mit N_j=1 nur die Regenbogenprodukte ein, für die übrigen Typen alle χ=0-Lösungen und die χ=1-Vertreter mit ΣN=0. Er sucht mit simuliertem Abkühlen eine Färbung. Auf den ersten 20 Restpaaren je eines Modells beider Tafeln erreicht die beste gefundene Färbung 35 bis 39 von 45 Zielrichtungen (`ref/strong.txt`). Das ist nur ein Hinweis (**vermutet**), kein Ausschluss.

**Hängestelle.** Gesucht ist für jedes Restpaar (θ,n) eine Entscheidung, ob es Teilräume N_p^{(v)}⊂Np(θ)_p gibt mit

- Σ_p dim N_p=27, N_p=⊕_v N_p^{(v)}, ∩_p N_p=0;
- Ziel ⊂ 𝒴(N) + P0′(N), wobei P0′ für die Typen mit N_j=1 nur die Regenbogenprodukte enthält.

Bei rem=0 (c=4) erzwingt (a), dass die gewählten Slots zusammen mit 𝔈∩P³ auf dem Graphen einer einzigen linearen Abbildung P/S→Q liegen. Das ist eine starke Strukturbedingung, die eine Suche Punkt für Punkt schneiden könnte. Ausgebaut habe ich das nicht.

Nicht benutzt sind außerdem die Schranken aus Lemma S (dim(𝓡∩(M⊗F²⊗U′)) ≤ 5j−1). Nach `V-QM` §3 sind sie mit 27 Paaren verträglich, könnten aber zusammen mit der Färbung schneiden.

## 5. ε>0: was fehlt

In 15.10 (2,0,2) (B/ε=25/4) und 15.10 (2,1,1) (26/2) ist T_b+S_b=ε>0. Dort gibt es Dreier und Einzelblöcke. Von §1.2 trägt dann nur der Teil für die Graphpaare. Es fehlt:

1. die ε-Bilder der Dreier (drei Stellen an einem Punkt mit allen drei Formen; ihre Pfade summieren sich zu null, GP) und der Einzelblöcke (e_t auf zwei Farben, nicht in einer einzigen);
2. damit die Zerlegung von E_Y nach Farben und die Injektivität von Σ auf E_Y. Satz R benutzt genau diese, um dim(E_Y∩𝔈) ≤ S zu schließen;
3. die Gestalt des Y-Spanns 𝒴 und von Y₀ für Dreier und Einzelblöcke.

Die Ω-Seite (§1.3) gilt unverändert, denn sie benutzt nur u=2 und die Ebene. Auch die 30 Modelle sind dieselben, denn bei den drei 15.10-Zeilen ist dim K₀=1 erzwungen (Fable, übernommen).

## 6. Tafel der Zeilen

| Profil | (u,dΩ,q) | B/ε | Ergebnis | Rest im Fall dim K₀=1 | sonst offen |
|---|---|---|---|---|---|
| 15.9 | (2,1,1) | 27/0 | offen | 30 Modelle; je Modell 249 (c=4) bzw. 1623 (c=3) Paare (θ,n) nach der Rangschranke | dim K₀=2 (H3) |
| 15.10 | (2,2,0) | 27/0 | offen | wie 15.9 | |
| 15.10 | (2,0,2) | 25/4 | offen | 30 Modelle mit Fables Register; Farbtest nicht anwendbar (§5) | |
| 15.10 | (2,1,1) | 26/2 | offen | wie (2,0,2) | |

Die drei u≥3-Zeilen hat dieser Auftrag nicht berührt.

## 7. Programm und Gegenproben

`opus-m15-qp-farben/run.sh` (POSIX sh, C++17, python3 ohne Zusatzpakete, kein pip; Python läuft mit `-I`, `PYTHONSAFEPATH` ändert nichts). Laufzeit auf zwei Kernen knapp 6 Minuten (Referenzlauf 347 s, `lauf.txt`). Rückgabecode 0 nur, wenn alle Abgleiche stimmen:

1. `qpf rank` auf allen 30 Modellen gegen `ref/rank.sum` und die Prüfsumme der Restliste. Die Strukturproben Z und PSI sind überall ohne Ausnahme.
2. Bezug zu Fable: Klassenzahl und Zahl der bestehenden Klassen gleich `fable-m15-q-merkmal/ref/u2.sum` (als `ref/fable-u2.sum` kopiert). Die Γ-Bedingung schließt kein Paar aus.
3. Gegenprobe A: `check/verify.py` rechnet an jedem 199. Paar, das Fables Test besteht, alles nach, was in die Schranke eingeht: Fables Spanntest, Γ-Test, chi1, D, S, dim(Y₀+W₀), base und rmax. Außerdem rechnet es Probe Z nach. Es teilt keinen Code mit dem C++-Programm. Andere Wege: rechte Faktoren in A⊗V* mit den Gleichungen T b=0 statt einer Basis von X′, eigene Quadrik aus θ, ε wird bei jeder Elimination mitgeführt, der Schnitt 𝔈∩P³ wird mit dem Zassenhaus-Verfahren berechnet. Die Stichprobe enthält ausgeschlossene und verbleibende Paare.
4. Gegenprobe B: Ohne Formbedingung erreicht die maximale Färbung alle 45 Zielrichtungen, bei allen 30 Modellen. Der Ausschluss kommt also aus dem Zusammenspiel von Färbung und Formklasse.
5. Gegenprobe C: der starke relaxierte Test mit lokaler Suche (§4), fester Startwert.

Programmcode: `src/qpf.cpp` übernimmt Modell, Kandidatenaufzählung, Quadrik und Grundgleichungen aus `fable-m15-q-merkmal/src/qmerk.cpp` (dasselbe Repo). Neu sind ε, die Graphpaare, die Γ-Bedingung, die Rangschranke, die Strukturproben und die Suche.

## 8. Beleggrenze

- Niemand hat die Herleitungen in §1 und §2 gegengelesen. Satz R ruht auf übernommenen Stücken: der D₄-Klassifikation mit „gleichen Pfaden“ (GP §4), Lemma B, Lemma P, Folgerung P1 und P2, der Typgestalt und dem Formtest von Fable sowie (IH_15) über diese Berichte.
- Ich lese „gleiche Pfade“ als e_t=e_t′ in K*. Trägt diese Lesart nicht, trägt §1.2 nicht.
- Die Rechnung prüft, dass der Test folgerichtig gebaut ist. Sie prüft keine der übernommenen Aussagen.
- Die Suchergebnisse in §4 sind heuristisch. Ein Fehlschlag der Suche ist kein Ausschluss.

**Verbrauch:** Subagenten 0, Fremdmodell-Anfragen 0.
