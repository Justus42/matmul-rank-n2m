Außerhalb der Stufen, ungeprüft, kein Status.

# Kettenprüfung R(⟨4,2,10⟩) ≥ 63

**übernommen (Quelle: Git).** Lesestand ist `b833d160d1aeef004fb850d0f6d5fb67de1f2e3e` („Ablage sechs Restprofile Kopplung, zwei Auftraege“). Das ist der erste Commit auf `main`, der `erkundung/n2n/auftrag-opus-kette-4210-63.md` enthält. Er kam mit dem Merge `7cd294b` (#1265) auf `main`. Zwischen beiden Commits gibt es keinen Unterschied. Jede Kettendatei hat auf `main` genau einen Commit, nämlich den, mit dem sie angelegt wurde. Alle früheren Gegenlesungen haben also denselben Text gelesen, der hier vorliegt.

**übernommen (Quelle: Dateien am Lesestand).** Gelesen habe ich:
- `CLAUDE.md`, den Auftrag und in `erkundung/LANDKARTE.md` den Strang 5;
- vollständig: `chatgpt-laenge-6m2-m10.md` (im Folgenden „Länge 62“), `chatgpt-moonshot-4210.md` („Moonshot 4210“), `antigravity-gegenlesung-profilfilter.md`, `antigravity-profilfilter-bed13.md`, `begleitchat-lesenotiz-laenge62.md`;
- `chatgpt-n4-beweisfassung.md` §2 („Beweisfassung“); `chatgpt-moonshot-n4-alle-m.md` §2 und §4.1 („Moonshot alle m“); `chatgpt-4210-rest6-kopplung.md` §§0–1 und 4–5 („rest6“);
- jeweils §0 von `chatgpt-4210-gesaettigt.md`, `chatgpt-4210-schlupf-eins.md`, `chatgpt-4210-rho7.md`, `chatgpt-4210-schlupf-zwei.md` (dazu §2) und `chatgpt-4210-rest14.md`;
- die Opus-Gegenlesungen `opus-gegenlesung-ds.md` §§0–1, `opus-gegenlesung-4210-gesaettigt.md` §§0, 6–7, `opus-gegenlesung-4210-schlupf-eins.md` §§0, 7–9, `opus-gegenlesung-4210-rho7.md` §0, `opus-gegenlesung-4210-schlupf-zwei.md` §§0–1, 7–9, `opus-gegenlesung-4210-rest14.md` §§0, 7–9;
- `gegenlesung-n4-alle-m.md` (Fable) §1 und die Stellen zu Lemma 1 und Lemma 2; `antigravity-gegenlesung-gleichheitsfamilie.md` §1;
- `grad-zwei-astra/bericht.md` Kopf und §1; in `chatgpt-grad-zwei.md` die Gliederung, Lemma 1 (§2) und (Vel) (§3.4); `begleitchat-lesenotiz-grad-zwei.md`; `stand.yml` (Eintrag `n4210-63`).

Kein Lean, kein Fremdmodell. Ein Rechenblock, Python 3, mit mehreren kurzen Läufen, zusammen unter einer Minute. Die Endfassung in §5 läuft etwa zwei Sekunden. Ins Projektgedächtnis eingeblendete Prüfurteile habe ich nicht gesehen.

## 0. Ergebnis

**hergeleitet.** Unter der Annahme, dass `chatgpt-4210-rest6-kopplung.md` trägt, schließt sich die Kette. Dann folgt R_K(⟨4,2,10⟩) ≥ 63 über jedem Körper K. Ich habe keine Schnittstelle gefunden, an der die Ausgabe eines Glieds nicht zu dem passt, was das nächste voraussetzt. Ich habe auch keinen Fall gefunden, den kein Glied behandelt. Das gilt für kürzere Längen, Nullterme, den Zweig D₀ ≠ 0, Profile außerhalb des 238er-Filters, negativen Schlupf und Schlupf über 2.

**hergeleitet.** Die Landkarte nennt als ungelesene Glieder „(Vel) und Lemma 1“. Beide stehen in `chatgpt-grad-zwei.md`, nämlich Lemma 1 in §2 (Z. 56) und (Vel) in §3.4 (Z. 164). Sie sind **keine Glieder der Kette**. Den Zweig D₀ ≠ 0 behandelt Länge 62 §3 eigenständig, mit (V) und (N) direkt aus (B4). Diese Fassung hat Antigravity gelesen. Die tatsächlich ungelesenen Glieder stehen woanders, nämlich in Länge 62 §2: δ ≤ 3, die beiden Büschelfilter (B+), die Bildgeradeninvarianz bei δ = 1 und die zweite Ungleichung von (C+). Diese Filterbedingungen hat nur ihr Autor gelesen. Antigravity hat §§1–3 gelesen, aber nur drei andere Bedingungen beurteilt, und der Begleitchat hat sie ausdrücklich nicht nachgerechnet.

**hergeleitet.** Davon sind zwei für die Kette unverzichtbar: eine der beiden Ungleichungen (B+) und die Bildgeradeninvarianz (§2.6). Ohne sie bleiben 15 Fünftupel außerhalb des 238er-Filters übrig, die kein späteres Glied behandelt: 13 mit Schlupf 3 und 2 mit Schlupf 2. δ ≤ 3 und die zweite Ungleichung von (C+) braucht die Kette nicht. Alle fünf Glieder habe ich gegengelesen (§4). Sie tragen. Sie sind kurz und reine lineare Algebra auf der Büschelblockform, ohne Bedingung an die Charakteristik.

**offen.** Damit hat jedes Glied außer rest6 mindestens einen Leser, der nicht sein Autor ist. Ein Leser außerhalb der Claude-Modelle fehlt aber bei den meisten Gliedern ab Moonshot 4210 (Tabelle, Spalte „gelesen von“). Diese Lesung ist keine Prüfung nach Abschnitt 5 des Protokolls und setzt keinen Status. Die Glieder mit Leser habe ich nicht erneut hergeleitet. Ich habe nur ihre Ein- und Ausgänge verglichen.

## 1. Die Glieder

„Schnittstelle“ heißt: Die Eingänge des Glieds sind wörtlich Ausgänge früherer Glieder, mit denselben Größen in derselben Normalform. Für Glieder, die nur eine Zahlenbedingung des Filters liefern, ist der Abnehmer der Filter (G14).

| Nr | Aussage | Fundstelle | gelesen von | Schnittstelle in Ordnung |
|---|---|---|---|---|
| G1 | R_K(⟨4,2,m⟩) ≥ 6m+2 für m ≥ 10, jeder Körper. Schließt Länge ≤ 61 und Nullterme bei Länge 62 aus | `lean/paket-n4/N4Large.lean`, `n4_rank_ge` (Z. 231), #1219 | Lean in der Erkundung; Aussagen-Abgleich des Bündels durch ChatGPT und Antigravity (#1253) | ja |
| G2 | Normalform über F = k(z): x₀ konstant, u Einheit, (B4), (SN), W surjektiv, dim 𝒦 = 22, dim Q = 12 | Beweisfassung §2.1; Länge 62 §1; Moonshot 4210 §2 | Fable (#1183); Neon (Zweikern, #1167); Antigravity (#1256 §1.2: (SN) aus (B4)); Opus (DS-Gegenlesung §1) | ja |
| G3 | Profilgrößen ρ, l, h, δ, s, k, j, q, t, generisch gewählt; h basisinvariant | Beweisfassung §§2.1–2.2; Länge 62 §1 | Fable (#1183); Opus (DS §1) | ja |
| G4 | Budget 3m + h ≤ l + 3 dim Q, also h ≤ l + 6 | Länge 62 §2 Z. 44–46; `antigravity-gegenlesung-gleichheitsfamilie.md` §1 | Neon (#1171), dort ohne Längenannahme hergeleitet; zusätzlich folgt h ≤ l + 6 aus (DS) (G15) | ja |
| G5 | ρ ≥ 3 (Yang Lemma 14) | Beweisfassung §2.2 | Fable (#1183) | ja; für die Kette nicht nötig (§2.6) |
| G6 | (S_t): h ≥ 2ρ + δ + t, q ≤ 2t; (Zahl): j ≤ 2δ | Beweisfassung §2.2 | Fable (#1183); (S) auch Neon (#1171) | ja |
| G7 | Büschelblockform (MP), (MPmix); (Line): bei δ = 1 gilt T ⊆ K_C, also t ≤ ρ − 1 | Beweisfassung §4.1; Moonshot alle m §4.1, Lemma 2 | Fable (#1183, #1187) | ja |
| G8 | δ ≤ 3; (B+) l ≤ 3ρ − max(δ, j) und t ≤ ρ − max(0, j − δ); Bildgeradeninvarianz: δ = 1, s ≥ 2 ⇒ q ≤ 2ρ − 4; (C+) zweite Ungleichung p ≤ 3(k − t) | Länge 62 §2 Z. 50–60, 68, 70 | **nur der Autor**; hier gegengelesen (§4): trägt | ja |
| G9 | Mehrkernschranke: s ≥ 2 ⇒ p_* ≥ 5 und s ≤ 5; s = 1 ⇒ p_* = 3 | Beweisfassung §§3.1–3.4; `N4Barrier.lean`, `N4Coupling.lean` | Antigravity (#1256, #1260); Fable (#1183) | ja |
| G10 | (C+) erste Ungleichung 2q ≤ 3t + k − p (Moonshot alle m, Lemma 1) | Länge 62 §2 Z. 64–68; Moonshot alle m §2 | Fable (#1187); Antigravity (#1256 §3.2, Schritt 3A) | ja |
| G11 | (HK), (QS); Brücke: D₀ ≠ 0 erzwingt (V), kubische Injektivität und das Profil (6,10,15,0,4) | Länge 62 §2 Z. 72–76, §3.1 | Antigravity (#1256 §1.2); Begleitchat (Lesenotiz Länge 62) | ja |
| G12 | Astras Schluss im erzwungenen Modell: D₀ ≠ 0 unmöglich, also h ≤ 4k − 10 | Länge 62 §§3.2–3.3; `grad-zwei-astra/bericht.md` | Antigravity (#1256 §1.2, am Nachvollzug in Länge 62); Opus (#1208, am Astra-Bericht) | ja |
| G13 | Filterbedingung k ≥ 5 und h ≤ min(3k, 4k − 10) | Länge 62 §2, §3.3 | Antigravity (#1256, #1260) | ja |
| G14 | Zahlenfilter: 238 Fünftupel, Schlupf 0/1/2 mit 139/75/24 | Moonshot 4210 §5; Länge 62 §5 | Skript nachgerechnet vom Begleitchat und von Opus (Schlupf eins, Schlupf zwei, rest14); hier (§5) | ja |
| G15 | (KW), (AK), (N), (DS), (SB), Punktklassenlemma, stabiles (ZS) | Moonshot 4210 §§3–4.3 | Opus (#1226) | ja |
| G16 | Dualklassifikation bei Δ ≤ 1, nichtstabiler Fall | Moonshot 4210 §4.2; Schlupf eins §3.1 | Opus (Schlupf-eins-Gegenlesung §2) | ja |
| G17 | υ = 0: keine Zerlegung, unabhängig vom Filter | `chatgpt-4210-gesaettigt.md` | Opus (#1229) | ja |
| G18 | υ = 1: Δ = 1 und Profil (7,11,16,0,3) oder (7,12,17,0,3), unabhängig vom Filter | `chatgpt-4210-schlupf-eins.md` | Opus (#1238) | ja |
| G19 | Die beiden ρ = 7-Profile bei Δ = 1 fallen | `chatgpt-4210-rho7.md` | Opus (#1244) | ja |
| G20 | υ = 2 im Filter: Δ = 2, η₁ = η₂ = 0; 10 fallen, 14 bleiben mit Angabe von γ | `chatgpt-4210-schlupf-zwei.md`, mit Mirandola–Zémor Thm. 3.3 | Opus (#1251) | ja |
| G21 | 14 → 6 Fünftupel, 7 Paare (Fünftupel, γ) | `chatgpt-4210-rest14.md` | Opus (#1261) | ja |
| G22 | Die sechs Restprofile fallen, bei Δ = 2 und η₁ = η₂ = 0, ohne Annahme über γ | `chatgpt-4210-rest6-kopplung.md`, mit Peng–Wu und Mirandola–Zémor | nur Prosa; Gegenlesung getrennt beauftragt | ja (§2.5) |

**hergeleitet.** Neon ist Antigravity. Fable, Opus und, nach meinem Verständnis, der Begleitchat sind Claude-Modelle. Leser außerhalb von ChatGPT und Claude gibt es also nur bei G2, G4, G6 (nur (S)), G9 bis G13. Fables Lesungen #1183 und #1187 sind nach eigener Angabe nicht unabhängig voneinander.

## 2. Schnittstellen im Einzelnen

### 2.1 Anfang: kürzere Längen, Nullterme, Körper

**hergeleitet.** Für R ≥ 63 muss jede Zerlegung der Länge höchstens 62 ausgeschlossen sein.
- Länge höchstens 61 schließt G1 aus.
- Bei Länge 62 mit einem Nullterm (α_t = 0, β_t = 0 oder O_t = 0) streicht man diesen Term. Es bleibt eine Zerlegung der Länge 61, also wieder G1.

Länge 62 §1 Z. 27 nennt als Quelle noch „Moonshot für Länge 61 und Yangs Untergrenze“. Gemeint ist inhaltlich dasselbe, und es steht in G1. Antigravity (#1256 §1.2) zeigt zusätzlich, dass der Zweig D₀ ≠ 0 G1 nicht einmal braucht.

**hergeleitet.** Körper: G1 gilt über jedem Körper K. Eine Zerlegung über K bleibt eine Zerlegung derselben Länge über jeder Erweiterung. Die Normalform erweitert K rein transzendent zu einem unendlichen k (Länge 62 §1). Die Gegenlesungen von Opus rechnen mit k = k̄, und rest6 erweitert bis zum algebraischen Abschluss. Das ist verträglich:
- Ränge über k(z) ändern sich beim Übergang zu k̄(z) nicht.
- Die generische Wahl eines konstanten x₀ ist eine nichtleere offene Bedingung über k. Sie hat also k-Punkte, und das Profil ist über k und über k̄ dasselbe.
- „Statisch“ heißt in jedem Glied „über dem Konstantenkörper des jeweiligen Glieds definiert“. Jedes Glied schließt eine Zerlegung mit gegebenem Profil über seinem eigenen Konstantenkörper aus. Das genügt, denn eine Zerlegung über K liefert eine über k̄ mit demselben Profil.

Alle Glieder geben „über jedem Körper“ an, einschließlich Charakteristik 2 und 3 (G11/G12: Antigravity #1256 §1.3; G13: #1260; G17 bis G21 jeweils §0 der Opus-Lesung). G8 ist charakteristikfrei (§4).

### 2.2 Normalform und Bezeichnungen

**hergeleitet.** Die Glieder benutzen zwei gleichwertige Fassungen:
- Beweisfassung und Länge 62: Q = ker W / J mit J = u ⊙ ℬ, F_x(y) = [a(x)b(y)].
- Moonshot 4210 und spätere Glieder: Ŵ = W diag(u), 𝒦 = ker Ŵ, Q = 𝒦/ℬ, f_x(y) = [q_x b(y)].

Komponentenweise Division durch u bildet die erste Fassung isomorph auf die zweite ab. Ränge, Kerne und Bilder entsprechen sich.

Die übrigen Größen stimmen ebenfalls überein:
- l = dim L mit L = Σ im f_i = P/ℬ. Daraus folgt dim P = 10 + l = dim H^∨ (DS-Gegenlesung §1).
- δ wird überall in Q gemessen (Beweisfassung §2.1, Länge 62 §1). rest6 misst δ als dim f(V, N_x) in L ⊆ Q, also dieselbe Zahl.
- Den inneren Rückkehrkern definiert Länge 62 als D₀ = {y ∈ D : E_y(X) ⊆ D}, Moonshot 4210 §2 als ⋂ ker G_i. Wegen G_i(y) = E_y x_i mod D und E_y x₀ = y ∈ D ist das dieselbe Menge.
- rest6 definiert D = {y : A b(y) ⊆ B}. Das ist der gemeinsame Kern der F_i.
- h ist der Rang des Koszul-Operators. DS-Gegenlesung §1 und rest6 §1 zeigen, dass er basisunabhängig ist.

### 2.3 Generische Wahlen

**hergeleitet.** Jedes Profilmerkmal ist der Wert eines Rangs oder einer Kerndimension, und dieser Wert ist auf einer nichtleeren offenen Menge der Wahlen (x₀, x₁, x₂, x₃) konstant. Endlich viele solche Bedingungen lassen sich über dem unendlichen Körper gleichzeitig erfüllen. Diese Glieder verlangen zusätzliche Wahlen:
- G8 (zweite Ungleichung von (C+)): x₁ in der offenen Menge, auf der δ und t konstant sind.
- G8 (Bildgeradeninvarianz): ein Wechsel der Basis von span(x₂, x₃) bei festem x₁.
- G17 (Gegenlesung gesättigt, Präzisierung 2): eine zweite Wahl x₀′, die gleichzeitig alle Generizitätsbedingungen erfüllt.

Der Wechsel bei G8 ändert q, t, M_* und U_* nicht (§4.5). Die zweite Wahl bei G17 hat Opus als zulässig gelesen. Eine Unverträglichkeit der Wahlen über die Glieder hinweg sehe ich nicht. Im Filter muss ein einziges t alle t-Bedingungen zugleich erfüllen. So steht es im Skript, und so ist es richtig, denn alle t-Bedingungen beziehen sich auf dasselbe x₁.

### 2.4 Fallunterscheidungen

**hergeleitet.** Vollständigkeit der Fälle:
- **Innerer Rückkehrkern.** Mit d = dim D₀ ist entweder d > 0 oder d = 0. Den Fall d > 0 schließen G11 und G12 aus. Daraus folgt d = 0, und (HK) gibt h ≤ 4k − 10 (G13).
- **Schlupf.** υ = 6 + l − h ist eine ganze Zahl. υ < 0 schließen G4 und unabhängig davon (DS) aus, denn 0 ≤ Δ ≤ υ. Die Fälle υ = 0, 1, 2 behandeln G17 bis G22. Den Fall υ ≥ 3 schließt der Filter aus (§2.6).
- **Defektaufteilung (Δ, η₁, η₂) mit Summe υ.**
  - υ = 0: nur (0,0,0), G17.
  - υ = 1: G18 schließt η₁ = 1 und η₂ = 1 aus. Bei Δ = 1 bleiben zwei Profile, die G19 behandelt. G19 deckt beide Restfälle der Dualklassifikation ab: Ausnahmeebene konstant und D^∨ stabil. Den Fall H^∨ stabil schließt die Konstanz (KON) aus, den Fall einer bewegten Ausnahmegerade G18 §3.3.
  - υ = 2: G20 §2 schließt Δ = 0 und Δ = 1 aus, es bleibt (2,0,0). Danach wird nach γ ∈ {0, 1, 2} unterschieden. G20 schließt γ = 2 für alle 24 aus, G20 und G21 schließen γ = 1 bis auf (6,12,16,1,2) aus. rest6 braucht keine Annahme über γ.
- **Größe von N_U in rest6.** Ansatz I behandelt j = 2, das betrifft fünf Profile. Ansatz II behandelt j = 1, das ist nur (5,10,14,1,4). Nachgerechnet: Die sechs Profile haben j = 2, 2, 2, 2, 1, 2 (§5). Das passt.

### 2.5 Wörtlicher Abgleich der Ausgänge mit den Eingängen

**hergeleitet.**
- 139 + 75 + 24 = 238 (G14).
- G17 schließt jede Zerlegung mit υ = 0 aus, nicht nur die 139.
- G18 und G19 schließen jede Zerlegung mit υ = 1 aus, nicht nur die 75 (Schlupf-eins-Gegenlesung §7.2: ohne Filter kommt nur (6,10,15,0,4) hinzu, und der l = 10-Schluss erfasst es).
- Bei υ = 2 hängt die Liste am Filter: 24 → 14 (G20) → 6 (G21). Ich habe diese Buchführung mit eigenem Skript nachgerechnet (§5).
- Die Ausgabe von G21 sind die sechs Fünftupel (4,6,10,1,4), (4,7,11,1,4), (5,9,13,1,3), (5,10,14,1,3), (5,10,14,1,4), (6,12,16,1,2), jeweils mit Δ = 2 und η₁ = η₂ = 0. Das ist wörtlich die Tabelle in rest6 §0 mit der dort genannten Voraussetzung.

**hergeleitet.** rest6 §1 übernimmt Normalform, (SN), (SAT) und dim D^∨ = 10 + l − Δ = 8 + l aus Moonshot 4210. Das sind G2 und G15 in derselben Schreibweise.

rest6 benutzt (SN) für jede Erweiterung von F. Die Beweisfassung §2.1 sichert genau das („für jede Körpererweiterung k/F“). Die Gegenlesungen von Opus benutzen dieselbe Form.

### 2.6 Profile außerhalb des 238er-Filters

**hergeleitet.** Das Skript in §5 rechnet in einem Universum, das nur Definitionen benutzt. Es enthält alle ganzzahligen (ρ, l, h, δ, s) mit einem ganzzahligen t und folgenden Grenzen:
- 0 ≤ s ≤ 10, k = 10 − s, 0 ≤ ρ ≤ k, j = k − ρ;
- 0 ≤ δ ≤ 2j (Bild von N_U unter zwei Abbildungen);
- ρ ≤ l ≤ 12 (L ⊆ Q);
- 0 ≤ h ≤ min(3k, 3l) (H geht von U³ nach L³);
- 0 ≤ t ≤ min(k, ρ). Die Schranke t ≤ ρ folgt aus der Blockform; zum Gegentest habe ich sie weggelassen, das Ergebnis ändert sich nicht.

Darauf schalte ich die 13 Filterbedingungen einzeln an und aus:

| Bed. | Inhalt | Glied |
|---|---|---|
| A | ρ ≥ 3 | G5 |
| B | h ≤ l + 6 | G4 |
| C | h ≥ 2ρ + δ + t, q ≤ 2t | G6 |
| D | j ≤ 2δ | G6 |
| E | δ ≤ 3 | G8 |
| F | l ≤ 3ρ − max(δ, j) | G8 |
| G | t ≤ ρ − max(0, j − δ) | G8 |
| H | δ = 1 ⇒ t ≤ ρ − 1 | G7 |
| I | δ = 1, s ≥ 2 ⇒ q ≤ 2ρ − 4 | G8 |
| J | k ≥ 5 | G13 |
| K | 2q ≤ 3t + k − p | G9, G10 |
| L | p ≤ 3(k − t) | G8 |
| M | h ≤ 4k − 10 | G11 bis G13 |

**Ergebnisse:**
- Mit allen 13 Bedingungen entsteht genau die Menge des Originalskripts aus Moonshot 4210 §5: 238 Fünftupel, Schlupf 139/75/24.
- Nur mit den gelesenen Bedingungen A, B, C, D, H, J, K, M bleiben 481 Fünftupel, davon 243 außerhalb des Filters (Schlupf 0: 121, 1: 72, 2: 37, 3: 13). Schlupf 4 oder mehr kommt nicht vor.
- Davon erledigen G17 und G18/G19 ohne Filter alle mit Schlupf 0 und 1.
- Bei Schlupf 2 erledigen die Tests aus G20 ohne Filter alle bis auf zwei. Diese Tests hat Opus in der Schlupf-zwei-Gegenlesung §7.2 ohne Filter angewandt. Präzisierung 7 dort deckt dabei den Ausschluss eines konstanten R_z ab.
- Es bleiben 15 Fünftupel, die kein späteres Glied behandelt:

| Fünftupel | υ | k | j | q | fällt durch |
|---|---:|---:|---:|---:|---|
| (3,6,9,1,5) | 3 | 5 | 2 | 3 | I |
| (3,7,10,2,3) | 3 | 7 | 4 | 4 | F oder G |
| (3,8,11,2,3) | 3 | 7 | 4 | 5 | F oder G |
| (3,8,11,2,4) | 3 | 6 | 3 | 5 | F oder G |
| (3,9,12,3,1) | 3 | 9 | 6 | 6 | F oder G |
| (3,9,12,3,2) | 3 | 8 | 5 | 6 | F oder G |
| (4,9,12,1,4) | 3 | 6 | 2 | 5 | I |
| (4,10,13,2,2) | 3 | 8 | 4 | 6 | F oder G |
| (4,11,14,2,2) | 3 | 8 | 4 | 7 | F oder G |
| (4,11,14,2,3) | 3 | 7 | 3 | 7 | F oder G |
| (4,12,15,3,0) | 3 | 10 | 6 | 8 | F oder G |
| (4,12,15,3,1) | 3 | 9 | 5 | 8 | F oder G |
| (5,12,15,1,3) | 3 | 7 | 2 | 7 | I |
| (5,12,16,1,3) | 2 | 7 | 2 | 7 | I |
| (5,12,16,2,1) | 2 | 9 | 4 | 7 | F oder G |

Die kleinsten Mengen ungelesener Bedingungen, die die Kette schließen, sind {F, I} und {G, I}. E und L werden nicht gebraucht.

**Gegenprobe:** Mit {F, I} dazu sind A, H und J entbehrlich. B, C, D, K und M sind nötig. Lässt man eine davon weg, bleiben 2818, 7263, 150, 12 und 11 Fünftupel. B ist doppelt gedeckt, durch G4 und durch (DS).

**Folgerung.** Die frühere Restmenge außerhalb des Filters (Schlupf-zwei-Gegenlesung §7.2: 28 Zusatzfünftupel; rest14-Gegenlesung §7.2: 21 unter einer Annahme) braucht keine weitere Behandlung: Alle diese Fünftupel fallen durch Filterbedingungen, die jetzt alle gelesen sind. Die Annahme in rest14-Gegenlesung §7.2 wird damit gegenstandslos.

## 3. Lücken und Reparaturvorschläge

**hergeleitet.** Eine Lücke, die die Kette kippt, habe ich nicht gefunden. Die folgenden Punkte betreffen Zuordnung und Lesestand.

1. **Falsche Zuordnung der ungelesenen Glieder.** Landkarte Strang 5 und `stand.yml` (`n4210-63`) nennen „(Vel) und Lemma 1“. Beide stehen in `chatgpt-grad-zwei.md` und gehen in die Kette nicht ein:
   - Der Astra-Bericht benutzt aus Grad zwei §§3 und 5 nur den Modellrahmen (Exact).
   - In der Kette tritt an diese Stelle die Brücke Länge 62 §3.1. Sie leitet (V), (N) und die kubische Injektivität aus (B4) der echten Zerlegung her.
   - Der Nachvollzug von Astra in Länge 62 §§3.2–3.3 zitiert weder Lemma 1 noch (Vel). Das zweite „Lemma 1“ im Umfeld, Lemma 1 aus Moonshot alle m (G10), ist gelesen.

   Ungelesen waren dagegen die Bedingungen E, F, G, I und L aus Länge 62 §2 (G8). **Reparatur:** In der Landkarte „(Vel) und Lemma 1 nicht gegengelesen“ ersetzen durch einen Verweis auf G8 und diese Datei (§4). Diese Änderung ist nicht Teil dieses Auftrags.
2. **„Alle drei Bedingungen gegengelesen“ ist nicht der ganze Filter.** Die drei Bedingungen der Antigravity-Lesungen sind J, M und K. Die Kette braucht zusätzlich B, C, D sowie F oder G und I (§2.6). B, C und D waren schon gelesen (G4, G6). F, G und I hatte nur ihr Autor gelesen. **Reparatur:** die Gegenlesung in §4. Weil sie von einem Claude-Modell stammt, schlage ich vor, die beiden kurzen Schlüsse §4.3 bis §4.5 bei Gelegenheit von einem Modell außerhalb von Claude lesen zu lassen. Sie umfassen zusammen weniger als eine Seite.
3. **Unabhängigkeit.** G15 bis G21 hat nur Opus gelesen, G5 bis G7 nur Fable, dazu G8 jetzt Opus. Das ist keine Lücke der Kette. Der offene Punkt der Landkarte, „Gegenlesung durch ein Nicht-Claude-Modell“, bleibt für diese Glieder bestehen.
4. **Kleinigkeiten ohne Wirkung.**
   - rest6 §0 nennt die Bedingungen 1 und 3 des Filters noch offen. Sie sind seit #1260 gelesen.
   - Länge 62 §1 nennt für die Nullterme eine ältere Quelle (§2.1 oben).
   - Länge 62 §2 Z. 46 schreibt „3 ≤ ρ“ ohne Beweis. Den Beweis hat die Beweisfassung §2.2, und die Kette braucht die Schranke nicht.

## 4. Gegenlesung der ungelesenen Glieder (G8)

### 4.1 Ausgangslage

**übernommen (Quelle: Beweisfassung §4.1, Moonshot alle m §4.1, gelesen von Fable).** Zerlege U = P ⊕ N_U und Q = I ⊕ Q′ und identifiziere I mit P über f₁. Dann gilt:
- f₁ = diag(1_P, 0) und f_i = (A_i B_i; C_i Z_i) für i = 2, 3, mit B_i: N_U → P und C_i: P → Q′.
- Weil der Rang höchstens ρ ist, gilt für jede Kombination g aus f₂ und f₃: Z_g = 0, C_g B_g = 0, C_g A_g B_g = 0 (MP), und C₂B₃ + C₃B₂ = 0 (MPmix).
- T_i = im B_i, R_i = im C_i, T = T₂ + T₃, K_C = ker C₂ ∩ ker C₃.

**hergeleitet (Nachrechnung der Identifikationen in Länge 62 Z. 50).**
- Wegen Z_i = 0 ist f_i(n) = (B_i n, 0) für n ∈ N_U, also δ = dim T.
- Modulo I ist f̄_i(p + n) = C_i p, also q = dim(R₂ + R₃) und t = rk(p ↦ (C₃p, −C₂p)) = ρ − dim K_C.
- M_* = ker f̄₂ ∩ ker f̄₃ = N_U ⊕ K_C.
- Weil der gemeinsame Kern der f_i null ist, ist (B₂, B₃): N_U → T₂ × T₃ injektiv.
- Aus C_iB_i = 0 folgt T_i ⊆ ker C_i, also dim R_i ≤ ρ − dim T_i.

### 4.2 δ ≤ 3 (Bedingung E, Länge 62 Z. 52–54)

**hergeleitet: trägt.**
- Die Defektbilanz 2ρ − δ − q = Σ_i(ρ − dim T_i − dim R_i) + dim(T₂ ∩ T₃) + dim(R₂ ∩ R₃) folgt aus δ = dim T₂ + dim T₃ − dim(T₂ ∩ T₃) und der entsprechenden Formel für q. Jeder Summand ist nichtnegativ, also l ≤ 3ρ − δ.
- Aus (S) und G4 folgt 3ρ + 2δ ≤ l + 12. Zusammen gibt das 3δ ≤ 12.
- Bei δ = 4 verschwinden alle Summanden: ker C_i = T_i, R₂ ∩ R₃ = 0 und T₂ ∩ T₃ = 0.
- Mit (MPmix) liegt C₂B₃ = −C₃B₂ in R₂ ∩ R₃ = 0. Also T₃ ⊆ ker C₂ = T₂ und T₂ ⊆ T₃, und wegen T₂ ∩ T₃ = 0 sind beide null. Das widerspricht δ = 4.

Für die Kette ist E nicht nötig (§2.6).

### 4.3 (B+), erste Ungleichung: q ≤ 2ρ − max(δ, j) (Bedingung F, Z. 56–58)

**hergeleitet: trägt.**
- q ≤ 2ρ − δ ist die Defektbilanz aus §4.2.
- Für q ≤ 2ρ − j: Wegen der Injektivität von N_U → T₂ × T₃ gilt j ≤ dim T₂ + dim T₃. Also q ≤ dim R₂ + dim R₃ ≤ (ρ − dim T₂) + (ρ − dim T₃) ≤ 2ρ − j.

In l = ρ + q übersetzt ist das l ≤ 3ρ − max(δ, j). Das ist genau die Schleifengrenze des Skripts.

### 4.4 (B+), zweite Ungleichung: t ≤ ρ − max(0, j − δ) (Bedingung G, Z. 58–60)

**hergeleitet: trägt.**
- Für v ∈ T₂ ∩ T₃ ist C₂v = 0, weil v ∈ T₂ ⊆ ker C₂, und C₃v = 0, weil v ∈ T₃. Also T₂ ∩ T₃ ⊆ K_C.
- dim(T₂ ∩ T₃) = dim T₂ + dim T₃ − δ ≥ j − δ.
- Daraus folgt t = ρ − dim K_C ≤ ρ − max(0, j − δ).

Der Zusatz in Z. 60, bei δ = 1 gelte T ⊆ K_C auch dann, wenn nur ein B_i nicht null ist, ist (Line) aus G7. Fable hat ihn in #1187 gelesen.

### 4.5 Bildgeradeninvarianz: δ = 1, s ≥ 2 ⇒ q ≤ 2ρ − 4 (Bedingung I, Z. 70)

**hergeleitet: trägt.** Schritt für Schritt:
1. Nach (Line) gilt T ⊆ K_C mit dim T = 1. Für jede Kombination g von f₂ und f₃ ist dann T ⊆ ker C_g, also rk C_g ≤ ρ − 1.
2. Angenommen q ≥ 2ρ − 3. Wegen q ≤ rk C₂ + rk C₃ hat eines der C_i den Rang ρ − 1.
3. „rk C_g = ρ − 1“ ist für g = λ₂f₂ + λ₃f₃ eine offene Bedingung in (λ₂, λ₃), und sie ist nicht leer, denn sie gilt für eines der f_i. „B_g ≠ 0“ ist ebenfalls offen und nicht leer, weil δ = 1 ein B_i ≠ 0 verlangt. Über dem unendlichen F gibt es daher zwei linear unabhängige g₂, g₃, die beide Bedingungen erfüllen.
4. Der Basiswechsel (x₂, x₃) → (x₂′, x₃′) bei festem x₁ ändert nichts an q, t, K_C, M_* und U_* = Σ_x G_x(D). Die Kopplung f_x G_w = f_w G_x gilt für alle x, w, denn sie ist bilinear.
5. Für g ∈ {g₂, g₃} folgt ker C_g = T, weil dim T = 1 und rk C_g = ρ − 1. Außerdem im B_g = T, weil im B_g ⊆ T und B_g ≠ 0. Aus C_g A_g B_g = 0 folgt A_g(T) ⊆ ker C_g = T.
6. Damit K_C = T und M_* = N_U ⊕ T. Für g ∈ {g₂, g₃} gilt f_g(N_U) = B_g(N_U) ⊆ T und f_g(T) = (A_g T, C_g T) = (A_g T, 0) ⊆ T. Also f_x(M_*) ⊆ f₁(T) = T für alle x, denn f₁(M_*) = T ebenfalls. Außerdem f₁^{−1}(T) = T ⊕ N_U = M_*.
7. G₁(D) ⊆ M_* gilt allgemein (aus f̄_i G₁ = 0). Für y ∈ D folgt f₁ G_x(y) = f_x G₁(y) ∈ f_x(M_*) ⊆ T, also G_x(y) ∈ M_* für jedes x. Damit U_* ⊆ M_*.
8. Also p_* ≤ dim M_* = j + 1 ≤ 2δ + 1 = 3. Das widerspricht p_* ≥ 5 bei s ≥ 2 (G9).

Der Schluss benutzt nur (MP), (MPmix), (Line), die Kopplung und (P5), und er braucht weder j = 2 noch eine Bedingung an die Charakteristik. Die einzige Generizität ist die nichtleere offene Bedingung in Schritt 3. Für s ∈ {0, 1} macht der Filter diese Bedingung nicht, und das ist richtig.

### 4.6 (C+), zweite Ungleichung: p ≤ 3(k − t) (Bedingung L, Z. 68)

**hergeleitet: trägt.**
- Für maximalrangiges x sei M_x = {u : f_w(u) ∈ im f_x für alle w}.
- Aus f_w G_x = f_x G_w folgt G_x(D) ⊆ M_x.
- dim M_x = k − t_x, und auf einer nichtleeren offenen Menge maximalrangiger Richtungen ist t_x = t.
- Drei Richtungen aus dieser Menge, die x₀ zu einer Basis ergänzen, geben U_* = Σ_{i=1}^{3} G_{x_i}(D), weil G_{x₀} = 0 und G linear in x ist. Also p ≤ p_* ≤ 3(k − t).

Für die Kette ist L nicht nötig (§2.6).

### 4.7 (Vel) und Lemma 1 aus `chatgpt-grad-zwei.md`

**hergeleitet.** Diese beiden habe ich nicht gegengelesen, denn sie sind keine Glieder der Kette (§3, Punkt 1).
- Lemma 1 (Grad zwei §2) schließt eine Veronese-Hebung mit festem Rahmen aus.
- (Vel) (§3.4) ist eine notwendige Bedingung an bewegte Punktklassen im Veronese-Modell.

Keines der Glieder G1 bis G22 benutzt eine der beiden Aussagen. Der Zweig D₀ ≠ 0 läuft über G11 und G12, und dort tritt an ihre Stelle der Nachvollzug von Astra mit (N) aus (B4).

## 5. Kontrollrechnung

Aufruf: `python3 -I kette.py`. Das Skript wiederholt das Originalskript aus Moonshot 4210 §5 wortgleich. Es baut das definitorische Universum aus §2.6 und schaltet die Bedingungen A bis M einzeln. Am Ende rechnet es die Buchführung 24 → 14 → 6 mit den Tests aus Schlupf zwei und rest14 nach (Fassung der Opus-Gegenlesungen) und vergleicht das Ergebnis mit der Tabelle in rest6.

```python
# Chain check R(<4,2,10>) >= 63: which conditions of the 238-filter are needed?
# Universe: integer tuples (rho,l,h,delta,s) with some integer t, under definitional facts only:
#   0<=s<=10, k=10-s, 0<=rho<=k, j=k-rho, 0<=delta<=2j, rho<=l<=12, 0<=h<=min(3k,3l), 0<=t<=min(k,rho).
from collections import Counter
from itertools import combinations

def pval(s): return 5 if s>=2 else 3 if s==1 else 0
def ok(rho,l,h,delta,s,t,on):
    k=10-s; j=k-rho; q=l-rho; p=pval(s)
    if 'A' in on and rho<3: return False                        # rho>=3 (Yang Lemma 14)
    if 'B' in on and h>l+6: return False                        # budget 3m+h<=l+3dimQ
    if 'C' in on and (h<2*rho+delta+t or q>2*t): return False   # (S_t), q<=2t
    if 'D' in on and j>2*delta: return False                    # (Zahl)
    if 'E' in on and delta>3: return False                      # delta<=3
    if 'F' in on and l>3*rho-max(delta,j): return False         # (B+), first
    if 'G' in on and t>rho-max(0,j-delta): return False         # (B+), second
    if 'H' in on and delta==1 and t>rho-1: return False         # (Line)
    if 'I' in on and delta==1 and s>=2 and q>2*rho-4: return False  # image line invariance
    if 'J' in on and k<5: return False                          # (K5)
    if 'K' in on and 2*q>3*t+k-p: return False                  # (C+) first with (P5)
    if 'L' in on and p>3*(k-t): return False                    # (C+) second
    if 'M' in on and h>4*k-10: return False                     # (HK) with D0=0
    return True

U=[(rho,l,h,d,s) for s in range(11) for rho in range(10-s+1) for d in range(min(2*(10-s-rho),12)+1)
   for l in range(rho,13) for h in range(min(3*(10-s),3*l)+1)]
CACHE={}
def surv(on):
    key=frozenset(on)
    if key not in CACHE:
        CACHE[key]={p for p in U if any(ok(*p,t,on) for t in range(min(10-p[4],p[0])+1))}
    return CACHE[key]
ALL=set('ABCDEFGHIJKLM'); F238=surv(ALL)

# original script of Moonshot 4210, section 5
P=[]
for rho in range(3,9):
 for delta in range(4):
  for k in range(5,11):
   s=10-k;j=k-rho;p=5 if s>=2 else 3 if s==1 else 0
   if not (delta<=2*j and j<=2*delta):continue
   for l in range(rho,min(12,3*rho-max(delta,j))+1):
    q=l-rho
    if delta==1 and s>=2 and q>2*rho-4:continue
    for h in range(2*rho+delta,min(l+6,3*k,4*k-10)+1):
     ts=[t for t in range(rho-max(0,j-delta)+1) if q<=2*t and h>=2*rho+delta+t and 2*q<=3*t+k-p and p<=3*(k-t) and (delta!=1 or t<=rho-1)]
     if ts:P.append((rho,l,h,delta,s))
print('filter in universe',len(F238),'original script',len(P),'same set',set(P)==F238)
print('slack',sorted(Counter(6+l-h for r,l,h,d,s in F238).items()))

def slack2_ok(p,g):   # Schlupf zwei: (PZ+) with eps<=2-gamma, (RH-X) at gamma=0 (as frei2.py)
  rho,l,h,delta,s=p
  if not any(q+e>=5 and 0<=l-q<=4*rho-20+4*e for e in range(3-g) for q in range(rho+1)): return False
  if g==0 and not any(30-l-E<3*(rho+E) for E in range(5)): return False
  return True
def slack2_open(p): return any(slack2_ok(p,g) for g in range(3))
def need(on):   # tuples outside the 238 that no filter-free later link excludes
    return sorted(p for p in surv(on)-F238
                  if 6+p[1]-p[2]<0 or 6+p[1]-p[2]>=3 or (6+p[1]-p[2]==2 and slack2_open(p)))

READ=set('ABCDHJKM'); UNREAD=set('EFGIL')
S=surv(READ)
print('read conditions only: survivors',len(S),'outside 238',len(S-F238),
      'by slack',sorted(Counter(6+l-h for r,l,h,d,s in S-F238).items()))
N=need(READ)
print('outside 238, not excluded by a later filter-free link:',len(N))
for p in N:
    kill=[c for c in sorted(UNREAD) if p not in surv(READ|{c})]
    print('  ',p,'slack',6+p[1]-p[2],'k',10-p[4],'j',10-p[4]-p[0],'q',p[1]-p[0],'excluded by',kill)
for n in range(6):
    sets=[c for c in combinations(sorted(UNREAD),n) if not need(READ|set(c))]
    if sets: print('smallest sets of unread conditions closing the chain:',sets); break
base=READ|{'F','I'}
print('with F and I, dropping one read condition leaves:',{c:len(need(base-{c})) for c in sorted(READ)})

# bookkeeping 24 -> 14 -> 6 and comparison with the rest6 table
def new_ok(p,g):
  rho,l=p[0],p[1]
  if not slack2_ok(p,g): return False
  if g==0 and rho in (4,5) and l>=6 and l>5*rho-16 and l>=3*rho-4: return False
  if g==1 and (rho,l)==(5,9): return False
  return True
P2=sorted(p for p in F238 if 6+p[1]-p[2]==2)
s14={p for p in P2 if slack2_open(p)}
s6={p:[g for g in range(3) if new_ok(p,g)] for p in P2}; s6={p:g for p,g in s6.items() if g}
print('slack 2:',len(P2),'-> Schlupf zwei',len(s14),'-> rest14',len(s6),sorted(s6.items()))
rest6=[(4,6,10,1,4),(4,7,11,1,4),(5,9,13,1,3),(5,10,14,1,3),(5,10,14,1,4),(6,12,16,1,2)]
print('rest6 table equals remaining list:',sorted(rest6)==sorted(s6))
```

Ausgabe:

```text
filter in universe 238 original script 238 same set True
slack [(0, 139), (1, 75), (2, 24)]
read conditions only: survivors 481 outside 238 243 by slack [(0, 121), (1, 72), (2, 37), (3, 13)]
outside 238, not excluded by a later filter-free link: 15
   (3, 6, 9, 1, 5) slack 3 k 5 j 2 q 3 excluded by ['I']
   (3, 7, 10, 2, 3) slack 3 k 7 j 4 q 4 excluded by ['F', 'G']
   (3, 8, 11, 2, 3) slack 3 k 7 j 4 q 5 excluded by ['F', 'G']
   (3, 8, 11, 2, 4) slack 3 k 6 j 3 q 5 excluded by ['F', 'G']
   (3, 9, 12, 3, 1) slack 3 k 9 j 6 q 6 excluded by ['F', 'G']
   (3, 9, 12, 3, 2) slack 3 k 8 j 5 q 6 excluded by ['F', 'G']
   (4, 9, 12, 1, 4) slack 3 k 6 j 2 q 5 excluded by ['I']
   (4, 10, 13, 2, 2) slack 3 k 8 j 4 q 6 excluded by ['F', 'G']
   (4, 11, 14, 2, 2) slack 3 k 8 j 4 q 7 excluded by ['F', 'G']
   (4, 11, 14, 2, 3) slack 3 k 7 j 3 q 7 excluded by ['F', 'G']
   (4, 12, 15, 3, 0) slack 3 k 10 j 6 q 8 excluded by ['F', 'G']
   (4, 12, 15, 3, 1) slack 3 k 9 j 5 q 8 excluded by ['F', 'G']
   (5, 12, 15, 1, 3) slack 3 k 7 j 2 q 7 excluded by ['I']
   (5, 12, 16, 1, 3) slack 2 k 7 j 2 q 7 excluded by ['I']
   (5, 12, 16, 2, 1) slack 2 k 9 j 4 q 7 excluded by ['F', 'G']
smallest sets of unread conditions closing the chain: [('F', 'I'), ('G', 'I')]
with F and I, dropping one read condition leaves: {'A': 0, 'B': 2818, 'C': 7263, 'D': 150, 'H': 0, 'J': 0, 'K': 12, 'M': 11}
slack 2: 24 -> Schlupf zwei 14 -> rest14 6 [((4, 6, 10, 1, 4), [0]), ((4, 7, 11, 1, 4), [0]), ((5, 9, 13, 1, 3), [0]), ((5, 10, 14, 1, 3), [0]), ((5, 10, 14, 1, 4), [0]), ((6, 12, 16, 1, 2), [0, 1])]
rest6 table equals remaining list: True
```

**hergeleitet.** Gegenprobe: Ich habe die Schranken t ≤ ρ und h ≤ 3l aus dem Universum entfernt, einzeln und zusammen. Mit beiden zusammen entfernt bleiben bei nur gelesenen Bedingungen 47 Fünftupel offen, einige davon mit Schlupf 4. Die kleinsten schließenden Mengen sind aber wieder {F, I} und {G, I}, und mit {F, I} sind wieder A, H und J entbehrlich. Die Folgerungen in §2.6 hängen also nicht an diesen beiden Grenzen.

**offen.** Die Rechnung zählt Fünftupel. Sie prüft keine Zerlegung. Die Tests für Schlupf zwei sind die Zahlentests der Gegenlesungen, nicht deren Beweise.

## 6. Was diese Lesung nicht leistet

**offen.**
- rest6 (G22) habe ich nur an seinen Schnittstellen gelesen. Seine Gegenlesung ist getrennt beauftragt.
- Die Glieder mit Leser habe ich nicht erneut hergeleitet. Gegengelesen habe ich nur G8.
- Lean habe ich nicht gebaut. G1 übernehme ich als Satztext aus `N4Large.lean` und aus den Aussagen-Abgleichen.
- Eine Aussage über den Status von R(⟨4,2,10⟩) ≥ 63 trifft diese Datei nicht. Den Status setzt Justus.
