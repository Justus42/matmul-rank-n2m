Außerhalb der Stufen, ungeprüft, kein Status.

# Vorsortierung ⟨4,2,6⟩ und ⟨4,2,7⟩ für einen Astra-Angriff (Opus)

Dieser Bericht enthält keine neuen Beweise. Er sortiert die Restlisten der Länge 6m + 2 bei m = 6 (Länge 38) und m = 7 (Länge 44) mit den Werkzeugen, die für m = 8 und m = 9 entstanden sind. Wo ich einen naheliegenden Ausschluss selbst ausrechne, steht **hergeleitet** daran. Alle Zahlen stammen aus dem Programm in `erkundung/n2n/opus-vorsortierung-4m-m6-m7/`.

## 0. Zahlen

**hergeleitet (Programm, §3).** Grundlage ist die Restliste aus `opus-restlisten-4m-klein.md`: alle Profile, die dort nicht als „Z“ gefallen sind. Gezählt wird je Zustand (Δ, γ, ε) nach dem Konstantentest FR/SV aus dem alten Programm. Ein Zustand mit Δ = 1 fällt nur, wenn jeder Unterzweig (q, t, dim S) fällt.

| | m = 6 | m = 7 |
|---|---:|---:|
| Profile der Restliste | 66 | 56 |
| Zustände der Restliste | 183 | 127 |
| fallen durch wörtlich geltende Zahlentests (Pass 1) | 41 Zustände, 12 Profile ganz | 40 Zustände, 16 Profile ganz |
| fallen zusätzlich durch angepasste oder hier hergeleitete Tests (Pass 2) | 17 Zustände, 7 Profile ganz | 2 Zustände, 2 Profile ganz |
| offen nach beiden Pässen | 125 Zustände, 47 Profile | 85 Zustände, 38 Profile |
| davon Klasse (a): ein vorhandenes Argument überträgt sich voraussichtlich | 27 | 27 |
| davon Klasse (b): gemeinsame Hürde mit m = 8/9, ein Astra-Lemma greift voraussichtlich | 2 | 8 |
| davon Klasse (c): ein Werkzeug fehlt | 96 | 50 |

Ohne Pass 2 lauten die Klassen bei m = 6: 142 offen, davon (a) 27, (b) 2, (c) 96, und 17 Zustände, die erst Pass 2 entfernt. Bei m = 7: 87 offen, davon (a) 27, (b) 8, (c) 50 und 2 aus Pass 2.

**Einschränkung.** Die Klassen (a), (b) und (c) sind meine Einschätzung. Das Programm schreibt sie nur fest, damit jeder Zustand genau ein Etikett bekommt (§3.3). Die Kalibrierung an m = 8 und m = 9 (§3.4) zeigt: Das Programm ist gröber als die dortigen Berichte. Es lässt bei m = 8 noch 15 und bei m = 9 noch 12 Zustände in (c), die die Berichte mit Strukturargumenten schließen. Die Zahl in (c) ist daher eine Obergrenze dessen, was wirklich neu ist.

## 1. Lesestand und Eingänge

**übernommen (Git).** Der Auftrag `erkundung/n2n/auftrag-opus-vorsortierung-4m-m6-m7.md` wurde in `ed4ea35df0f18a38caf7ecc78526420e59b0ccb9` angelegt. Erster Commit auf der ersten Elternlinie von `main`, der ihn enthält, ist `4f88fbbeb4ff76bca746961d2c5fb200b147667e` (Merge #1339). Der Arbeitszweig geht von diesem Commit ab.

**übernommen (gelesen).** `CLAUDE.md` (Regeln 3, 5–7, 9, 11, 15); `versuche/V-R4M-astra-rueckkehr.md`, `V-R4M-runde2-scheibe.md`, `V-R4M-runde3-eigenwert.md`, `V-R4M8-konstant-nr2.md`, `V-R4M8-rho6-runde3.md`, `V-R4M9-schlupf-eins-rho7.md`. Die Berichte `chatgpt-4m-paket-a8-1.md` bis `-a8-4.md` und `-a9-1.md` bis `-a9-4.md` habe ich in den genannten Abschnitten gelesen, die übrigen ganz. Weiter gelesen: `opus-rest-4m-m9.md`, `opus-rest-4m-runde2.md`, `opus-rest-4m-runde3.md` (§§0–3), `antigravity-rest-4m-m8.md` (§§0–3), `antigravity-rest-4m-m8-konstant.md` (§§0–1), `antigravity-rest-4m-m8-rho6.md` (§§0–1), `codex-astra-rest-4m.md` und `chatgpt-4210-schlupf-eins.md` §2.1. Von den Gegenlesungen habe ich jeweils §0 gelesen: m = 8, m = 9, Antigravity-Rest, Opus-Rest, Astra und Neon. Mein eigener Bericht `opus-restlisten-4m-klein.md` und sein Programm sind der Ausgangspunkt.

**übernommen (Notation).** Wie in `opus-restlisten-4m-klein.md`: Profil (ρ, l, h, δ, s), j = m − s − ρ, υ = l + 6 − h, Zustände (Δ, γ, ε), t aus (ZB). Bei Δ = 1 ist q der Scheibenrang mit max(⌈m/2⌉, l + 2m − 4ρ) ≤ q ≤ min(ρ, l). Dazu g = l − q, dim J₀ = 2q − m, e = dim R⁺ − dim R_z und ρ⁺ der Hüllenpaarrang.

## 2. Werkzeugtabelle in m-allgemeiner Form

Spalten „m = 6“, „m = 7“: **W** gilt wörtlich (m ist nur Parameter), **A** gilt mit der genannten Anpassung, **–** gilt nicht. „Programm“ nennt das Kürzel im Programm. Steht dort „Struktur“, hat das Werkzeug keinen reinen Zahlentest und dient nur der Klasseneinteilung in §4.

### 2.1 Konstanter Zustand (Δ = 0)

| Werkzeug (Quelle) | m-allgemeine Aussage | Voraussetzungen | m = 6 | m = 7 | Programm |
|---|---|---|---|---|---|
| FR (4210 Schlupf eins §2.1) | 4s ≤ m; allgemeiner 4·dim C ≤ m für jeden konstanten Teilraum C ⊆ D(v) mit konstanter Rückkehr | R_z konstant bzw. Rückkehr auf C konstant | W | W | alt (restlisten) |
| SV und STR (ebd., n′ = 4) | 3m − l < 3d ≤ 3(ρ − δ), d = Wurzelspan | Δ = 0, dim ℒ > 0 | W | W | STR (Striktheit neu im Programm) |
| WS2/WS3, Wurzel-Starrheit (A9-1 §3.2) | d ≥ 3(m − ρ) + [j > 0]; zusammen 4ρ ≥ 3m + δ + [j > 0] | Δ = 0 | W | W | WS |
| Q10/Q20 (A8-1, A9-1 §4.1) | 10s ≤ m + l (Sym²X ⊗ D ↪ P̄) | Δ = 0, s ≥ 1 | W, ohne Wirkung (s ≤ 1, m + l ≥ 11) | W, ohne Wirkung | Q10/Q20 |
| volle Kommutation C40 (A9-1 §4.2) | Randfall m + l = 20 verlangt h ≥ 18 | m = 4s + 1, s = 2, m + l = 20 | – | – | – |
| Zeilenzählung ROW (A8-1) | λ ≥ 0 | Δ = 0 | W, ohne Wirkung | W, ohne Wirkung | – |
| Eigenwerttechnik, kommutierende Sterne (antigravity-konstant, Nr. 1) | X*⊗β ⊆ R, [A₂, A₃] = 0, Quadrikausfüllung | Δ = 0, s = 1, δ = 0, ρ = m − 1, l − ρ = 2t | A (Zahlen der Ausfüllung neu) | A | Struktur, K1-eq |
| WZ (runde3) | Zähllemma auf der Hülle | wie oben | – (gescheitert, V-R4M-runde3) | – | – |
| Astra §4.1, Zähllemma | dim P_{v,x} = 0 ⇒ g ≤ d; dim P_{v,x} ≤ 1 ⇒ g ≤ 2d | konstantes P, Wurzeln p_i ⊗ d_i ∈ P | W | W | AZ (Pass 2, §3.2) |
| Astra §5, generische Faser | feste Gerade oder lineares T: X* → Y*, dann Zähllemma | Δ = 0, s = 1, Q10 (Y_* ≅ X), dim R_{v,x} = l − ρ = 2t − 1, Hyperebene in U ⊗ K_U | A (Zahlen g, d neu) | A | Struktur, K1-hyp |

### 2.2 Scheibenzustand (Δ = 1)

| Werkzeug (Quelle) | m-allgemeine Aussage | Voraussetzungen | m = 6 | m = 7 | Programm |
|---|---|---|---|---|---|
| NV, Nullverlust, FR-konstant (A9-2 §3) | m − q ≥ s; bei m − q = s ist D(v) konstant, also 4s ≤ m | CS-Z, ε = 0 | W | W | NV, ZL |
| VZ (A9-2 §3) | q = ρ ⇒ B_z ⊆ J₀, D(v) konstant ⇒ 4s ≤ m; G_z ⊆ S_Z ⊗ J₀ | q = ρ | W | W | VZ |
| CT (opus-rest-4m-m9 §2.3) | e ≤ dim 𝔊 − g; q = ρ: dim 𝔊 = 2(2q − m) | G_z in konstantem 𝔊 | W | W | CT |
| e-Schranken (A8-2 §5, runde3 §3) | γ = 0: e ≤ 2; γ = 1 und dim S = 2: e ≤ 1; e ≥ 1 | Δ ≥ 1 | W | W | CT |
| HH, Teile 1–2 (A8-2 §5.1, HH9) | ρ ≤ ρ⁺ ≤ ρ + e, ρ⁺ ≥ ⌈3m/4⌉ (aus (m − d) + 3(m − ρ⁺) ≤ m) | Hülle, SN | W, Schranke 5 | W, Schranke 6 | HH |
| HH9 Teil 3 (konstanter Zweikern bei ρ⁺ = Schranke) | Gleichheit erzwingt d ∈ {ρ⁺ − 1, ρ⁺} | 4ρ⁺ − 3m ≤ 1 | – (ρ⁺ = 5 erlaubt d = 3, 4, 5) | – (ρ⁺ = 6 erlaubt d = 3 bis 6) | – |
| Q20-hull (A9-2 §5.3, A8-2) | Q auf der Hülle | s = 2 bzw. 4ρ⁺ = 3m | –, kein Gleichheitsfall | – | – |
| GL (opus-rest-4m-m9 §3) | ρ⁺ = ρ + e ⇒ dim G^c ≥ l − ρ; bei q = ρ also ρ⁺ ≤ ρ + e − 1 | konstante Zweierscheibe, Gr(2,4) | W | W | HH (bei q = ρ) |
| QZ (A8-2) | m + q ≥ 14 bei q = ρ, s ≥ 2 | s ≥ 2 | W, ohne Wirkung | W, ohne Wirkung | – |
| Schärfeersatz (A9-2 §4.3) | γ = 0, m − q − s = 1, g − 1 > 2(2q − m), 4s > m ⇒ Widerspruch | γ = 0 | W | W | S43 |
| Träger, RP, EXT (alte Schlupf-eins-Werkzeuge) | ⌈g/2⌉ ≤ 2(m − q − s) + 2q − m, mit Randfall | dim S = 2, q < ρ, 4s > m | W | W | SUP, RP-B |
| Rang-eins-VAR (A8-2 §6.1) | b_* ≤ 2 gegen ⌈g/2⌉; g = 4 erzwingt konstantes R_z | 2q = m, ρ − q = 1 | A (nur q = 3, ρ = 4) | – (2q ≠ m) | VAR1 (Pass 2) |
| Ankertransport TR (A9-2 §5.2, antigravity Lemma 2) | konstantes C ⊆ D(x₀), dim C = 2 | j = 0, Paarrang ρ an einem Anker | A: dim C = 2 verletzt schon FR (8 > m), Transport selbst unverändert | A, ebenso | – |
| KZ (opus-rest-4m-m9 §4) | Kommutation auf konstantem Zweikern | l ∈ {10, 11}, m = 9 | – | – | – |
| AG9 (opus-rest-4m-m9) | Fallreduktion q = 5 | m = 9, ρ = 7 | – | – | – |
| SPEC-t (antigravity Lemma 1) | dim(R ∩ W ⊗ K) ≥ l − ρ; Zahlenteil = (ZB) | keine | W | W | Struktur, D1-a |
| SJ (runde2 §3) | l − ρ = 2t ⇒ t ≤ 2q − m; bei t = 2q − m gilt X*⊗J₀ ⊆ R^c, also 2t ≤ dim G^c | Gleichheit l − ρ = 2t | W | W | SJ, SJ= |
| PR (runde2) | X*⊗J ⊆ R_z ⇒ 2 dim J ≤ l − ρ | – | W | W | Eingang von SJ |
| Astra §2.1, bewegte Zusatzzeile | dim ker E ≤ 2 auf dem konstanten Dreiraum | γ = 0, s = 2, dim T = 3 | A: T = N_v hat Dimension m − q = 3 bei q = m − 3 | A | Struktur, S2-g0 |
| Astra §4.2 | 3d ≥ g und Zähllemma gegen g | X*⊗J₀ ⊆ R^c, l − ρ = 2t = 2(2q − m) | A (Zahlen g, d neu) | A | Struktur, D1-b |
| antigravity m8, Zweig γ = 1 (Nr. 5–7) | γ = 1 fällt | j = 0, s = 2 | A | A | Struktur, S2-g1 |

**hergeleitet.** In SJ= verwende ich 2t ≤ g − [γ = 0]. Das ist schwächer als möglich, denn bei Δ ≥ 1 gilt stets dim G^c ≤ g − 1, sonst wäre R_z konstant. Die stärkere Form habe ich nicht eingesetzt.

### 2.3 Zustände mit Δ ≥ 2 und Profilebene

| Werkzeug (Quelle) | m-allgemeine Aussage | Voraussetzungen | m = 6 | m = 7 | Programm |
|---|---|---|---|---|---|
| BR2, Rang-eins-Büschel (A8-4 §4, A9-4 §5) | l − ρ ≤ 2(ρ − 2) | δ = 2, j = 2; ohne Sättigung, jedes Δ | W | W | BR2 |
| Bildebene mit Rangblock 1, 2 (A8-4 §3, A9-4 §§3–4) | SN-Widerspruch an der invarianten Ebene | Δ = υ = 2, δ = 2, j ≥ 3, l = 3ρ − 4, h = 3ρ | W | W | alt (Muster E) |
| Teilkern RK7/RK+ (A9-4 §6.3, A8-4 §5) | a = s − (2t − (l − ρ)) ≥ 2 ⇒ m − t ≥ a + 5 | P7 und P-sub, m-frei über QS/I1; jedes Δ | W | W | RK |
| Kette mit K7, κ = 0 mit P5, SL-Ebene (4211–4214) | wie im alten Programm | Sättigung, P5 verlangt s ≥ 2 | W | W | alt (Muster K, K0, SL) |
| Kurzkettenbarriere (A8-3 §6.2) | Kettenende ohne K7 | dim E₁ = 5, E₂ = 3 | – | – | – |
| CS bei η = 1 (A8-3 §6.1) | wie Δ = 1 | η = 1 | W | W | in Δ = 1 enthalten |
| Lemma 2 bei Δ ≥ 3 | – | – | fehlt | fehlt | – |

## 3. Programm, Aufruf und Ausgabe

### 3.1 Dateien

- `opus-vorsortierung-4m-m6-m7/vorsortierung.py`. Es liest `opus-restlisten-4m-klein-programme/restlisten.py` und darüber `opus-gegenlesung-familie-4m-programme/zaehlung.py`, beide nur lesend.
- `opus-vorsortierung-4m-m6-m7/ausgabe.txt`: m = 6 und m = 7, je Profil und Zustand, mit Klassenetikett und Gruppenliste am Ende.
- `opus-vorsortierung-4m-m6-m7/kalibrierung-m8-m9.txt`: dasselbe für m = 8 und m = 9, nur zum Vergleich.

Aufruf im Ordner `erkundung/n2n/opus-vorsortierung-4m-m6-m7/`:

```bash
python3 -I vorsortierung.py > ausgabe.txt
```

```bash
python3 -I vorsortierung.py 8 9 > kalibrierung-m8-m9.txt
```

Laufzeit unter einer Sekunde. Ein Rechenblock, weit unter 30 Minuten.

### 3.2 Was Pass 1 und Pass 2 prüfen

**Pass 1 (wörtlich).** Zuerst Profilebene: BR2 und RK, wobei RK alle t streicht, die den Test nicht bestehen. Bei Δ = 0: STR, WS, Q10/Q20. Bei Δ = 1, für jedes γ aus dem Zustand, jedes q, jedes verbleibende t und dim S ∈ {2, ≤ 1}: NV, ZL, VZ, CT, HH mit GL, S43, SJ, SJ= und für dim S = 2 auch SUP und RP-B. Δ ≥ 2 hat außer der Profilebene keinen neuen Zahlentest. Die alten Sättigungsmuster dienen nur der Klasseneinteilung.

**Pass 2.** Wie Pass 1, dazu VAR1 (Rang-eins-VAR, angepasst) und AZ.

**hergeleitet (AZ).** Sei R_z konstant. Dann ist das Zähllemma aus Astra §4.1 wörtlich anwendbar mit P = R_z und H = Y. Die Wurzeln p_t ⊗ d_t ∈ R aus ROOT liegen auf den Pencilebenen L_t = ⟨A_t, C_t⟩ mit p_t(v) = 0. Die Klassen C_t ⊗ d_t spannen ℒ* auf (4210 Schlupf eins §2.1), also gilt g = dim ℒ = 3m − l. Nach SN ist dim R_v = l, und dim R_{v,x} = l − ρ. Mit SV, d ≤ ρ − δ, folgt:

- l − ρ = 0 ⇒ 3m − l ≤ d ≤ ρ − δ,
- l − ρ = 1 ⇒ 3m − l ≤ 2d ≤ 2(ρ − δ).

Bei m = 6 fallen damit (5,5,10,0,1), (5,5,11,0,1) und (6,6,12,0,0) über l − ρ = 0, dazu (5,6,11,0,1) und (5,6,12,0,1) über l − ρ = 1. Bei m = 7 fallen (6,6,12,0,1) über l − ρ = 0 und (6,7,13,0,1) über l − ρ = 1. Sonst gibt es keine Wirkung, auch nicht bei m = 8 und 9.

**Prüfbedarf.** Diesen Schritt hat noch niemand gegengelesen. Zu prüfen ist besonders die Gleichung g = 3m − l für die Klassen modulo R und die Zuordnung der Wurzelpunkte zu festen Ebenen.

### 3.3 Klasseneinteilung im Programm

Die Funktion `presort` vergibt die Etiketten aus §4. Die Regeln:

- **Δ = 0:** Für s = 1, δ = 0, ρ = m − 1 zählen die Lücken 2t − (l − ρ) über alle t. Lücke {0} mit l − ρ ≥ 2 gibt (a) „K1-eq“, Lücken in {0, 1} geben (b) „K1-hyp“, sonst (c) „K1-wide“. Bei s = 0 gilt (c) „K0“.
- **Δ = 1:** Bei j = 0, s = 2 gibt γ = 1 die Klasse (a), γ = 0 die Klasse (b). Sonst bekommt jeder überlebende Zweig (q, t) ein Etikett:
  - (a), wenn l − ρ = 2t, t = 1 und q = ρ (SPEC-t wie antigravity Nr. 3);
  - (b), wenn l − ρ = 2t = 2(2q − m) mit t ≥ 1 (Lage von Astra §4.2);
  - sonst (c).

  Der Zustand erhält das schlechteste Etikett seiner Zweige. Die Zweige stehen in `ausgabe.txt`.
- **Δ = 2:** Bei υ = 2 werden die alten Sättigungsmuster (KL, SL, Bildebene) auf den Zustand angewandt. Passt eines, gilt (a), sonst (c). Bei υ ≥ 3 gilt (c) „UNSAT2“.
- **Δ ≥ 3:** immer (c).

### 3.4 Kalibrierung an m = 8 und m = 9

**hergeleitet (Vergleich mit den Berichten).** Kein Zahlentest des Programms widerspricht einer Aussage der m = 8/9-Berichte.

- m = 9, (6,11,16,1,s), q = 6: Das Programm streicht den Zweig über CT, HH und GL. Der Bericht `opus-rest-4m-m9.md` streicht ihn über HH9 Teil 3; im Nachbarfall nutzt er denselben GL-Schluss.
- m = 9, (7,11,16,0,2), q = 5: Hier streicht das Programm über SJ, der Bericht über AG9.
- m = 8, (6,8,13,0,2), q = 4: SJ streicht wie in runde2 §4.
- Die Q20-Ausschlüsse aus A8-1 erscheinen bei m = 8 wieder.

Umgekehrt lässt das Programm vieles offen, was die Berichte strukturell schließen. Bei m = 8 sind das 15 Zustände in (c): (6,10,15,1,s) wegen des Zweigs q = 6, (5,8,13,1,s), die Scheibenzustände von (5,5,10,0,3), (5,6,11,0,3) und (5,7,12,0,3), die Antigravity über den Ankertransport schließt, und die drei Δ = 2-Zustände von (5,9,13,1,1). Bei m = 9 sind es 12, darunter (7,11,16,0,2) und (7,11,17,0,2) bei Δ = 0, die über C40 fallen (nur bei m = 4s + 1).

## 4. Restliste

### 4.1 Gefallene Zustände

**hergeleitet (Pass 1, wörtlich), m = 6, 41 Zustände:**

| Test | Profile bzw. Zustände |
|---|---|
| BR2 (ganzes Profil) | (3,6,10,2,1), (3,7,10,2,1), (3,7,11,2,1) |
| CT, Δ = 1 beide γ | (3,3,7,1,1), (3,3,8,1,1), (3,3,8,2,0), (3,3,8,2,1), (4,8,11,1,0), (4,8,11,1,1), (4,8,12,1,0), (4,8,12,1,1), (4,8,12,2,0), (4,8,12,2,1), (4,8,13,1,1), (4,8,13,2,0), (4,8,13,2,1), (4,8,13,3,0) |
| VZ, Δ = 1 beide γ | (3,3,8,1,2) |
| S43 (mit ZL), Δ = 1, γ = 0 | (4,5,9,0,2), (4,5,10,0,2), (4,6,10,0,2) |
| STR, Δ = 0 | (5,6,12,1,0) |

Ganz fallen damit (3,3,8,1,1), (3,3,8,1,2), (3,3,8,2,0), (3,3,8,2,1), (4,8,13,1,1), (4,8,13,2,0), (4,8,13,2,1) und (4,8,13,3,0). Bei diesen acht passte im alten Bericht nur ein Muster (M:S1); jetzt fallen sie durch Zahlentests. Neu fallen außerdem (3,6,10,2,1), (3,7,10,2,1), (3,7,11,2,1) und (5,6,12,1,0).

**hergeleitet (Pass 1, wörtlich), m = 7, 40 Zustände:**

| Test | Profile bzw. Zustände |
|---|---|
| BR2 (ganzes Profil) | (3,6,10,2,2), (3,7,11,2,2), (4,9,13,2,1) |
| RK (ganzes Profil) | (3,4,8,1,3), (4,5,9,0,3) |
| ZL | (4,4,9,0,3) |
| VZ | (4,4,9,1,2), (4,5,10,1,2), (4,6,11,1,2) |
| HH | (4,4,9,1,1), (4,5,10,1,1) |
| CT | (4,6,10,1,1), (4,6,11,1,1), (4,6,11,2,0), (4,6,11,2,1) |
| S43 (mit ZL), γ = 0 | (5,8,12,0,2), (5,8,13,0,2), (5,9,13,0,2) |
| STR, Δ = 0 | (5,9,13,1,0), (5,9,13,1,1), (5,9,14,1,0), (5,9,14,1,1), (5,9,15,1,0), (5,9,15,1,1) |

Ganz fallen 16 Profile. Es sind die fünf mit BR2 oder RK, (4,4,9,0,3), (4,4,9,1,1), (4,4,9,1,2), (4,5,10,1,1), (4,5,10,1,2), (4,6,11,1,1), (4,6,11,1,2), (4,6,11,2,0), (4,6,11,2,1), (5,9,15,1,0) und (5,9,15,1,1).

**Pass 2.**

- m = 6, VAR1 zusammen mit HH, angepasst: der Zustand Δ = 1 von (4,7,11,1,s), (4,7,12,1,s) und (4,7,12,2,s), je für s = 0, 1, zusammen zwölf Zustände.
- m = 6, AZ, hergeleitet: der konstante Zustand von (5,5,10,0,1), (5,5,11,0,1), (6,6,12,0,0), (5,6,11,0,1) und (5,6,12,0,1).
- m = 7, AZ, hergeleitet: der konstante Zustand von (6,6,12,0,1) und (6,7,13,0,1).

### 4.2 Klasse (a): ein vorhandenes Argument überträgt sich voraussichtlich

| Gruppe | Argument | m = 6 | m = 7 |
|---|---|---|---|
| SAT2 | alte Sättigungsmuster (Kette mit K7, KL mit κ = 0 und P5, SL-Ebene, Bildebene), Δ = υ = 2 | (3,3,7,1,1), (3,4,8,1,1), (3,4,8,1,2), (3,5,9,1,2), (3,5,9,2,0), (4,7,11,1,0): 14 Zustände | (3,3,7,1,2), (3,4,8,1,2), (3,5,9,1,2), (3,5,9,1,3), (3,5,9,2,0), (3,5,9,2,1), (4,7,11,1,1), (4,7,11,1,2), (4,8,12,1,2), (4,8,12,2,0): 20 Zustände |
| S2-g1 | antigravity m8 Nr. 5–7, Zweig γ = 1 (j = 0, s = 2) | Δ = 1, γ = 1 von (4,4,9,0,2), (4,5,9,0,2), (4,5,10,0,2), (4,6,10,0,2) | Δ = 1, γ = 1 von (5,5,10,0,2), (5,6,11,0,2), (5,7,12,0,2), (5,8,12,0,2), (5,8,13,0,2), (5,9,13,0,2) |
| D1-a | SPEC-t bei t = 1, q = ρ, g = 2t (antigravity m8 Nr. 3) | Δ = 1 von (4,6,10,1,s), (4,6,11,2,s), s = 0, 1: 8 Zustände | – |
| K1-eq | Eigenwerttechnik (antigravity-konstant Nr. 1), l − ρ = 2t = 2 | (5,7,11,0,1), Δ = 0 | (6,8,13,0,1), Δ = 0 (genaues Gegenstück zu (7,9,15,0,1) bei m = 8) |

Benannte Anpassungen:

- SAT2: Die Muster sind in `opus-restlisten-4m-klein.md` §3 schon m-allgemein ausgewertet. Die Zahlen stehen in `ausgabe.txt`.
- D1-a: Antigravity nutzt für den Zweig γ = 1 die Voraussetzung dim S = 2 (RP). Der Zweig dim S ≤ 1 ist dort aus A8-2 übernommen. Er muss bei m = 6 neu nachgesehen werden.
- K1-eq: Die Zahlen der Quadrikausfüllung sind neu auszurechnen.

### 4.3 Klasse (b): gemeinsame Hürde mit m = 8/9, ein Astra-Lemma greift voraussichtlich

| Gruppe | Astra-Lemma | m = 6 | m = 7 |
|---|---|---|---|
| S2-g0 | §2.1 bewegte Zusatzzeile, dim T = m − q = 3 | Δ = 1, γ = 0 von (4,4,9,0,2), Zweig q = 3 | Δ = 1, γ = 0 von (5,5,10,0,2), (5,6,11,0,2), (5,7,12,0,2), Zweig q = 4 |
| D1-b | §4.2, X*⊗J₀ ⊆ R^c, l − ρ = 2t = 2(2q − m) | – | Δ = 1 von (5,7,12,1,s), s = 0, 1. Zweig q = 4, t = 1 ist (b); Zweig q = 5 ist (a) über SPEC-t |
| K1-hyp | §5, generische Faser, l − ρ = 2t − 1 | (5,8,12,0,1), Δ = 0 | (6,9,14,0,1), Δ = 0 (Gegenstück zu (7,10,16,0,1)) |

In allen drei Gruppen passen die lokalen Kenngrößen: dim T = 3; dim R_{v,x} = l − ρ = 3 mit t = 2; dim J₀ = t. Neu auszurechnen sind die globalen Zählungen: g aus B4 gegen d und 2d, und die Dimension von P_v.

### 4.4 Klasse (c): ein Werkzeug fehlt

Die vollständigen Zustandslisten stehen am Ende von `ausgabe.txt`. Die Gruppen:

**K0: konstant mit s = 0.**

- m = 6: (5,7,12,1,0), (5,7,13,1,0), (5,8,13,1,0), (5,8,14,1,0), (6,7,13,0,0), (6,8,13,0,0), (6,8,14,0,0).
- m = 7: (6,8,14,1,0), (6,9,15,1,0), (7,9,15,0,0).

Was fehlt: Bei s = 0 gibt es keinen Rückkehrkern, also weder Q10 noch FR noch die Identifikation Y_* ≅ X aus Astra §5. Wurzel-Starrheit und STR lassen ein Intervall für d offen, und AZ greift nur bei l − ρ ≤ 1. Bei m = 8 und 9 gibt es dazu kein Gegenstück: Dort verbieten (ZB) und WS diese Lagen schon durch Zählen. Gebraucht wird ein Zähl- oder Faserargument für R_{v,x} der Dimension l − ρ ≥ 2 ohne Q10.

**K1-wide: konstant mit s = 1, ρ = m − 1, δ = 0 und einer Lücke 2t − (l − ρ) ≥ 2 bei einem zulässigen t.**

- m = 6: (5,7,12,0,1), (5,7,13,0,1), (5,8,13,0,1), (5,8,14,0,1).
- m = 7: (6,8,14,0,1), (6,9,15,0,1).

Was fehlt: G = R_{v,x} ist keine Hyperebene in U ⊗ K_U mehr. Damit fällt der Schritt „für jedes p ∈ U ein p ⊗ b in G“ aus Astra §5 weg, und die generische Faser kann leer sein. Bei den Profilen mit zwei t-Werten ist der kleinere t-Wert von Typ (a) oder (b), nur der größere ist offen. Das betrifft (5,7,12,0,1) mit t ∈ {1, 2}, (5,7,13,0,1) mit t ∈ {1, 2, 3} und die übrigen entsprechend.

**S1: Δ = 1 mit δ = 0, s ≤ 1, ρ ≥ ⌈3m/4⌉.**

- m = 6: (5,5,10,0,1), (5,6,11,0,1), (5,7,11,0,1), (5,7,12,0,1), (5,8,12,0,1), (5,8,13,0,1), (6,8,13,0,0).
- m = 7: (6,8,13,0,1), (6,9,14,0,1).

Was fehlt: HH gibt nichts, denn ρ erfüllt die Hüllenschranke schon. VZ und FR-konstant geben bei 4s ≤ m nichts. CT erlaubt e ≥ 1 (Beispiel: m = 6, ρ = 5, q = 5, dim J₀ = 4). Einzelne Zweige sind von Typ (a) oder (b), etwa q = ρ mit t = 1. Ein Gegenstück bei m = 8/9 gibt es nicht, weil dort ρ = m − 1 mit υ = 1 nicht vorkommt. Gebraucht wird eine Hüllenfassung der Faser- und Zählargumente aus Astra §§4–5 für nicht konstantes R_z mit kleinem e.

**D1-c: Δ = 1 mit δ ≥ 1, s ≤ 1, wo ein Zweig (q, t) weder unter SPEC-t noch unter X*⊗J₀ fällt.**

- m = 6: (4,4,9,1,s), (4,5,10,1,s), (4,6,11,1,s), (5,7,12,1,0), (5,8,13,1,0), je beide γ; 16 Zustände.
- m = 7: (5,8,13,1,s), (5,9,13,1,s), (5,9,14,1,s), (5,9,14,2,s), je beide γ; 16 Zustände.

Die Zweige im Einzelnen:

- (5,9,13,1,s) und (5,9,14,·,s) bei m = 7: Zweig q = 5, t = 2 mit 2q − m = 3 ≠ t. Das ist das genaue Gegenstück zu (6,10,15,1,s), q = 6 bei m = 8. Dort hat Antigravity den Zweig strukturell ausgeschlossen (`antigravity-rest-4m-m8.md`, Nr. 8–9). Dieser Teil ist vermutlich (a), muss aber nachgelesen werden; ich habe dieses Argument nicht vollständig gelesen.
- (5,8,13,1,s) bei m = 7 und (4,·,·,1,s) bei m = 6: Lücke l − ρ < 2t, also gibt SJ nichts. Gegenstück ist (5,8,13,1,s) bei m = 8; dort schließt A8-2 den Fall strukturell.

Was fehlt in beiden Fällen: eine Fassung von SJ oder SPEC-t für l − ρ = 2t − 1.

**SAT2-open: Δ = υ = 2 ohne passendes Muster.**

- δ = 0, j = 0 (keine Sternstruktur, kein Muster), 18 Zustände: m = 6 (4,5,9,0,2), (4,6,10,0,2), (5,7,11,0,1), (5,8,12,0,1); m = 7 (5,8,12,0,2), (5,9,13,0,2).
- κ = 0 mit s ≤ 1 (P5 nicht verfügbar): m = 6 (3,5,9,1,1), (4,8,12,1,0), (4,8,12,1,1) teilweise; m = 7 (4,8,12,1,1).
- Kette ohne K7-Ende (Ketten [7,4,2], [8,4,2], [8,5,3]): m = 6 (4,6,10,1,0), (4,6,10,1,1), (4,7,11,1,1); m = 7 (4,6,10,1,1), (5,9,13,1,0), (5,9,13,1,1).
- δ = 2 mit j ≤ 2 und Gleichheit in BR2 (Bildebene erst ab j ≥ 3): m = 6 (3,5,9,2,1), (4,8,12,2,0), (4,8,12,2,1); m = 7 (4,8,12,2,1).

Was fehlt: ein P5-Ersatz bei s ≤ 1, eine Bildebene bei j ≤ 2 und ein Kettenende bei kurzen Ketten. Die Kurzkettenbarriere aus A8-3 §6.2 passt nur zu den Dimensionen 5 und 3.

**UNSAT2, D3, D4: Δ = 2 < υ, oder Δ ≥ 3.**

- m = 6: (3,5,8,1,1), (3,6,9,1,1), (3,7,9,1,1), (4,8,11,1,0), (4,8,11,1,1).
- m = 7: (4,8,11,1,1), (4,9,12,1,1).

Was fehlt: ein Ersatz für Lemma 2 bei Δ ≥ 3 und ein Schluss ohne Sättigung. Das ist unverändert gegenüber `opus-restlisten-4m-klein.md` §4.3.

## 5. Paketvorschlag für Astra (Codex)

Ich schlage zwei Pakete vor. Die Gruppen SAT2-open, UNSAT2 und D3/D4 nehme ich nicht auf. Dort fehlt nicht eine Anwendung eines Astra-Lemmas, sondern ein Grundwerkzeug: P5-Ersatz, Bildebene bei j ≤ 2, Lemma 2 bei Δ ≥ 3. Das sollte vor einem Angriff gesondert gefragt werden.

### Paket A: konstante Zustände und Scheiben mit hohem Sternrang, s ≤ 1

**Zustände:**

- m = 6, Δ = 0: (5,7,11,0,1) (a), (5,8,12,0,1) (b), (5,7,12,0,1), (5,7,13,0,1), (5,8,13,0,1), (5,8,14,0,1), (5,7,12,1,0), (5,7,13,1,0), (5,8,13,1,0), (5,8,14,1,0), (6,7,13,0,0), (6,8,13,0,0), (6,8,14,0,0).
- m = 6, Δ = 1: (5,5,10,0,1), (5,6,11,0,1), (5,7,11,0,1), (5,7,12,0,1), (5,8,12,0,1), (5,8,13,0,1), (6,8,13,0,0), je γ = 0, 1.
- m = 7, Δ = 0: (6,8,13,0,1) (a), (6,9,14,0,1) (b), (6,8,14,0,1), (6,9,15,0,1), (6,8,14,1,0), (6,9,15,1,0), (7,9,15,0,0).
- m = 7, Δ = 1: (6,8,13,0,1), (6,9,14,0,1), je γ = 0, 1.

Zusammen 27 Zustände bei m = 6 und 11 bei m = 7.

**Kernschwierigkeit.** Bei s ≤ 1 versagen FR-konstant, Q20, HH und VZ. Es bleibt nur die Wurzelzählung auf R oder R⁺ mit dim R_{v,x} = l − ρ ≥ 2. Astra §5 und die Eigenwerttechnik behandeln genau zwei Lagen: l − ρ = 2t (Eigenwert) und l − ρ = 2t − 1 (Hyperebene, Faser). Das Paket verlangt dreierlei:

1. diese beiden Lagen mit den Zahlen von m = 6 und 7 auszuführen;
2. die Faser für Lücken ≥ 2 und für s = 0 ohne die Identifikation Y_* ≅ X zu ersetzen;
3. die Zustände mit Δ = 1 über die Hülle (e ≤ 2 bei γ = 0) auf dieselbe Rechnung zurückzuführen.

AZ (§3.2) zeigt, dass das Zähllemma hier schon bei l − ρ ≤ 1 trägt. Die Frage ist, wie weit es mit einem Faserschritt nach oben reicht.

### Paket B: Scheibenzustände mit δ ≥ 1 oder s = 2 bei ρ = m − 2

**Zustände:**

- m = 6, Δ = 1: S2-g0 und S2-g1 von (4,4,9,0,2); S2-g1 von (4,5,9,0,2), (4,5,10,0,2), (4,6,10,0,2); D1-a von (4,6,10,1,s), (4,6,11,2,s); D1-c von (4,4,9,1,s), (4,5,10,1,s), (4,6,11,1,s), (5,7,12,1,0), (5,8,13,1,0).
- m = 7, Δ = 1: S2 von (5,5,10,0,2), (5,6,11,0,2), (5,7,12,0,2) mit beiden γ; S2-g1 von (5,8,12,0,2), (5,8,13,0,2), (5,9,13,0,2); D1-b von (5,7,12,1,s); D1-c von (5,8,13,1,s), (5,9,13,1,s), (5,9,14,1,s), (5,9,14,2,s).

Zusammen 29 Zustände bei m = 6 und 29 bei m = 7.

**Kernschwierigkeit.** Das ist die Lage der m = 8/9-Hürde, um eins oder zwei verschoben. Die Astra-Lemmata §2.1 und §4.2 und die Antigravity-Schlüsse für γ = 1 und q = ρ sind wahrscheinlich nur mit neuen Zahlen auszuführen. Offen bleiben die Zweige mit l − ρ = 2t − 1. Dort gibt SJ nichts, und weder SPEC-t noch X*⊗J₀ ⊆ R^c ist verfügbar. Das betrifft (4,·,·,1,s) bei m = 6 und (5,8,13,1,s) bei m = 7. Wenn ein Werkzeug für diese Lücke fehlt, sollte das Paket das klar benennen, statt einen neuen Ansatz zu suchen.

## 6. Abgrenzung und Verbrauch

**hergeleitet.** Dieser Bericht enthält keinen Beweis. Die Ausschlüsse in §4.1 sind Zahlentests, die auf übernommene und unterschiedlich gegengelesene Werkzeuge gestützt sind. Pass 2 enthält eine Anpassung (VAR1) und einen hier hergeleiteten Schritt (AZ), beide ohne Gegenlesung. Ich habe keine Strukturargumente auf m = 6 oder 7 ausgeführt.

**übernommen (Arbeitsumgebung).** Keine Subagenten, keine Fremdmodell-Anfragen, ein Rechenblock unter einer Sekunde. `versuche/` bleibt unverändert, weil kein Ansatz versucht wurde. Geändert wurden nur dieser Bericht und der Programmordner `erkundung/n2n/opus-vorsortierung-4m-m6-m7/`.
