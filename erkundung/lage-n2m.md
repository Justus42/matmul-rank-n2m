Außerhalb der Stufen, ungeprüft, kein Status.
Stand: 22.12.2026, 15:30 MEZ, gelesen auf main bei 2b63c8bf6c933a84c283c719bfa6e95300957081.

# Lagebild ⟨3,2,m⟩ und Nachbarformate

Auftragsnummer `opus-lagebild` (`erkundung/auftrag-opus-lagebild.md`). Diese Datei wird bei Bedarf überschrieben, nicht fortgeschrieben. Sie setzt keinen Status und enthält keine neuen mathematischen Aussagen. Alles ist aus den genannten Fundstellen übernommen. Maßgeblich bleiben `STATUS.md`, `pruefvermerke/` und die Fundstellen. Kein Mensch vom Fach hat einen der Beweise gelesen (`STATUS.md`).

**Quellen:** `STATUS.md` (Hauptergebnisse, Stufe 18), `erkundung/stand.yml` (Stand 22.12., 15:30), `erkundung/LANDKARTE.md` (15.12., Nachträge bis 18.12.), `erkundung/begleitchat-uebergabe.md` (Nachträge bis 22.12., 15:30), `erkundung/bestandsaufnahme-werkzeuge-f2.md`, `erkundung/a10-a12/fable-beweisarchitektur.md`, `erkundung/moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`, die Lesenotizen `erkundung/a10-a12/begleitchat-lesenotiz.md`, `erkundung/moonshots/3213-fanokern/begleitchat-lesenotiz.md` und `erkundung/literatur/begleitchat-lesung-ivanov-mmfield.md`, dazu `erkundung/stufe16/eintragstext-pappus.md`.

**Marken.**
- **[B-0xx]**: geprüft nach Abschnitt 5, Status in `STATUS.md`. Nur in dieser Form heißt etwas hier geprüft.
- **[Lean-E]**: Lean in der Erkundung, ohne `sorry`, Bau laut Bericht grün, nicht nach Abschnitt 5 geprüft.
- **[gg: X #PR]**: gegengelesen durch X (ein anderes Modell als der Autor).
- **[ger]**: gerechnet (Programm oder Zertifikat, vom Begleitchat nachgelaufen).
- **[Prosa]**: nur Prosa.
- **[Lit]**: Literatur, im Projekt nicht nachgeprüft.

Schreibweise: R(m) = R_K(⟨3,2,m⟩); R₂(m) = Rang über F₂. „≥ 3 Elemente“ heißt: K hat ein Element außer 0 und 1 (das ist H_K in B-043).

## Kurz

- **Exakt und geprüft** über jedem Körper: m = 7, 8, 9, 16 (B-035, B-038, B-045, B-043). Über Körpern mit ≥ 3 Elementen dazu m = 13, 14, 15 (B-043). B-045 liegt auf `stufe18`, noch nicht auf `main`.
- **Lücke von eins** bei m = 10, 11, 12 und 17, 18, 19 außerhalb von F₂ (über F₂ bei m = 13, 14, 15, 19).
- **Über F₂** gibt der F₂-Strang R₂ = 5m für m = 10 bis 12 und 5m − 1 für m = 17, 18 (m = 10 in Lean, sonst gegengelesene Prosa; keines davon hat eine B-Nummer). Offen sind m = 13 bis 15 und 19. m = 13 hängt nur noch an einem Zweig (13.3, π′ = 3).
- **Steigung** L = lim R/m: unten 165/34 (jeder Körper) bzw. 1626/335 (2 ≠ 0), oben 79/16 bzw. 54/11 (≥ 3 Elemente), alles B-043. Der Abstand liegt zwischen etwa 0,055 und 0,085.
- **Nachbarn:** Für n + p ≥ 6 ist die Steigung über unendlichen Körpern genau n + p (Ivanov, Lean, Literatur). ⟨3,2,m⟩ ist davon ausgenommen, und nur hier gibt es Blöcke mit Ersparnis.

---

## 1. Stand nach m für ⟨3,2,m⟩

Untergrenzen ohne eigene Fundstelle kommen aus B-043 (34R ≥ 165m), B-036, B-040 (5R ≥ 24m + 7 ab m = 12). Obergrenzen ohne eigene Fundstelle kommen aus B-043 (R ≤ 5m − ⌊m/16⌋ über jedem Körper, R ≤ 5m − ⌊2m/25⌋ bei ≥ 3 Elementen). Die Bereiche stimmen mit dem Rangkatalog `raenge` in `stand.yml` überein.

| m | Charakteristik ≠ 2 | F₂ | sonstige Körperbedingungen | Fundstelle |
|---|---|---|---|---|
| 7 | 35 [B-035] | 35 [B-035] | jeder Körper | `lean/`, `rank_three_two_seven_eq_35` |
| 8 | 40 [B-038] | 40 [B-038] | jeder Körper | `lean/`, `rank_three_two_eight_eq_40` |
| 9 | 45 [B-045] | 45 [B-045]; zusätzlich 45 ≤ R₂(9) ohne B-045 [Lean-E] | jeder Körper [B-045]; auf `stufe18` (`8eb2e64`), nicht auf `main` | `ChallengeRankNine.lean`, `rank_three_two_nine_eq_45_all`; `char2-allgemein/opus-lean-f2-restprofile.md` |
| 10 | 49 ≤ R ≤ 50. Offen ist Länge 49 im Profil A₁₀, dem einzigen verbliebenen Profil [Prosa]. | R₂ = 50: `ten_rank_ge_50` [Lean-E, #1859]. A₁₀ über F₂ leer [gg: Helium #1688, Opus #1691]. Straffer Weg [gg: Helium #1730]. | Charakteristik 2 außer F₂: 49 ≤ R ≤ 50. Kein 49er mit binären linken Faktoren, bedingt [gg: Helium #1709]. F₃: kein 49er in den fünf 50er-Schnitträumen des Pappus-64ers [ger]. | `LANDKARTE.md` Strang 3; `char2-allgemein/opus-lean-k6-k7.md`; `a10-a12/codex-astra-a10-f2-aufzaehlung.md`; `a10-a12/fable-farben-jenseits-f2.md` |
| 11 | 54 ≤ R ≤ 55. Offen sind A₁₁ (Rang-eins-Zweig fällt [gg: Neon]) und E₁₁ (Δ_A ≤ 1 fällt [gg: Antigravity]). | R₂ = 55 in Prosa, bedingt auf Rahmenaussagen. Dazu A₁₁ [gg: Helium #1699, Opus #1720] und E₁₁ [gg: Opus #1720, #1733]. In Lean: 54 ≤ R₂, A₁₁ fällt (`eleven_not_A11`), 55 nur unter Ausschluss von E₁₁ (`eleven_rank_of_noE11`) [Lean-E, #1864]. | Charakteristik 2 außer F₂: A₁₁, E₁₁, B₁₁, C₁₁ offen (Stand 06.12.) | `a10-a12/chatgpt-e11-f2-letzter-datensatz.md`; `char2-allgemein/opus-lean-m11-rest.md` |
| 12 | 59 ≤ R ≤ 60. Länge 59 offen; Defektreduktion auf 8 Restprofile [Prosa, geparkt]. | R₂ = 60 in Prosa, bedingt auf die Rahmeneingänge. Dazu A₁₂ [gg: Helium #1699] und C₁₂ (ganze Kette [gg: Opus #1852, Fable #1855; Eingänge Opus #1860]). Zwei Suchprogramme (Nr. 2, Grad eins) sind nicht nachgebaut. | Charakteristik 2: 9 Restprofile [Prosa] | `a10-a12/begleitchat-lesenotiz.md` (Nachträge zu #1855, #1860); `chatgpt-m12-defektreduktion.md` |
| 13 | 64 [B-043] | 64 ≤ R₂ ≤ 65; offen nur 13.3, Zweig π′ = 3 (Abschnitt 3) | ≥ 3 Elemente: 64 [B-043] | `ChallengePappus.lean` (`ranks_13_to_15`) |
| 14 | 69 [B-043] | 69 ≤ R₂ ≤ 70; offen 14.3, 14.7, 14.8 [Restliste gg: Opus #1865] | ≥ 3 Elemente: 69 [B-043] | `char2-allgemein/chatgpt-m15-frobenius-koszul.md`, `…/opus56-moonshot-m14-m15.md` |
| 15 | 74 [B-043] | 74 ≤ R₂ ≤ 75. Offen: 15.1 (Einrelationenrest, 62 Datensätze [ger]), 15.3, 15.9, 15.10. | ≥ 3 Elemente: 74 [B-043] | wie m = 14; `char2-allgemein/chatgpt-typ-3000.md` |
| 16 | 79 [B-043] | 79 [B-043] | jeder Körper | `ChallengePappus.lean` (`rank_16`) |
| 17 | 83 ≤ R ≤ 84 | R₂ = 84 [gg: Fable #1781, Helium #1784 (Eingänge)]. Dazu 84 ≤ R₂ über `binary_seventeen_rank_zmod_two` [Lean-E, #1811]. | Charakteristik 2: Verfahren mit binären α-Koeffizienten haben Länge ≥ 84 [Lean-E] | `char2-allgemein/chatgpt-m17-f2-abschluss.md`, `…/opus-lean-m17.md` |
| 18 | 88 ≤ R ≤ 89 | R₂ = 89 [gg: Opus #1801]. Dazu 89 ≤ R₂ über `binary_eighteen_rank_zmod_two` [Lean-E, #1805]. | wie m = 17, mit 89 | `char2-allgemein/chatgpt-m18-f2-fortsetzung.md`, `…/opus-lean-lemma-f.md` |
| 19 | 93 ≤ R ≤ 94 | 93 ≤ R₂ ≤ 94. Das straffe Profil fällt [ger], das zweite ist auf 39 Hilfstupel eingeengt. | – | `char2-allgemein/chatgpt-m19-zwei-profile.md` |
| ≥ 20 | siehe Abschnitt 2 | siehe Abschnitt 2 | siehe Abschnitt 2 | – |

Bei m = 17 stand in der Übergabe (17.12.) „83 ≤ R ≤ 84 über jedem Körper“; über F₂ ist das inzwischen auf 84 eingeengt (Zeile 17).

## 2. m > 20 und die Steigung

Der Grenzwert L_K = lim R/m existiert für jeden Körper K (Fekete, `limit_bounds`, B-043). L_K darf vom Körper abhängen.

### 2.1 Beste Schranken je Körperklasse

| Körperklasse | unten (Steigung) | oben (Steigung) | Abstand |
|---|---|---|---|
| jeder Körper | 165/34 ≈ 4,8529 [B-043] | 79/16 = 4,9375 [B-043] | ≈ 0,085 |
| ≥ 3 Elemente, 2 ≠ 0 | 1626/335 ≈ 4,8537 [B-043] | 54/11 ≈ 4,9091 [B-043] | ≈ 0,055 |
| Charakteristik 2, ≥ 3 Elemente (z. B. F₄) | 165/34 [B-043] | 54/11 [B-043] | ≈ 0,056 |
| F₃ | 1626/335 [B-043]; 345/71 ≈ 4,8592 [ger, Fable #1806] | 54/11 [B-043] | 0,055 (B-043); 0,050 mit 345/71 |
| F₂ | 165/34 [B-043]; 327/67 ≈ 4,8806 [gg: Opus #1801]; 39/8 als `binary_slope` [Lean-E, #1811] | 79/16 [B-043] | 0,085 (B-043); 0,057 mit 327/67 |

Für einzelne m: Die Steigungen 165/34 und 1626/335 heben die Untergrenze aus 5R ≥ 24m + 7 erst ab m = 27 (Eintragstext Pappus, I.3). Über F₂ ist 39/8 ab m = 22 schärfer als B-040 (`stand.yml`, `f2-steigung-39-8`). Die obere Schranke 54/11 gilt für den Grenzwert, nicht für jedes einzelne m.

### 2.2 Blöcke mit Ersparnis (obere Seite)

Die Spaltensubadditivität R(a + b) ≤ R(a) + R(b) (`rank_subadditive`, B-043) verbindet die Blöcke mit Hopcroft–Kerr R ≤ 5m (ab m = 3). Ein Block der Breite w mit Ersparnis s gibt Steigung ≤ 5 − s/w.

| Breite w | R | Ersparnis s | Körperbedingung | Marke | Rolle |
|---|---|---|---|---|---|
| 13, 14, 15 | 64, 69, 74 | 1 | ≥ 3 Elemente | [B-043] | für 5m − ⌊2m/25⌋ |
| 16 | 79 | 1 | jeder Körper (Koeffizienten in F₂) | [B-043] | 79/16 |
| 17, 18 | 84, 89 | 1 | jeder Körper (F₂-Koeffizienten) | [B-043] | Reste 1, 2 mod 16 |
| 25 | 123 | 2 | ≥ 3 Elemente | [B-043] | 123/25 = 4,92 |
| 37 | 182 | 3 | mehrere Körper (F40) | [ger] | – |
| 99 | 486 | 9 | ≥ 3 Elemente (Netz mit 9 Punkten und 9 Geraden, 108 Kernterme) | [B-043] | 54/11 = 486/99 |
| 96, 97, 98 | 472, 477, 482 | 8 | ≥ 3 Elemente | [ger] (Dot, Schnitte des 486ers, sechs Körper) | je eins unter B-043 |
| 195–197 | 958, 963, 968 | 17 | ≥ 3 Elemente | [ger] | je eins unter B-043 |

Fundstellen: `erkundung/stufe16/eintragstext-pappus.md` I.3; `stand.yml` (`n3296-…`, `n3297-…`, `n3298-oben-482`, `n32195-197-oben`); `erkundung/moonshots/schnitt-486/`.

Gegen kleinere obere Steigungen gibt es nur Hindernisse für Bauklassen, keine Untergrenzen:
- Astra findet keine Konstruktion unter 54/11, dafür das Hindernis r ≥ 5m − τ/2 [Prosa, nicht gegengelesen].
- Das Desargues-Paarfarbenmodell kommt nicht unter 54/11 [Prosa].
- Es gibt keinen schlupffreien Vier-Atom-Dreieckskern für m = 17 bis 21 [Prosa].
- Über F₂: Das Verkleben binärer 79er gibt keine Rate unter 79/16 [ger]. In der Teilklasse 𝔎* ist 79/16 scharf [Prosa].
- Flip-Graph-Suchen ab m = 25 finden nichts [ger].

### 2.3 Kandidaten für bessere untere Steigungen

| Kandidat | Körper | Prüfstand | Fundstelle |
|---|---|---|---|
| 18807/3874 ≈ 4,8547 | 2 ≠ 0 | [gg: Opus #1356 (keine Lücke), Neon #1362 (trägt)] | `steigung-150-31/quadratisch/codex-brent-drei-projektionen.md` |
| 2626/541 ≈ 4,8540 (Moonshot IV) | jeder Körper | [gg: Fable, Neon] | `steigung-fuenf/claude/begleitchat-lesenotiz-fable-moonshot-iv-vi.md` |
| 233/48 ≈ 4,8542 (Moonshot V) | jeder Körper | Neon fand eine Lücke in V §3; Übergabe 14.12.: „die Reparatur brächte nur 233/48“; genaue Steigung nach Reparatur unklar | `LANDKARTE.md` 1.1 |
| 626/129 ≈ 4,8527 | jeder Körper | [Lean-E]; liegt unter 165/34 | `steigung-150-31/lean/paket-626-129/` |
| 3303/680 ≈ 4,8574 | F₃ | [ger, Opus #1791], nicht gegengelesen | `char2-allgemein/opus-kubik-fq.md` |
| 345/71 ≈ 4,8592 | F₃ | [ger, Fable #1806], nicht gegengelesen | `char2-allgemein/fable-dimensionsformel-h.md` |
| 327/67 ≈ 4,8806 | F₂ | [gg: Opus #1801]; nur Lemma F und Rahmenbrücke in Prosa | `char2-allgemein/chatgpt-m18-f2-fortsetzung.md` §3 |
| 39/8 | 2 ≠ 0, bedingt | Rangschranke (9) offen; im Stratum mit einem verschwindenden Split-Defekt [Prosa] | `LANDKARTE.md` 1.1 |

Bekannte Deckel:
- Die LP-Methode des alten Rahmens ist bei 591/122 bzw. 606/125 ausgereizt.
- Grenzrangfeste Werkzeuge allein reichen nicht (14/3).
- Fables Hebel der zweiten Rückkehr ist bei 1722/355 gedeckelt.

Fundstellen dazu: `LANDKARTE.md` 1.1 und `versuche/V-K1-koszul-kette-untere-schranke.md`.

## 3. Abhängigkeitskette über F₂

**Werkzeug Lemma S** (Einsetzen, `a10-a12/fable-beweisarchitektur.md` §3) [gg: Antigravity; Lean-E in `paket-k5-k7`]:

dim(V ∩ (F₂³ ⊗ U′)³) ≤ r − 3j − R₂(m − j) für dim U′ = j.

Bei r = 5m − 1 gibt das f(U′) ≤ 2j − 1 nur, wenn R₂(k) = 5k für alle k < m gilt (Folgerung S1). Der Ausschluss bei m braucht also die exakten binären Ränge aller kleineren Breiten. Der Beweis läuft als Induktion über m.

```
R₂(k) = 5k, 3 ≤ k ≤ 9   [B-043 (k ≤ 6), B-035, B-038, B-045; über ZMod 2 auch Lean-E: five_mul_le_rank, 45 ohne B-045]
   │  Lemma S, Lemma F (s = 0), binärer Frobenius-Schritt [gg: Opus #1691 für m = 10]
   ▼
R₂(10) = 50             [Lean-E #1859, ohne Zusatzannahme; Prosa: Astra gg Helium/Opus, Fable gg Helium]
   │  K11: Satz 3 bei m = 11 braucht R₂(10) = 50
   ▼
R₂(11) = 55             [Prosa gg; Lean-E nur unter ¬E₁₁]          ← schwächstes Glied: E₁₁ in Lean, Rest (11,21)
   │  A₁₂: Lemma S mit k ≤ 11;  C₁₂: E₁₁-Hebel §3/§5 als Rahmeneingang
   ▼
R₂(12) = 60             [Prosa gg, bedingt auf Rahmeneingänge; zwei Suchprogramme ohne Nachbau]
   │  m = 13: Lemma S mit k ≤ 12; Quotient nach einem Paarvektor ist ein 60er für ⟨3,2,12⟩;
   │          55 direkt in PV §4, E13 §5, P3 §5 (Bestandsaufnahme A28); 50 im Brent-Außenquotienten (d = 3)
   ▼
R₂(13) = 65            [Prosa mit Programmen, alle Teile gegengelesen (Stand 22.12.); ohne 55 und 60, siehe unten]
   │  m = 14: Lemma S braucht R₂(13) = 65; Paarschranke π′ ≤ 3 neu zu rechnen
   ▼
R₂(14) = 70 ? ──► R₂(15) = 75 ?   [offen]
```

**Glieder ohne Abhängigkeit von kleineren m:**
- R₂(16) = 79 [B-043]: oben ein Block, unten Yang + 1.
- R₂(17) = 84 und R₂(18) = 89 [gg; Lean-E]: aus Kubik-Lemma, DIM, Lemma F und s = 0, dazu B-040 und B-043. Für m = 17 sind die Rahmenlemmata nur Prosa. Für m = 18 sind nur Lemma F und die Rahmenbrücke Prosa; Lemma F liegt aber in `paket-lemma-f` [Lean-E].
- Steigungen 39/8 und 327/67: wie oben ohne kleinere m.

**Stand der Glieder bei m = 13** (Profil 13.3, Zweig g = 0, θ ≥ 1; `stand.yml`, `fable-beweisarchitektur-m13.md` §0):
- θ = 0 fällt mit der straffen Kette.
- 13.1, 13.2, 13.5, 13.7 fallen, über straffe Kette, binären Abstieg und 2g ≤ d + e [gg: Opus #1822, #1865].
- A₁₃ fällt über Opus' Abstieg und Dots Restfall [ger, nicht gegengelesen; Dot urteilt in `chatgpt-straffe-kette-13-3.md`].
- π′ = 1 fällt [gg: Opus #1888], π′ = 2 fällt [gg: Opus #1894], π′ = 5 fällt [gg: Opus #1899].
- π′ = 4: Register leer [gg: Opus #1924 Zählteil, #1926 Strukturteil].
- π′ = 3: alle drei Nebentupel leer: (1,1,1) und (0,1,1) nach Dot [gg: Opus #1947], (0,0,1) nach Opus #1939 [gg: Dot].
- Registerregeln von D3 §§5–6 und Lemma D [gg: Opus #1952]; C₁₂-Lifts von Nr. 2 unabhängig nachgebaut [Opus #1956, Projektionsschritt nur nachgelaufen].

**Nachtrag 22.12.2026 (Begleitchat): 13.3 ohne die 55 und die 60.** Dots Atlas (`moonshots/3213-fanokern/chatgpt-13-3-ohne-fuenfundfuenfzig.md`) ersetzt die direkten Nutzungen der 55. Dots Satz P (`…/chatgpt-13-3-punktdirektheit.md`) gibt f₁ ≤ 1 ohne die 60: Ein Linienschnitt mit f(U) = 2 vererbt den H-Raum, und der geerbte 59er gehört nur zu C₁₂. Die C₁₂-Fallbeweise brauchen nach der Abhängigkeitsprüfung weder die 55 noch die 60 noch die Nichtexistenz von E₁₁ [gg: Opus #1942, trägt mit Vorbehalten]. Damit hängt m = 13 über F₂ **nicht** mehr an E₁₁ (11,21). Die Pfeile oben von 11 und 12 nach 13 gelten nur noch für den alten Weg. m = 11 und m = 12 hängen weiter an E₁₁ (A₁₂ über Lemma S mit k ≤ 11).

**Nachtrag 23.12.2026 (Begleitchat): 12 ohne E₁₁, der straffe Zweig bei 14, Steigung 44/9.**
- R₂(12) = 60 hängt weder an E₁₁ noch an der 55 noch an Lemma S mit k = 11 [gg: Opus #1974, trägt mit Korrektur; `a10-a12/opus-gegenlesung-m12-ohne-e11.md`]. A₁₂ fällt über die Rahmenbrücke und AS §§3–6. C₁₂ braucht nach zwei Ersetzungen (K5e, K5f) die 55 nicht. Der Pfeil 11 → 12 oben gilt nur noch für Fables Weg über Satz 3. Vorbehalt V1: Ein C₁₂-Teilfall schließt mit demselben Beweismuster wie E₁₁ §§3–5, ohne logisch davon abzuhängen.
- Bei 14 fällt der straffe Zweig (14.1, 14.2, θ = 0 von 14.3) ohne E₁₁, C₁₂ und ohne die 55, 60, 65 [gg: Opus #1967]. 14.7 ist auf vier Restzeilen R1a–c, R2 eingeengt [Dot, gg: Opus #1973].
- Dot behauptet über F₂ die Steigung 44/9 für jedes m, ohne Rang kleinerer Breite (`char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md`). Das ist nicht gegengelesen; die Gegenlesung `opus-gegenlesung-kopplungspreis` ist vergeben.

**Glieder, die offen oder nur Prosa sind** (Stand 23.12.2026, Begleitchat):
1. E₁₁ (11,21). Daran hängt nur noch die 55, nicht mehr die 60 und nicht mehr m = 13. In Lean sind u = 2 und Rang drei teilweise erledigt (`paket-e11-elf` #1940, `paket-e11-rang-drei` #1968, #1972). Beim binären Nullpunkt fehlt noch die Festigkeit von N.
2. R₂(12) = 60. Nur Prosa, gegengelesen, ohne E₁₁ [#1974]. Die C₁₂-Lifts sind nachgebaut (#1956), der Projektionsschritt ist nur nachgelaufen.
3. A₁₃: Dots Restfall ist gegengelesen [Opus #1962]. Opus' Abstieg hat Dot in SK Teil 1 gegengelesen.
4. m = 13 insgesamt: Prosa mit Programmen, nicht in Lean. Projektionsschritt der C₁₂-Lifts nur nachgelaufen.
5. m = 14, 15: R₂(13) = 65 liegt jetzt als Prosa vor. Der Zweig θ = 0 von 14.3 und 15.3 ist der straffe Typ und offen. `opus56-moonshot-m14-m15.md` ist nicht gegengelesen.

**Rang 2 der Bestandsaufnahme** (`bestandsaufnahme-werkzeuge-f2.md`, Teil B) [vermutet]: Ersetzt man an jeder Stelle der 13.3-Kette, die 55 benutzt, die Untergrenze durch die Direktheit der Farbhüllen aus K13 §1, so hinge die Kette nicht mehr an E₁₁ (11,21). Erster Schritt: eine Liste der Nutzungsstellen in PV, E13, P3, PR, TZ. Satz U und die rahmenfreie Paarzahl brauchen nach den Gegenlesungen keinen exakten Rang (ebenda, Ränge 11, 12).

Justus am 21.12.: F₂ ist noch nicht einreichungsbereit, die Lücken sollen vorher geschlossen werden (Übergabe, 07:05 und 11:50).

## 4. Andere Formate

| Format | bester Stand | Marke, Fundstelle |
|---|---|---|
| ⟨n,p,m⟩, n, p ≥ 2, n + p ≥ 6 (Ivanov) | Steigung über unendlichen Körpern genau n + p. Über F_Q: 2/(27Q) ≤ Steigung − (n+p) ≤ p(np−1)/Q. Der Überschuss R − (n+p)m hat die Ordnung m^{1−1/(np−1)}, bei jedem m. | [Lit], Lean (github.com/AIV5/mmfield; laut Meldung bei Palomar registriert 19.12.); `literatur/begleitchat-lesung-ivanov-mmfield.md` |
| ⟨n,p,m⟩, unser Grenzwert- und Körperstrang | (n+p)m + n − 1 ≤ R für 4 ≤ n ≤ m, p ≥ 3 [B-044]. Plus zwei, (n+p)m + n für n ≥ 4, p ≥ 3, m ≥ n [gg: Opus #1572, Neon #1573]. Obere Seite R ≤ n·N_d + p·N_{d+1} [gg: Opus #1580]. Körperabstand ≥ 1/(8q−3) bzw. 4/(27q−1) [gg: Opus #1618/#1623]. Kleinere obere Konstanten als Ivanov (Schnittgeraden, Kommutator) [gg: Helium #1653, #1671]. | `LANDKARTE.md` Nachtrag 18.12.; `moonshots/astra-konstruktion/` |
| ⟨n,2,m⟩, 4 ≤ n ≤ m | R ≥ (n+2)m + n − 2 (Yang + 1) | [B-044] |
| ⟨4,2,m⟩ | R ≥ 6m + 2 [B-044]. R(⟨4,2,4⟩) = 26 [B-034]. R(⟨4,2,5⟩) = 32 bei 2 ≠ 0 [B-044]; in Charakteristik 2: 32 ≤ R ≤ 33 (32 aus B-044, 33 Hopcroft–Kerr). R ≥ 6m + 3 ab m = 11 [gg: Opus]. R(⟨4,2,10⟩) ≥ 63 [gg]; über F₂ 63 ≤ R(⟨4,2,10⟩) ≤ 64. | `stand.yml` `raenge`; `n2n/` |
| ⟨5,2,5⟩ | 39 ≤ R ≤ 40: 39 [gg: Opus #1381], 38 aus [B-044], 40 Hopcroft–Kerr | `n2n/begleitchat-lesenotiz-525.md` |
| ⟨3,3,m⟩ | R ≥ 6m + 2 für m ≥ 5 [B-044]. R ≥ 6m + 3 ab m = 14 [gg: Opus #1613, Helium #1612], m = 13 offen. Über F_q Satz F, über F₂ Steigung 2097/349 [gg: Opus #1257]. | `moonshots/chatgpt-333-unter-15-schnittkern-fahne.md` |
| ⟨4,4,4⟩ | 37 ≤ R ≤ 49 über jedem Körper; oben 48 bei 2 ≠ 0, 47 in Charakteristik 2 [Lit: Peng–Wu auf Grundlage von B-034; AlphaEvolve u. a.]. Über ℂ R ≥ 40 [Lit: Wierenga, PALOMAR-2026-12-21-000099; benutzt `rank_four_two_four_ge_26` und 26 Module aus `YangBounds/`]. | `stand.yml` `raenge`; `LOG.md` Teil 906 |
| ⟨2,2,m⟩ | ⌈7m/2⌉ über jedem Körper, körperunabhängig | [Lit: Shitov] |

## 5. Offene Fronten

| Nr. | Front | laufender oder nächster Auftrag (`stand.yml`) |
|---|---|---|
| 1 | 13.3, π′ = 3, Nebentupel (0,1,1), 66 Zeilen | `chatgpt-13-3-pi-drei-null-eins-eins` (vergeben) |
| 2 | 13.3, π′ = 3, Zweig (0,0,1) über den 60er-Quotienten; danach gebündelte Gegenlesung von π′ = 3 | `opus-13-3-pi-drei-quotient` (vergeben) |
| 3 | E₁₁ in Lean, Fall (11,21), zuerst u = 2 | `opus-lean-e11-elf` (vergeben) |
| 4 | 13.3-Kette ohne die 55 (Bestandsaufnahme, Rang 2) | kein Auftrag |
| 5 | A₉-Eintrag (B-045): Palomar-Nacharbeit; Merge von `stufe18` nach `main` nur durch Justus | `s18-11-palomar-nacharbeit`, `s18-08-nacharbeit` (beide vergeben) |
| 6 | Warum spart ⟨3,2,m⟩, und wo liegt die Steigung? | `fable-ersparnis-und-steigung` (abgelegt, geht nach diesem Lagebild hinaus) |
| 7 | m = 10, 11 bei 2 ≠ 0 (A₁₀, A₁₁, E₁₁) | `astra-a10-runde2` (abgelegt, geparkt) |
| 8 | m = 14, 15 über F₂ (14.3, 14.7, 14.8; 15.1, 15.3, 15.9, 15.10) | kein Auftrag; Kandidaten 11 bis 14 der Bestandsaufnahme |
| 9 | Belastbarkeit von C₁₂: `lift.cpp`, `tl_fast.cpp` ohne Nachbau | kein Auftrag |
| 10 | Untere Steigung über 165/34 bzw. 1626/335 hinaus in Lean (18807/3874, 2626/541; über F₂ 327/67) | kein Auftrag |

## 6. Allgemeine Regeln des Projekts

**Obere Seite und Grenzwert**
- **Hopcroft–Kerr:** R(⟨3,2,m⟩) ≤ 5m für m ≥ 3 über jedem Körper (`hopcroft_kerr`, B-043).
- **Subadditivität und Blöcke:** R(a + b) ≤ R(a) + R(b). Ein Block der Breite w mit Ersparnis s drückt die Steigung auf höchstens 5 − s/w (`rank_subadditive`, B-043; Eintragstext Pappus I.3).
- **Steigung 5 ⇔ R = 5m für alle m:** wegen der Subadditivität dieselbe Aussage (`chatgpt-wegekarte-steigung-fuenf.md`). Durch die Blöcke in B-043 ist das Ziel hinfällig (`LANDKARTE.md` 1).
- **Grenzwert:** Für jeden Körper existiert L_K = lim R/m (Fekete). L_K darf vom Körper abhängen (`limit_bounds`, B-043).

**Untere Seite**
- **Yang + 1:** 5R ≥ 24m + 7 für m ≥ 12 über jedem Körper (B-040). Yang selbst gibt ⌈(24m + 2)/5⌉ ab m = 3. Die Familien 5k + 2 und 5k + 3 stehen in B-036 und B-037. Für ⟨n,2,m⟩ gilt (n+2)m + n − 2 (B-044).
- **Lemma S (Einsetzen):** Spalten streichen ergibt ⟨3,2,m − j⟩. Der Ausschluss bei m braucht deshalb die Ränge kleinerer Breite (`a10-a12/fable-beweisarchitektur.md` §3).
- **Zählidentität:** r = 6m − |Ω| + σ/2 mit σ ≥ 0. Bei σ = 0 heißt ein Verfahren straff (ebenda §2).
- **DIM-Identität:** x = 5r − 24m = v + g + 2d + 2e + h* (`char2-allgemein/chatgpt-restprofile-9-11.md` §0). Sie trägt die Profillisten bei Länge 5m − 1.
- **Satz I:** v, g, h*, n, s und d + e hängen nur vom Produktspann ab, d von der Basis (`moonshots/3213-fanokern/fable-beweisarchitektur-m13.md`; gg: Opus #1870).
- **2g ≤ d + e:** gilt über F₂ für jedes m (`char2-allgemein/chatgpt-m15-frobenius-koszul.md`; gg: Opus #1865).

**Körperabhängigkeit**
- Die Blöcke der Breiten 13 bis 15, 25 und 99 brauchen ein Element außer 0 und 1. Die Blöcke 16 bis 18 haben F₂-Koeffizienten und gelten über jedem Körper (Eintragstext Pappus I.3).
- 1626/335 braucht 2 ≠ 0. In Charakteristik 2 kommt 165/34 aus einer eigenen Dreizeilenkombination (ebenda).
- Über F₂ gilt Lemma F (s = 0) und der binäre Frobenius-Schritt. Daher kommen die stärkeren binären Untergrenzen (`char2-allgemein/opus-lean-lemma-f.md`, `a10-a12/opus-binaerer-schritt-m10-12.md`).

**Nachbarformate**
- Für n + p ≥ 6 ist die Steigung über unendlichen Körpern n + p, und der Überschuss wächst; einen sparenden endlichen Block gibt es dort nicht (Ivanov [Lit]; so in `moonshots/auftrag-fable-ersparnis-und-steigung.md`).
- Für (2,2) ist der Rang körperunabhängig ⌈7m/2⌉ (Shitov).
- (2,3), also ⟨3,2,m⟩, ist bei Ivanov ausdrücklich offen (`literatur/begleitchat-lesung-ivanov-mmfield.md`).

## 7. Abweichungen zwischen den Quellen

- **m = 9:** `STATUS.md` führt B-045 als geprüft. `stand.yml` hat in `ergebnisse` und `raenge` noch Marke Lean-E ohne B-045, und der Palomar-Abschnitt dort nennt B-045 nicht.
- **A₉ bei Palomar:** `STATUS.md` (21.12.) schreibt zu B-045 „Schlusslauf steht aus; nicht eingereicht“. Die Übergabe nennt „Second run grün“ (21.12., 16:55) und „A₉ neu eingereicht bei `926ced2d`“ (22.12., 11:30).
- **Stufe 17:** `stand.yml` führt `s17-06-schlusslauf` und `s17-08-nacharbeit` noch als vergeben und Stufe 17 als laufend. Laut `STATUS.md` ist Stufe 17 beendet.
- **Lean über F₂:** `stand.yml` führt die Lean-Pakete über F₂ als „gerechnet“, zum Beispiel `ten_rank_ge_50`, `binary_seventeen_rank_zmod_two` und `binary_eighteen_rank_zmod_two`. Nach ihrer Beschreibung (Bau in Actions grün, ohne `sorry`) passt die Marke Lean-E; dieses Lagebild nennt sie Lean-E.
- **Alte Fassung:** Die frühere Fassung dieser Datei (06.12.) und `LANDKARTE.md` führen A₉ in Charakteristik 2 bzw. m = 10 bis 12 über F₂ als offen. Das ist überholt.
