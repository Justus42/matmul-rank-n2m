Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung π′ = 4, Teil Zählung: lokale Labelmodelle und Schlüsselkapazität

**Autor:** Claude Code (Opus 5.5), einzelne Sitzung außerhalb der Stufen. **Auftrag:** `erkundung/moonshots/3213-fanokern/auftrag-gegenlesung-13-3-pi-vier-zaehlung.md` (Auftragsnummer `gegenlesung-13-3-pi-vier-zaehlung`).

**Lesestand.** `main` bei `d5116ff`. Der Auftrag und F5 liegen noch nicht auf `main`, sondern auf dem Zweig `begleitchat-pi4-ende` (Pull Request 1923) bei `7f2d01f`: Auftrag Blob `0913160d`, F5 Blob `f9e91632`. Die übrigen Blobs: K14 `466e6d5e`, E13 `b5faa4e3`, K13 `ff266065`.

**Kürzel wie im Auftrag:** K14 = `chatgpt-13-3-klasse-siebensiebensieben.md`, E13 = `chatgpt-13-3-klassen-elf-bis-dreizehn.md`, K13 = `chatgpt-13-3-klasse-dreizehn-schnitt.md`, F5 = `chatgpt-13-3-schluesselzaehlung-fuenferklassen.md`. Weiter: PV = `chatgpt-13-3-pi-vier.md`, Fable = `fable-13-3-rest.md`. Alle Pfade liegen unter `erkundung/moonshots/3213-fanokern/`.

**Belegarten.** *hergeleitet*: eigene Herleitung hier. *nachgerechnet*: mit einem eigenen Programm aus `gegenlesung-13-3-pi-vier-zaehlung/`. *übernommen*: Eingang, von mir nicht nachgerechnet. Dots Programme habe ich weder benutzt noch gelesen. Seine Referenzausgabe `ref/catalogue.txt` in F5 habe ich nur zum Zahlenvergleich angesehen.

---

## Teil 1: Urteil

### Übersicht

| Nr. | Prüfpunkt | Fundstelle | Urteil |
|---:|---|---|---|
| 1 | Label-Direktheit bei t = 2 | E13 §1.1, F5 §0 | **trägt** |
| 2 | Lokales Modell mit einer, zwei oder drei Rechtsrelationen, DP mit Maskenschnitt | K14 §2, E13 §§1.2–1.3, F5 §1 | **trägt mit Präzisierung** (P1) |
| 3 | Labelunabhängigkeit bei fester Linksmatrix, Kapazität C(K_all) ≥ 16 − κ₀ ≥ 8 | E13 §4.1, F5 §0, §2 | **trägt** |
| 4 | Querkanäle μ_c, Quotientenkoordinaten, Außengerade, Lockerung bei gleichen Paketpunkten | E13 §4.2, F5 §2 | **trägt mit Präzisierung** (P2) |
| 5 | Farbreihenfolge, Rückpermutation, Vollständigkeit der t-Muster, Registerzuordnung | E13 §0, F5 §0, K14 §3 | **trägt** |

Ich habe **keine Lücke** gefunden. Alle Modellzahlen in F5 §2, E13 §§2–3 und K14 §3 habe ich mit eigenem Code genau wiedergefunden (Tabellen unten). Abweichend vom Auftrag fällt **Klasse 14** schon im Zählteil: Kapazität und Querkanäle genügen, der Normalenschluss aus K14 §5 wird dafür nicht gebraucht.

### 1. Label-Direktheit (trägt)

**Hergeleitet.** Es sei t_c = 2, also r̄₁, r̄₂ unabhängig in Ŵ_c/W_c. Für einen einfachen Tensor P ⊗ v ∈ D_c mit Label l gilt modulo A ⊗ W_c

  P ⊗ v̄ = l₁ P₁ ⊗ r̄₁ + l₂ P₂ ⊗ r̄₂.

Der Koeffizientenvergleich in der Basis r̄₁, r̄₂ gibt l_i = 0 oder P = P_i. Der Schluss benutzt nur den Quotienten nach W_c. Er hängt also nicht daran, ob die reinen Rechten unabhängig sind (d = β − w beliebig).

- **Fünferfarbe, (7,6), (8,6), (6,6).** Dort ist t = 2 erzwungen. Der Überschuss e = 3(w + t) − β − 16 ≥ 0 (Fable Satz 2, gegengelesen) gibt t ≥ 2 für (5,5), (6,6), (7,6) und (8,6). Die Aussage gilt also für alle vier.
- **Alle lokal erlaubten Labels sind vorhanden.** P_i ⊗ r_i hat Label e_i. Bei P₁ = P₂ = P hat P ⊗ (r₁ + r₂) Label e₁ + e₂. Label 0 ist an jedem Punkt durch den Nullwert oder einen reinen Wert gedeckt, also großzügig richtig.
- **Nachgerechnet** (`lokal.py`, `ref/lauf-lokal.txt`). Der allgemeine DP (Punkt 2) mit zwei neuen Richtungen gibt bei d = 0, 1, 2 und beiden Punktlagen genau eine Labelmenge, die lokale. Bei d = 2 sind das 889 bzw. 491 DP-Zustände. Jeder Endzustand ist durch eine explizite Tensorbasis mit allen 2^(β+2) Summen bestätigt. Dazu kommen je 120 zufällige Farbhüllen (7,6,2), (8,6,2), (6,6,2), (5,5,2) in A ⊗ F₂¹³ ohne Normalform. Alle haben genau die lokale Labelmenge.

### 2. Lokales Modell und DP (trägt mit Präzisierung)

**Hergeleitet: die Normalform ist vollständig.** B_c hat eine Basis aus β einfachen reinen Tensoren. Ihre Rechten spannen W_c (Dimension w). Wähle w davon mit unabhängigen Rechten u_j. Die d = β − w übrigen reinen Stellen D_m ⊗ r*_m haben r*_m ∈ W_c. Die Paketrechte sind r_i = (W-Anteil) + Σ_k N_{ki} y_k mit t neuen Richtungen y_k. Der Rang von N ist t. Ein Element Σ_h b_h d_h ⊗ v_h von D_c hat in der Rechtsbasis (u_j, y_k) die Koeffizienten

  b_j d_j + F_j(c) bei u_j,  G_k(c) bei y_k,  c = (k, l).

Es ist genau dann einfach von der Form P ⊗ v, wenn alle Koeffizienten in ⟨P⟩ liegen. Weil b_j frei ist, heißt das F_j(c) ∈ ⟨P, d_j⟩ und G_k(c) ∈ ⟨P⟩. Das ist F5 (1), und mit d = 0, G = 0 ist es E13 (D1). Die Basis ist genau dann unabhängig, wenn kein c ≠ 0 G(c) = 0 und F_j(c) ∈ ⟨d_j⟩ für alle j erfüllt. Das ist F5 (2) bzw. E13 (D2). Der Fall l = 0, k ≠ 0 prüft dabei dim B_c = β, also auch r*_m ≠ 0.

**Zustandsidentifikation (trägt).** Jede Stelle wirkt nur über ihren Typ (a_j, d_j) und nur durch Schnitt zweier Masken: über (P, c) für die Einfachheit, über c für die Unabhängigkeit. Gleiche Maskenpaare haben dieselben Fortsetzungen. Die Labelmenge entsteht erst am Ende durch Projektion (P, c) → (P, l), mit **einem** k für alle j. So macht es F5 §1. E13 §1.3 ist der Fall d = 0.

**Erweiterung auf eine zusätzliche reine Relation (trägt, vollständig).** Die Fälle (11,10,0) und (10,9,0) haben d = 1, t = 0, also drei Rechtsrelationen. Die Fälle (9,8,1) und (8,7,1) haben d = 1, t = 1, also zwei. Die Normalform oben deckt sie ohne Zusatzannahme ab. Insbesondere muss die Extra-Relation nicht auf einer Fano-Geraden liegen.

**d ∈ {0, 1} bei t < 2 (trägt).** In Fables Tabelle kommt t < 2 nur bei (11,11), (11,10), (10,10), (10,9), (9,9), (9,8), (8,8), (8,7), (7,7) vor, also bei d ≤ 1. Die einzige Farbe mit d = 2 ist (8,6), und dort ist t = 2 erzwungen.

**K14 §2.1 (eine Relation, trägt).** Die geschlossene Formel (lokale Labels, dazu höchstens ein Fremdort R = U + V bei Relationsstütze {U, V}) stimmt mit meinem DP überein: 16 bzw. 21 Modelle, als Mengen gleich (`reihenfolge.py`, `ref/lauf-reihenfolge.txt`).

**Nachgerechnet (`lokal.py`, eigener DP als Breitensuche über Maskenpaare).**

| (d, t) | Farben | Modelle, P₁ ≠ P₂ | Modelle, P₁ = P₂ | DP-Zustände | größte Tiefe |
|---|---|---:|---:|---|---:|
| (0, 2), (1, 2), (2, 2) | (5,5), (6,6), (7,6), (8,6) … | 1 | 1 | – | 0–2 |
| (0, 1) | (7,7), (8,8), (9,9) mit t = 1 | 16 | 21 | 18 / 24 | 2 |
| (1, 1) | (8,7), (9,8) mit t = 1 | 54 | 78 | 1 106 / 1 401 | 3 |
| (0, 0) | (8,8), (9,9), (10,10), (11,11) mit t = 0 | 88 | 115 | 104 / 137 | 3 |
| (1, 0) | (10,9), (11,10) mit t = 0 | 701 | 886 | 13 789 / 18 328 | 4 |

- Die Modellzahlen sind dieselben wie in F5 §1, E13 §1.3 und K14 §2.2.
- Die Zustandszahlen bei (1, 0) sind über die sieben Extra-Punkte D summiert. Sie stimmen mit der Summe der Einzelzahlen in F5 `ref/catalogue.txt` überein: 2322 + 2322 + 1769 + 4 · 1844 = 13 789 und 4030 + 6 · 2383 = 18 328.
- **Korrektheit:** Jeder der 28 943 DP-Endzustände wird aus seinem Typzeugen als Tensorbasis gebaut. Durch Aufzählen aller Summen werden Unabhängigkeit und Labelmenge bestätigt. Eine Stichprobe wird zusätzlich auf echte Breite w aufgefüllt.
- **Vollständigkeit:** je 120 zufällige Farbhüllen für alle 14 Farbtypen der Tabelle, direkt in A ⊗ F₂¹³ gebaut, ohne Normalform und mit dünn besetzten Relationen. Jede Labelmenge (bei t = 1 mit n) liegt in der DP-Familie. Dazu kommt die Herleitung oben.

**P1 (Präzisierung zum Auffüllen).** F5 §1 und E13 §1.3 füllen „auf w bzw. β Stellen“ auf. Dafür muss jeder Endzustand mit **höchstens w** Stellen von nichtnullem Typ erreichbar sein. Nur die w unabhängigen Stellen tragen einen Typ; die Schranke ist w, nicht β, wie E13 §1.3 („DP iteriert bis β“) nahelegt. Gemessen ist die größte nötige Tiefe 4 bei (1, 0), 3 bei (0, 0) und (1, 1) und 2 bei (0, 1). In allen Farben mit t < 2 ist w ≥ 7. Der Schluss trägt also.

### 3. Labelunabhängigkeit und Kapazität (trägt)

**Hergeleitet.** Haben aktive Basis-Ω ω₁, …, ω_k dieselbe **geordnete** Linksmatrix (p, q), so ist jede Teilsumme wieder (p, q) ⊗ (Σx, Σy). Denn das Produkt ist linear im rechten Faktor. Die Summe ist nicht null, weil die Basis unabhängig ist, und p, q sind unabhängig, also ist die Summe ein Ω. Ihr Label ist die Summe der Labels, weil Π und λ_c linear sind. Ist diese Summe null, so ersetzt die Teilsumme einen ihrer Summanden. Die Basis bleibt eine Rang-eins-Basis derselben Form (42 Paare, sechs Paket-Y, 16 Ω), und κ₀ wächst. Das widerspricht der Maximalität. Also sind die (a, b) ∈ F₂⁴ einer Linksmatrix linear unabhängig. Die Zahl der aktiven Ω ist genau 16 − κ₀, und jedes aktive Ω liegt in K_all. Es folgt

  16 − κ₀ ≤ C(K_all) = Σ_(p,q) rank{(a, b) : (p, q, a, b) ∈ K_all},

mit κ₀ ≤ 8 (übernommen) also C ≥ 8. Das trägt genau so, wie es in E13 §4.1 und F5 §0 steht.

**Zwei Bemerkungen (nachgerechnet).**
- **Der Ausschluss der Klassen hängt nicht an der Kapazität.** Ersetzt man C ≥ 8 durch die schwächere Bedingung „mindestens acht verschiedene Schlüssel“ (gegengelesen in `gegenlesung-13-3-pi-vier-werkzeuge.md` §0), so fallen mit Querkanälen und Außengerade dieselben Klassen (`ohne-kapazitaet.py`). Bei Klasse 14 braucht man dann die Außengerade: Sechs Modelle bestehen die Querkanäle, keines die Außengerade.
- **Zeilenweise trägt die Kapazität mehr als C ≥ 8.** Die Bedingung C ≥ 16 − κ₀ gilt je Registerzeile. Die Überlebenden des Zählteils haben in Klasse 7 und 9 genau C = 9, in Klasse 13 C ∈ {8, 9, 10}. Dadurch fallen im Zählteil schon 244 von 283 Signaturen der Klasse 7, 349 von 412 der Klasse 9 und 168 von 362 der Klasse 13 (Register `fable-13-3-rest/rest-nach-farbquotient.jsonl`, `rest-kappa.py`). In Klasse 10 fällt so nichts, dort ist C bis 18. F5 benutzt nur C ≥ 8. Das ist schwächer, aber richtig.

### 4. Querkanäle und Außengerade (trägt mit Präzisierung)

**Übernommen:** die Schranke μ_c = max(0, 16 + β_c − 3w_c) für jeden der beiden Kanäle ℓ_e ⊗ ρ̄_c, e ≠ c (PV §3, gegengelesen in `gegenlesung-13-3-pi-vier-werkzeuge.md` §3: „trägt“). Ebenso der Außengeradensatz (PV §2, dort §2).

**Hergeleitet: die Quotientenkoordinaten.** Für einen Schlüssel ist ℓ_c ⊗ ρ̄_c = Σ_i l_i P_i ⊗ r̄_ic modulo A ⊗ W_c, mit l = Label in Farbe c.
- **t = 2:** In der Basis r̄₁, r̄₂ ist ρ̄_c = l, bei beiden Punktlagen. Die Label-Direktheit sichert P_i = ℓ_c, wo l_i = 1 ist.
- **t = 1:** G(l) = l₁n₁P₁ + l₂n₂P₂ liegt in ⟨ℓ_c⟩, weil (ℓ_c, l) ∈ L_c ist. Also ρ̄_c = 1 genau bei G(l) ≠ 0. Das ist F5 §2.
- **t = 0:** ρ̄_c = 0. In allen Farben der Tabelle mit t = 0 ist auch μ_c = 0.

Der Wert ρ̄_c hängt nur vom Schlüssel und vom lokalen Modell ab. Inaktive Ω geben null. Der Rang über ganz K_all ist deshalb eine obere Schranke für den Rang der tatsächlichen aktiven Ω, und der großzügige Test ist notwendig. Die Lockerung bei P₁ = P₂ (dort keine Außengerade) ist nur eine Lockerung.

**P2 (Präzisierung: welcher Test trägt welchen Ausschluss; nachgerechnet, `ref/lauf-schluessel.txt`, `ohne-kapazitaet.py`).**
- **Klassen 1, 3 und 6** fallen schon an den rohen Querkanälen, **ohne** Außengerade. In Klasse 1 und 3 scheitern die Modelle mit C ≥ 8 an einem Kanal einer Farbe mit t = 2. Bei der Fünferfarbe ist der Rang dort 3 bis 5 statt 6, bei der Sechserfarbe in Klasse 3 auch 3 statt 4.
- **Der Klassenquotient allein reicht dort nicht.** Für Fables korrigierte Vertreter z_c (Satz 1, so in K14 §4) muss der Rang ebenfalls mindestens μ_c sein. Diese Bedingung allein lässt in Klasse 1 und in Klasse 3 je 76 Modelle stehen.
- Der Ausschluss der Klassen 1 und 3 hängt also an der Kanalschranke aus PV §3, und zwar für **beide** Kanäle einzeln. Diese Schranke ist gegengelesen. Man sollte sie aber als den tragenden Eingang dieser beiden Klassen nennen. F5 §2 nennt Querkanäle und Außengerade nur zusammen.

### 5. Farbreihenfolge und Registerzuordnung (trägt)

**Hergeleitet.** GL₂(F₂) auf der inneren Dimension wirkt als S₃ auf den Farben. Sie wirkt auf (ℓ₀, ℓ₁, ℓ₂) und (t₀, t₁, t₂) mit derselben Permutation, und die Paketlabels e₁, e₂ bleiben fest.
- Die geordneten Linksmatrizen werden bijektiv permutiert, die Labelpaare (a, b) durch eine feste lineare Abbildung.
- Schlüsselzahl, Kapazität, Kanalränge und Außengerade sind daher invariant.
- Die kanonische Reihenfolge mit Rückpermutation deckt jede geordnete Signatur.

**Nachgerechnet.**
- **Reihenfolge** (`reihenfolge.py`): Jede Klasse und jedes t-Muster ist in allen sechs Farbreihenfolgen neu gerechnet, bei beiden Punktlagen, zusammen 550 Vergleiche. Modellzahl, größte Schlüsselzahl, größtes C, die Zahlen mit ≥ 8 Schlüsseln, mit C ≥ 8, nach Querkanälen und nach Außengerade sind überall gleich.
- **t-Muster vollständig.** F5 `ref/catalogue.txt` enthält in jeder der Klassen 1 bis 10 jedes Muster aus Fables Spalten: 1, 1, 1, 1, 3, 4, 6, 3, 6 und 9 Muster. Ebenso E13 §§2–3 (Klassen 11, 12 je drei, Klasse 13 sechs) und K14 §3 (alle acht).
- **Die Spalte t = 0 der Klassen 1 bis 4 ist nicht nötig.** Fables §5.1 gibt dort t = 0 in der großen Farbe. Ohne diesen Eingang erlaubt der Überschuss t ∈ {0, 1, 2}. Auch die Muster (2,2,1) und (2,2,2) fallen dort im Zählteil: höchstes C ist 6 bzw. 0 (`ohne-t-null.py`).
- **Register** (`register.py`). In allen vier Registern (Fable nach §5, nach K14, nach E13, nach K13) gehört jede Signatur zu genau einer der 14 Klassen. Die Zahlen je Klasse sind 160, 109, 406, 270, 406, 420, 283, 123, 412, 142, 172, 458, 362, 68. Das sind genau die Eingangszahlen in F5 §7, E13 §4.4 und K14 §6.

### Nachrechnung: Vergleich mit F5 §2, E13 §§2–3 und K14 §3

`schluessel.py`, Summe über alle t-Muster und beide Punktlagen. „Quer“: beide Kanäle jeder Farbe mit μ_c > 0. „+Außen“: dazu die Außengerade bei P₁ ≠ P₂. Die letzte Spalte ist kein Zählteil. Sie ist der Normalentest (Dimension des Normalenspanns ≥ 2), nur zum Abgleich mit F5.

| Klasse | (β,w) je Farbe | Modelle | max. Schlüssel | max. C | ≥ 8 Schlüssel | C ≥ 8 | Quer | +Außen | Normalen ≥ 2 |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | (5,5),(5,5),(11,10) | 1 587 | 10 | 10 | 336 | 236 | 0 | 0 | 0 |
| 2 | (5,5),(5,5),(11,11) | 203 | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| 3 | (5,5),(6,6),(10,9) | 1 587 | 10 | 10 | 336 | 236 | 0 | 0 | 0 |
| 4 | (5,5),(6,6),(10,10) | 203 | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| 5 | (5,5),(7,6),(9,9) | 242 | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| 6 | (5,5),(7,7),(9,8) | 2 673 | 11 | 10 | 622 | 500 | 0 | 0 | 0 |
| 7 | (5,5),(7,7),(9,9) | 4 799 | 11 | 10 | 372 | 52 | 4 | 4 | 4 |
| 8 | (5,5),(8,6),(8,8) | 242 | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| 9 | (5,5),(8,7),(8,8) | 16 598 | 17 | 16 | 9 492 | 8 792 | 4 | 4 | 4 |
| 10 | (5,5),(8,8),(8,8) | 29 794 | 21 | 18 | 14 588 | 12 892 | 256 | 256 | 140 |
| 11 | (6,6),(6,6),(9,9) | 242 | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| 12 | (6,6),(7,6),(8,8) | 242 | 6 | 6 | 0 | 0 | 0 | 0 | 0 |
| 13 | (6,6),(7,7),(8,8) | 4 799 | 11 | 10 | 372 | 52 | 52 | 52 | 20 |
| 14 | (7,7),(7,7),(7,7) | 15 561 | 10 | 9 | 2 670 | 960 | 0 | 0 | 0 |

**Abgleich.**
- **F5 §2.** Die Spalten Modelle, max. C, C ≥ 8 und „nach Quer-/Außentest“ (0, 0, 0, 0, 0, 0, 4, 0, 4, 256) stimmen für die Klassen 1 bis 10 genau. Die Normalenzahlen 4, 4, 140 ebenso. Auch die Einzelzeilen in `catalogue.txt` (je Muster und Punktlage) stimmen, etwa Klasse 10 (2,0,0) bei P₁ ≠ P₂: 7 744 Modelle, C bis 18, 3 572 mit C ≥ 8, 248 nach Quer/Außen.
- **E13 §2.** Klassen 11 und 12: bei t = 0, 1, 2 in der dritten Farbe höchstens 6, 2, 0 Schlüssel. Genau so.
- **E13 §3.** Klasse 13 hat höchste Schlüsselzahlen (2,2,0): 6, (2,2,1): 2, (2,2,2): 0, (2,1,1): 5, (2,1,2): 2, (2,1,0): 11. Bei (2,1,0) gibt es 1 408 und 2 415 Modelle, davon 120 und 252 mit ≥ 8 Schlüsseln, und 20 mit Normalendimension 2. Alles gleich.
- **K14 §3.** (2,2,2): 0, (2,2,1): 2, (2,1,1): 5, (1,1,1): 10 bzw. 9 Schlüssel. (1,1,1) hat 744 und 1 926 Modelle mit ≥ 8 Schlüsseln. Nach dem Klassenquotienten bleiben 324 und 1 296. Gleich.
- **Neu gegenüber K14.** Keines dieser 324 + 1 296 Modelle hat C ≥ 8. Umgekehrt haben die 384 + 576 Modelle mit C ≥ 8 in **allen sechs** Kanälen den Rang 0, gebraucht wird 2. Sie scheitern auch am Klassenquotienten.

**Was im Zählteil stehen bleibt.**
- Klasse 7 und Klasse 9: je 4 Modelle, Muster (2,1,0), P₁ ≠ P₂, C = 9.
- Klasse 10: 256 Modelle, davon 248 mit Muster (2,0,0), C zwischen 8 und 18.
- Klasse 13: 52 Modelle, Muster (2,1,0), P₁ ≠ P₂, C ∈ {8, 9, 10}.
- **Gemeinsame Auswahl** (`gemeinsam.py`): Für diese Reste in den Klassen 7, 9, 13 gibt es zu jedem κ₀ mit 16 − κ₀ ≤ C eine Auswahl von genau 16 − κ₀ Schlüsseln. Sie ist je Linksmatrix labelunabhängig und erfüllt Querkanäle, Klassenquotient und Außengerade zugleich. Der Zählteil ist dort ausgeschöpft.

### Ergebnis

**Nach meiner Prüfung fallen allein durch den Zählteil die Klassen 1, 2, 3, 4, 5, 6, 8, 11, 12 und 14. Von Klasse 13 fallen alle t-Muster außer (2,1,0) bei verschiedenen Paketpunkten. Die Klassen 7, 9, 10 und der Rest von 13 brauchen den Strukturteil.**

---

## Teil 2: Was sich ergibt (vermutet)

**V1. Die Kette hängt weniger am Normalenpunkt, als K14 vermuten lässt.** Klasse 14 fällt im Zählteil. Der gemeinsame binäre Normalenpunkt und der Binärzweig (TZ §§2–3) werden dann nur noch für die Reste der Klassen 9, 10 und 13 gebraucht. Klasse 7 hat in F5 §3 einen eigenen Schluss über Lemma S. Die parallele Strukturgegenlesung kann sich auf diese Reste beschränken.

**V2. Die Reste von 9 und 10 liegen alle im Gleichheitsfall von Satz 4.** Alle überlebenden Modelle der Klassen 9 und 10 haben eine Achterfarbe mit t = 0, also ŵ = 8. Mit der anderen Farbe b (β_b = 8) gilt 2ŵ_c + β_b = 24. Fables Slot-Normalform (§4.3, gegengelesen mit P5) gilt dann, unter Fables Zusatzannahme von höchstens einem Hüllenvektor der Fünferfarbe je Punkt: 𝔊_b = ⊕_j L_j ⊗ ζ_j, und jedes Basis-Ω mit Wert u_j in der Fünferfarbe hat ℓ_b ∈ L_j. Diese Bedingung ist lokal, wie die Schlüsselzählung. Vermutet: Als zusätzlicher Filter auf K_all leert sie die 4 + 256 Modelle ohne den Auswertungsträger aus F5 §§4–6. Für Klasse 7 (ŵ = 9) und Klasse 13 (keine Fünferfarbe) gilt das nicht.

**V3. Zeilenweise Kapazität als Eingang für den Strukturteil.** Mit C ≥ 16 − κ₀ bleiben Klasse 7 und 9 nur in Zeilen mit κ₀ ∈ {7, 8} und Klasse 13 nur bei κ₀ ≥ 6. Bei κ₀ = 7 ist jeder der neun Schlüssel aktiv. Vermutet: Für diese Zeilen reichen die j-abhängigen gemeinsamen Tests aus E13 §4.2 (Zweifarbenquotient, Kontraktion), angewandt auf genau diese Auswahlen. Dann wäre der Ausschluss der Klassen 7 und 9 von F5 §§4–6 unabhängig.

---

## Läufe, Gelesenes, Offenlegung, Verbrauch

**Programme** (`gegenlesung-13-3-pi-vier-zaehlung/`, Python 3, nur Standardbibliothek, kein Zufall außer festem Startwert):
- `f2.py`: Rang über F₂, Punkte und Labels.
- `lokal.py`: Normalform, eigener DP (Breitensuche über Maskenpaare), Tensorprobe aller Endzustände, aufgefüllte Stichprobe, Zufallshüllen ohne Normalform.
- `schluessel.py`: K_all, C, Querkanäle, Klassenquotient, Außengerade und Normalendimension für alle 14 Klassen, alle t-Muster, beide Punktlagen.
- `reihenfolge.py`: alle sechs Farbreihenfolgen; die Einrelationsformel aus K14 §2.1 gegen den DP.
- `ohne-t-null.py`, `ohne-kapazitaet.py`: die beiden Robustheitsproben.
- `rest-kappa.py`: die zeilenweise Kapazität.
- `gemeinsam.py`: die gemeinsame Auswahl.
- `register.py`: die Registerzuordnung.
- `run.sh`: rechnet alles in ein Zeitverzeichnis und vergleicht acht Ausgaben bytegenau mit `ref/`. Der Lauf mit `PYTHONSAFEPATH=1` endet mit Fehlercode 0, Wandzeit etwa 20 Sekunden.

**Rechenblöcke.** Einer von vier erlaubten, mit vielen Läufen von je unter zehn Sekunden.

**Gelesen.**
- Ganz: `CLAUDE.md` (eingeblendet), der Auftrag, `versuche/README.md`, `versuche/V-F133-rest.md`, `versuche/V-O133-klassen-eins-zwei-vollsuche.md`, K14, E13, F5, `fable-13-3-rest.md`, `chatgpt-13-3-pi-vier.md`.
- In Teilen: K13 §§0–2, `gegenlesung-fable-13-3-rest.md` (Kurzantwort, §§1.3, 1.6–1.8, V1), `gegenlesung-13-3-pi-vier-werkzeuge.md` (Kurzantwort, Teil 1 §§0–4, Präzisierungen), F5 `ref/catalogue.txt` und `README.txt` (nur Zahlen), die vier Register.
- Die übrigen Dateien in `versuche/` habe ich nur nach Namen durchgesehen.
- Nicht gelesen: Dots Programme; `PROTOKOLL.md`, `STATUS.md`, `LOG.md` (der Auftrag liegt außerhalb der Stufen und nennt nur `CLAUDE.md` und `versuche/`).

**Offenlegung.** Der Auftrag lag nicht auf `main`, sondern nur im offenen Pull Request 1923. Ich habe ihn und F5 von dort gelesen. Aus dem Projektgedächtnis war nichts eingeblendet. Gescheiterte Ansätze gab es keine; die gemeinsame Auswahl, die nichts weiter streicht, steht oben als Ergebnis.

**Verbrauch.** Eine Claude-Code-Sitzung, keine Subagenten, keine Fremdmodell-Anfragen, kein Lean-Bau.
