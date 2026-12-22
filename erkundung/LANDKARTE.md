Außerhalb der Stufen, ungeprüft, kein Status.

**Hinweis (22.12.2026):** Das aktuelle Lagebild steht in `erkundung/lage-n2m.md` (Stand 22.12.). Diese Landkarte bleibt als Archiv der Stränge.

# Landkarte der Forschungsstränge (Stand 15.12.2026, vormittags; Nachträge 17.12. und 18.12.2026 unten)

Diese Datei ordnet die Arbeit des Projekts nach Forschungssträngen. Sie setzt keinen Status und enthält keine neuen mathematischen Aussagen. Jeder Eintrag verweist auf seine Fundstelle. Maßgeblich bleiben `STATUS.md`, `pruefvermerke/` und die genannten Dateien. Wo diese Landkarte von einer Fundstelle abweicht, gilt die Fundstelle.

Quellen dieser Landkarte: `STATUS.md` (Tabelle „Hauptergebnisse“ und Abschnitt „Stand“), `erkundung/begleitchat-uebergabe.md` (Stand 14.12.2026, 15:20 Uhr), `erkundung/lage-n2m.md`, Dateilisten, Kopfzeilen und Lesenotizen unter `erkundung/`, `versuche/` und gezielte Suchen in `LOG.md`.

**Achtung:** `erkundung/lage-n2m.md` hat den Stand vom 06.12.2026. Seither haben sich unter anderem m = 9 (Paket O) und die Obergrenzen (Pappus, B-043) geändert.

## Marken

| Marke | Bedeutung |
|---|---|
| **geprüft (B-xxx)** | Status nach Abschnitt 5, so wie `STATUS.md` ihn setzt |
| **Lean in der Erkundung** | Lean-Datei unter `erkundung/` ohne `sorry`, Bau laut Bericht grün, nicht nach Abschnitt 5 geprüft |
| **gegengelesen durch X** | Prosa, von einem anderen Modell als dem Autor gelesen; keine Prüfung nach Abschnitt 5 |
| **nur Prosa** | Text eines Modells, höchstens vom Begleitchat durchgesehen |
| **gerechnet** | Programmlauf oder Zertifikat, nachgerechnet laut Lesenotiz; keine Prüfung nach Abschnitt 5 |

Bezeichnungen: R_K(⟨n,2,m⟩) ist der Tensorrang über dem Körper K. Die „Steigung“ meint den Grenzwert von R/m für ⟨3,2,m⟩. „Yang + 1“ heißt eine Einheit über der Schranke von Yang (arXiv:2609.14393). Kein Mensch vom Fach hat einen der Beweise gelesen (`STATUS.md`).

## Überblick

| Strang | Frage in Kürze | bester Stand (Marke) |
|---|---|---|
| 1.1 Untere Steigung ⟨3,2,m⟩ | größte Konstante c mit R ≥ c·m | 165/34 jeder Körper, 1626/335 bei 2 ≠ 0 (geprüft, B-043); Kandidat 18807/3874 bei 2 ≠ 0 (Codex, `steigung-150-31/quadratisch/codex-brent-drei-projektionen.md`, **gegengelesen durch Opus und Neon**, #1356, #1362; nur Prosa) |
| 1.2 Exakte Ränge ⟨3,2,m⟩ | R für einzelne m | m = 7, 8, 13 bis 16 (geprüft, B-035, B-038, B-043); m = 9 (Lean in der Erkundung) |
| 1.3 Pappus/G2, obere Seite | Verfahren unter 5m | 5m − ⌊m/16⌋ und 5m − ⌊2m/25⌋ (geprüft, B-043) |
| 1.4 Dichte Blöcke, 𝔐-Schranken | Grenzen der Bauklasse | Prosa, teils gegengelesen |
| 2 m = 9 (A₉) | R(⟨3,2,9⟩) = 45 | über jedem Körper (Lean in der Erkundung) |
| 3 A₁₀, A₁₁, m = 12 | Restprofile | offen; Teilausschlüsse in Prosa |
| 4 Charakteristik 2 | Unterschiede zu 2 ≠ 0 | geprüfte Schranken mit Körperbedingungen (B-043) |
| 5 Yang + 1, Quadrat und Rechteck | R(⟨n,2,m⟩) ≥ (n+2)m + n − 2 | Quadrat Lean in der Erkundung, Rechteck gegengelesen durch Opus; n = 4: Prosa, Lean Etappe 1 |
| 6 ⟨4,2,5⟩ | R ≥ 32 | Prosa, Teile gegengelesen |
| 7 ⟨5,2,5⟩, Länge 38 | R ≥ 39 | gegengelesen durch Opus (Autor Neon); Literaturbausteine an der Quelle bestätigt (ChatGPT) |
| 8 Spektral- und Produktschranke | Steigung > n+2 über 𝔽_q | gegengelesen durch Opus |
| 9 Katalogabgleich und Export | Abgleich mit Leaps in Bounds und Lille | gerechnet, nichts gemeldet |
| 10 Flip-Graph und Diagnose | Suche nach kürzeren Verfahren | kein Treffer |
| 11 Literaturwachen | Vorwegnahme durch andere | kein Fund in den gelesenen Quellen |
| 12 ⟨n,p,m⟩ mit p ≥ 3 | R ≥ (n+p)m + n − 1 | gegengelesen durch Opus und Antigravity |
| 13 Grenzwert und Körperabstand | lim R/m = n + p; Abhängigkeit vom Körper | über unendlichen Körpern n + p für alle Paare außer (1,p), (2,2), (2,3); über F_q n + p + Θ(1/q) (gegengelesen, Nachtrag 18.12.) |

---

## Nachtrag 18.12.2026 (vor den Strängen und vor dem Nachtrag 16./17.12. lesen)

- **Neuer Strang 13, Grenzwert und Körperabstand.** Alles hier ist gegengelesen und liegt unter `erkundung/moonshots/astra-konstruktion/`; Zusammenfassung in `begleitchat-pruefung.md` (Nachträge eins bis zwölf).
  - **Obere Seite:** Astras Produktregel-Konstruktion (`erkundung/moonshots/openrouter/astra-steigung-n2m.md` §§1–2; gegengelesen durch Opus #1580): R(⟨n,p,N_d⟩) ≤ n·N_d + p·N_{d+1} über unendlichen Körpern, über F_q ab q ≥ d + 1. Laut Literaturwachen (ChatGPT, Gemini Deep Research) ist kein Vorläufer gefunden, das ist kein Neuheitsnachweis.
  - **Grenzwert:** lim R/m = n + p über jedem unendlichen Körper für min ≥ 2, max ≥ 4 und für (3,3). Die Untergrenze kommt aus B-044 bzw. Yang plus Substitution. Bei (1,p), (2,2) und (2,3) liegt der Grenzwert echt darunter.
  - **Körperabstand:** Über F_q liegt der Grenzwert bei n + p + Θ(1/q).
    - n, p ≥ 3: Zuschlag mindestens 1/(8q − 3) (`chatgpt-333-koerperabstand-frobenius.md`; Opus #1618, Helium #1617).
    - innere Dimension 2, max ≥ 4: Zuschlag mindestens 4/(27q − 1) (`chatgpt-42m-koerperabstand-frobenius.md`; Opus #1623, Helium #1621).
    - Ältere, schwächere Konstanten (Spektral, c_n(q), Dickson) sind überholt.
    - (2,2) ist körperunabhängig (Shitov), (2,3) ist offen.
  - **Zweiter Term R − (n+p)m:** Offen. Dazu gibt es Hindernisse für Konstruktionen (Astra, Fable, Dot) und einen Rechentest ohne Lösung (Opus, Kurvenschema, #1610). Der Grenzrang ist (n+p)m + O(1) in Charakteristik ℓ und für ⟨4,2,m⟩ auch über ℂ.
- **Strang 12, ⟨3,3,m⟩ ≥ 6m + 3:** gilt jetzt ab m = 14, gegengelesen.
  - m = 15: Dots kurzer Schluss gegen den Typ 63 + 29; Opus #1607, Helium #1608.
  - m = 14: Schnittkern-Kriterium; Opus #1613, Helium #1612.
  - Offen ist m = 13. Teilfälle sind ausgeschlossen, der Zweig mit Nullschnittrang 9 ist zurückgenommen (`erkundung/moonshots/chatgpt-333-unter-15-schnittkern-fahne.md`).
- **Strang 12, „plus zwei“:** (n+p)m + n auf einem neuen Weg ohne Segre (`erkundung/story/chatgpt-dg-aufrufe.md` u. a.), gegengelesen durch Opus #1572 und Neon #1573. Lean-Schätzung 4.000–9.500 Zeilen.
- **Strang 1.3, ⟨3,2,m⟩ obere Seite:** Astra fand keine Konstruktion unter 54/11, aber ein Hindernis: r ≥ 5m − τ/2 mit der nicht auf Kegelschnitte lokalisierbaren Dimension τ (`erkundung/moonshots/openrouter/astra-32m-obere-steigung.md`, nicht gegengelesen).
- **Strang 9/10:** Über F₂ gilt 63 ≤ R(⟨4,2,10⟩) ≤ 64; lokale Suche ohne 63er (`erkundung/n2n/chatgpt-4210-63er-naht.md`).

## Nachtrag 16. und 17.12.2026 (vor den Strängen lesen)

Dieser Abschnitt geht den Strangeinträgen unten vor, wo sie sich widersprechen.

- **Stufe 17 läuft. B-044 ist geprüft** (Justus, 17.12.). Es sind fünf Sätze in `lean/MatMulRank/ChallengePlusOne.lean`, noch auf `stufe17`:
  - (n+2)m + n − 2 ≤ R(⟨n,2,m⟩) für 4 ≤ n ≤ m (Strang 5);
  - (n+p)m + n − 1 für 4 ≤ n ≤ m, p ≥ 3 (Strang 12);
  - beide gebündelt;
  - 6m + 2 ≤ R(⟨3,3,m⟩) für m ≥ 5 (Strang 12);
  - R(⟨4,2,5⟩) = 32 bei 2 ≠ 0 (Strang 6).
  
  Danach kommen der Schlusslauf (S17-06), das Red-Team nach Protokoll (S17-07: Neon, Fable, Astra) und die Einreichung durch Justus. Der Eintragstext liegt in `erkundung/stufe17-vorbereitung/eintragstext-plus-eins.md`.
- **Literatur (S17-05, `lit/WACHE.md`):**
  - Peng–Wu (⟨3,3,4⟩ ≥ 26, ⟨3,4,4⟩ ≥ 32, ⟨4,4,4⟩ ≥ 37 über jedem Körper) und Sun (⟨3,3,4⟩ ≥ 28 über F₂) gibt es.
  - Satz 2 ist nicht im ganzen Bereich neu (Peng–Wu, Bläser ab Dimension 8, Landsberg in Charakteristik 0).
  - Die Angabe „365 von 391 Formaten“ in Strang 12 unten trägt die Wache nicht.
- **Strang 3, A₁₀ bei L = 17:**
  - **Gelesene Kette:** Gemini Teilschritt 1 (ρ(k) ≠ 0, Träger mit mindestens 3 Punkten), dann Dot (Dreipunktdefekt, Wurzeltest), gegengelesen durch Opus (#1452, trägt).
  - **Opus als Autor (#1461, ungeprüft):** Satz 1 zeigt, dass Dots §4-Lage unmöglich ist, auch bei τ ≠ 0, über Eigenmarken. Der Q4-Ansatz ist gescheitert (`versuche/V-A10-Q4-wurzelwerte.md`). Opus bricht bei I₁ ab, den gemischten Lagen aus inzidenten und nichtinzidenten Stellen.
  - **Läuft:** I₁ bei Opus.
  - **Weitere Befunde:**
    - Gemini hat gezeigt, dass das Kanal-Lemma ins Leere läuft (Kanal-Obstruktion, negativ).
    - B₁₀ fällt in Charakteristik 2 (Astra #1418, nicht gegengelesen).
    - Astra Runde 2 ist geparkt bis zum Wochenwechsel.
- **Strang 12, ⟨n,p,m⟩:**
  - Das Randprofil von Stapleton + 2 (n = 2t + 1, p = t + 2) schließt schon (KD) (#1370, #1385). Dots Dualrückkehr, Kette (#1458) und Randabschluss vom 17.12. sind ein zweiter Weg, kein neues Gebiet.
  - **⟨3,3,m⟩ ≥ 6m + 3:**
    - Machbarkeitsprobe (Dot): Δ = 0 ist ab m ≥ 34 ausgeschlossen.
    - Dobby: Δ = 1 ist ab m ≥ 148 ausgeschlossen (Prosa, ungeprüft).
    - Offen: Δ = 2 mit g ∈ {3, 4}.
- **Seitenlinie:** Binäres ⟨3,3,4⟩ bei Länge 28 schließt Null-Defekt mit Rang-3-Faktor aus (Dot, nachgerechnet). Geparkt.
- **Laufend und Sammelstellen:**
  - Übergabe mit Tagesprotokoll: `erkundung/begleitchat-uebergabe.md`;
  - Aufträge und Stand im Dashboard-Format: `erkundung/stand.yml`;
  - Stufen und Status: `STATUS.md`.

## 1. ⟨3,2,m⟩, Hauptlinie

Obergrenze vor dem Projekt: 5m (Hopcroft–Kerr). Untergrenze der Literatur: Yang. Steigung 5 ist wegen Subadditivität dieselbe Aussage wie R = 5m für alle m (`erkundung/chatgpt-wegekarte-steigung-fuenf.md`). Das alte Ziel „Steigung 5 in allen Körpern“ ist durch die Obergrenzen in B-043 hinfällig (Übergabe, Stand 12.12.2026).

### 1.1 Untere Steigung

- **Frage:** Für welches größte c gilt R_K(⟨3,2,m⟩) ≥ c·m für alle m?
- **Bester Stand:**
  - 165/34 über jedem Körper und 1626/335 bei 2 ≠ 0: **geprüft (B-043)**, `lean/MatMulRank/ChallengePappus.lean`. Die Körperbedingung bei 1626/335 nennt die Übergabe (13.12.2026, 7:30 Uhr: `rankSlope_bounds`, 2 ≠ 0).
  - Vorgänger: 402/83 (B-039), 1647/340 (B-041), 63/13 (B-042), jeweils **geprüft**, über jedem Körper. Dazu 24m + 7 ≤ 5R für m ≥ 12 (Yang + 1, **geprüft, B-040**) und die Familien 24k + 11 ≤ R(⟨3,2,5k+2⟩) (B-036) und 24k + 16 ≤ R(⟨3,2,5k+3⟩) (B-037), **geprüft**.
  - 626/129 über jedem Körper: **Lean in der Erkundung** (`steigung-150-31/lean/paket-626-129/`).
  - Moonshot IV (2626/541) und V (48r ≥ 233m): **gegengelesen durch Fable** (IV und V tragen) und **durch Neon** (Lücke in V §3: Division durch B₀(t) ohne Nachweis B₀(t) ≠ 0). Die Übergabe vom 14.12. schreibt dazu: „die Reparatur brächte nur 233/48“.
  - Bedingt: 39/8 im Stratum mit einem verschwindenden Split-Defekt (`steigung-fuenf/chatgpt-moonshot-polgrad-ab-kopplung.md`, **nur Prosa**). Die 39/8-Route bei 2 ≠ 0 ist offen, die Lücke ist benannt (`steigung-150-31/quadratisch/chatgpt-39-8-gerichteter-fehler.md`, **nur Prosa**).
- **Maßgebliche Dateien:**
  - `lean/MatMulRank/ChallengePappus.lean`
  - `erkundung/steigung-fuenf/chatgpt-moonshot-v-generischer-scherpunktschnitt.md`
  - `erkundung/steigung-fuenf/claude/begleitchat-lesenotiz-fable-moonshot-iv-vi.md`
  - `erkundung/steigung-fuenf/antigravity-gegenlesung-moonshot-v-rahmen.md`
  - `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md`
- **Offen:**
  - Verträglichkeit der Rahmenreparatur in Moonshot V mit G1 und c₁ ≠ 0 (LOG, 477. Teil).
  - Ein Lean-Paket für N-V, wie V §10 vorschlägt.
  - Rangschranke (9) für 39/8 bei 2 ≠ 0.
  - Wie die Steigung von Moonshot IV und V nach der Reparatur genau aussieht, ist unklar (Übergabe, 14.12.2026, Abschnitt „Mathematik“).
- **Sackgassen:**
  - Koszul-Kette über 606/125 bzw. 591/122 hinaus: `versuche/V-K1-koszul-kette-untere-schranke.md`.
  - Relativer Rangverlust für (9): `versuche/V-R9-relativer-rangverlust.md`.
  - Kappe δ_T ≤ 2v + h* in Charakteristik 2: `versuche/V-Z2-kappe-zwei-v.md`.
  - Kompression und gemeinsame Ergänzung (Steigung 5): `versuche/V-C1-kompression-zusammenlegen.md`. Netzkorang als Maß des Überschusses: `versuche/V-N1-netzkorang.md`.
  - Die LP-Methode ist bei 591/122 bzw. 606/125 ausgereizt; grenzrangfeste Werkzeuge allein reichen nicht (14/3) (Übergabe, Stand 09.12.2026). Fables Hebel der zweiten Rückkehr trägt nicht, die Beweisfamilie ist bei 1722/355 gedeckelt (`steigung-150-31/claude/fable-354-73-hebel.md`).

### 1.2 Exakte Ränge

- **Frage:** Welchen Wert hat R_K(⟨3,2,m⟩) für einzelne m, und für welche Körper?
- **Bester Stand:**
  - R(⟨3,2,7⟩) = 35 über jedem Körper: **geprüft (B-035)**. Die ältere Prosakette dazu ist B-033 (Status behauptet).
  - R(⟨3,2,8⟩) = 40 über jedem Körper: **geprüft (B-038)**.
  - Exakte Ränge für m = 13 bis 16 sowie die Schranken bei Breite 25 (122 bis 123) und 99 (481 bis 486): **geprüft (B-043)**. Die Körperbedingungen stehen je Satz in `ChallengePappus.lean`; diese Landkarte gibt sie nicht wieder.
  - R(⟨3,2,9⟩) = 45 über jedem Körper: **Lean in der Erkundung** (Strang 2).
  - m = 10, 11, 12: offen (Strang 3). m = 17 in Charakteristik 2: 83 ≤ R ≤ 84 laut Übergabe (Stand 12.12.2026); der heutige Stand ist unklar.
- **Maßgebliche Dateien:**
  - `pruefvermerke/README.md`
  - `lean/MatMulRank/ChallengePappus.lean`
  - `erkundung/steigung-150-31/lean/paket-pappus/`
  - `erkundung/steigung-150-31/lean/paket-a9-o/bericht-a9-o.md`
  - `erkundung/begleitchat-lesenotiz-katalogabgleich.md` (Tabelle m = 3 bis 30 aus den geprüften Schranken)
- **Offen:** m = 9 ohne Prüfung nach Abschnitt 5; m = 10, 11, 12; Palomar-ID für B-043 steht aus (`STATUS.md`, Abschnitt „Stand“).
- **Sackgassen:** siehe Strang 2 und 3.

### 1.3 Pappus/G2 und Konstruktionssatz (obere Seite)

- **Frage:** Welche Verfahren für ⟨3,2,m⟩ kommen mit weniger als 5m Produkten aus, und wie klein wird R/m nach oben?
- **Bester Stand:**
  - 5m − ⌊m/16⌋ über jedem Körper und 5m − ⌊2m/25⌋ über Körpern mit einem Element außer 0 und 1; im Grenzwertsatz `limit_bounds` L ≤ 54/11 für solche Körper: **geprüft (B-043)** (Übergabe, Nachtrag 14.12.2026, 13:45 Uhr).
  - Zertifikate F27 (⟨3,2,25⟩ mit 123), F40 (⟨3,2,37⟩ mit 182) und F108 (⟨3,2,99⟩ mit 486) über mehreren Körpern: **gerechnet**, vom Begleitchat mit eigenen Prüfern nachgerechnet (Übergabe, Stand 13.12.2026, 7:30 Uhr).
  - Konstruktionssatz (Kernsatz, Sätze A, B, F): **Lean in der Erkundung** (`steigung-150-31/lean/paket-kernsatz/`, Etappen 1 bis 3). Satz SQ (Sternquotient): **gegengelesen durch Antigravity**, nicht in Lean.
  - Folgerung 54/11: **Lean in der Erkundung** (`steigung-150-31/lean/paket-5411/`); die Schranke L ≤ 54/11 steht auch in `limit_bounds` (B-043).
- **Maßgebliche Dateien:**
  - `erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md` (§§1 bis 30, Verlauf und Zertifikate)
  - `erkundung/steigung-fuenf/pappus/chatgpt-kernsatz-sternquotient.md`
  - `erkundung/steigung-150-31/lean/paket-kernsatz/`
  - `erkundung/stufe16/eintragstext-pappus.md`
  - `erkundung/steigung-fuenf/pappus/chatgpt-pappus-g2.md`
- **Offen:**
  - SQ in Lean (Kernsatz Etappe 4); ein möglicher zweiter Eintrag zum Konstruktionssatz (Übergabe, „Nebenstränge“).
  - G2 unter ℓ = 14: bei ℓ = 13 nichts gefunden, das ist kein Ausschluss (Übergabe, Stand 12.12.2026).
  - Berichtigung von `review.notes` als neue Version der Palomar-ID (`erkundung/stufe16/yaml-korrektur/`).
- **Sackgassen:**
  - Barrieren der Konstruktion, keine Untergrenzen: C7-Kopien bei m = 21 (`pappus/chatgpt-c7-barriere-m21.md`), 21-Term-Kern bei m = 22 (`pappus/chatgpt-pappus-m22-barriere.md`), F108-Rahmen (`pappus/chatgpt-f108-rahmenbarriere.md`).
  - Ein-Punkt-Randkopplung, geparkt auf Entscheidung von Justus (`pappus/begleitchat-lesenotiz-gemeinsamer-schnitt.md`).
  - Kein Eintrag in `versuche/`.

### 1.4 Dichte Blöcke und 𝔐-Schranken

- **Frage:** Wie weit kommen Blockkonstruktionen in der Klasse 𝔐 (N_c = M|_{Ω_c}, Definition in `pappus/claude/fable-dichte-bloecke-codes.md`), gemessen an θ = δ/e mit 5r = 24m + δ?
- **Bester Stand (alles Prosa):**
  - Vollrang-Schranke 69/14 in 𝔐; darunter braucht man Punkte kleinen Rangs (Fable, Lesenotiz §2 und §3).
  - Satz K (Minimalabstand ≥ 8) und Satz L (ℓ ≥ 14 bei e = 2 in 𝔐): **gegengelesen durch ChatGPT**, tragen mit lokalen Reparaturen (Lesenotiz §14, §15).
  - Satz W (ℓ ≥ 6e bei Koordinaten-Geradenräumen): **gegengelesen durch ChatGPT**, trägt mit Reparatur beim Vierfachpunkt; Farb- und Sichtbarkeitsaussagen folgen nicht allgemein (`pappus/chatgpt-gegenlesung-fable-satz-w.md`).
  - Über F₂ in der Teilklasse 𝔎*: θ ≥ 11/2, also 79/16 dort scharf (`pappus/chatgpt-f2-schranke.md`, **nur Prosa**; Skripte reproduziert, §3 nicht gegengelesen).
  - Geradenkomponenten-Schranke (GKS): **gegengelesen durch Gemini** (Lesenotiz §12).
- **Maßgebliche Dateien:**
  - `erkundung/steigung-fuenf/pappus/claude/fable-dichte-bloecke-codes.md`
  - `erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-fable-dichte-bloecke.md`
  - `erkundung/steigung-fuenf/pappus/claude/fable-schranke-14.md`
  - `erkundung/steigung-fuenf/pappus/claude/fable-jenseits-k.md`
  - `erkundung/steigung-fuenf/pappus/chatgpt-f2-schranke.md`
- **Offen:** „54/11 in ganz 𝔐 (Farbargument nötig)“ (Übergabe, Stand 13.12.2026, 7:30 Uhr); 𝔎*-Schranke in ganz 𝔐; Fortsetzung T-3 (schräge Geradenräume); Vierfachstern auf Hesse (vier Terme durch einen Wendepunkt, B1 genau bei abweichendem Doppelverhältnis), ob daraus ein Kern mit x = 0 wird (`steigung-fuenf/claudecode-hesse-superatom.md`, **nur Prosa**).
- **Sackgassen:** Q11 (schräge Geradenräume) scheitert an den Farben (Übergabe, 13.12.2026). Hesse-Superatom: im Koordinatenbild ausgeschlossen (Satz W, mindestens sechs Geraden je Atom), freie Suche ohne Gewicht, weil sie die bekannten Kerne nicht wiederfindet (`versuche/V-H1-hesse-superatom-suche.md`).

---

## 2. m = 9 (A₉)

- **Frage:** Gilt R_K(⟨3,2,9⟩) = 45 über jedem Körper, also auch im Fall A in Charakteristik 2?
- **Bester Stand:**
  - Bei 2 ≠ 0: `rank_three_two_nine_eq_45`, **Lean in der Erkundung** (`steigung-150-31/lean/paket-8/`, LOG Zeile 1492).
  - Über jedem Körper: `MatMulRank.rank_three_two_nine_eq_all` mit `noCaseA_charTwo`, **Lean in der Erkundung** (Paket O, PR #1094, nur Standardaxiome; Kette der Pakete A bis O).
  - Prosa-Grundlage: globaler Starrheitssatz, **gegengelesen durch Neon** und **durch Fable** (§4).
- **Maßgebliche Dateien:**
  - `erkundung/steigung-150-31/lean/paket-a9-o/bericht-a9-o.md`
  - `erkundung/char2-allgemein/claude/codex-astra-a9-lean-bauplan.md`
  - `erkundung/char2-allgemein/claude/chatgpt-a9-globaler-starrheitssatz.md`
  - `erkundung/steigung-150-31/lean/paket-a9-module.txt`
  - `erkundung/fable-char2/` (Fall A, Normalform N1 bis N6)
- **Offen:** keine Prüfung nach Abschnitt 5, kein Eintrag. Die Übergabe (13.12.2026) nennt einen späteren Eintrag als Möglichkeit; Entscheidung bei Justus. `lage-n2m.md` führt Fall A noch als offen (Stand 06.12.2026).
- **Sackgassen:**
  - Koeffizientenspann bei ρ = 3: `versuche/V-C4-a9-koeffizientenspann.md`.
  - Schnittzahlweg und lokale Rechnersuche ohne Fund: `erkundung/char2-fallA/` (kein Eintrag in `versuche/`).
  - Gröbner direkt, Korang-Fallarbeit, Toeplitz-Ränge, frühere ρ = 3-Läufe (Übergabe, Stand 09.12.2026). Sättigung allein, Substitution m = 9 → 8 (`lage-n2m.md`).

## 3. A₁₀, A₁₁ und m = 12

- **Frage:** Gibt es Verfahren der Länge 5m − 1 für m = 10 und 11 (Restprofile A, B, C, E nach `char2-allgemein/chatgpt-restprofile-9-11.md`) und eines der Länge 59 für m = 12?
- **Bester Stand (alles Prosa, keine Rangaussage):**
  - m = 10 bei 2 ≠ 0: A₁₀ ist das einzige verbliebene Profil (Lesenotiz `begleitchat-lesenotiz-a10-m12.md`). Regulärer Dreipunktbereich ohne Sondergerade (R3-0): laut `chatgpt-a10-chart-landkarte.md` im Erkundungssinn gegengelesen. Zwei einfache Sondergeraden: §3 (D1 bis D3) **gegengelesen durch Neon**; Modell aus §5.2 von Claude Code unabhängig nachgebaut (**gerechnet**); die Herleitung des Modells aus der Geometrie ist nicht geprüft.
  - Astra Runde 1 (#1418, **nur Prosa**, `char2-allgemein/codex-astra-a10-a11.md`): B₁₀ fällt in Charakteristik 2; A₁₀ bei L = 17 ohne Geradenlage-Fälle, reine Träger dreipunktig; B₁₁ eingeengt. Runde 2 auf A₁₀ vergeben.
  - m = 10 in Charakteristik 2: A₁₀ und B₁₀ offen; B₁₀ bei Δ_A = 2 ausgeschlossen (**gegengelesen durch Claude Code**, `lage-n2m.md`).
  - m = 11: Rang-eins-Zweig von A₁₁ ausgeschlossen (A11-R1, **gegengelesen durch Neon**); reduzibler Rang-zwei-Typ offen; A₁₁ ruht (LOG, Zeile 5835). E₁₁ bei Δ_A ≤ 1 ausgeschlossen (**gegengelesen durch Antigravity**), Δ_A ≥ 2 offen. In Charakteristik 2 zusätzlich B₁₁, C₁₁ offen (`lage-n2m.md`).
  - m = 12: Defektreduktion auf 9 Restprofile (Charakteristik 2) bzw. 8; kein 59er-Verfahren gefunden (**nur Prosa**, geparkt).
- **Maßgebliche Dateien:**
  - `erkundung/char2-allgemein/chatgpt-a10-chart-landkarte.md`
  - `erkundung/char2-allgemein/chatgpt-a10-zwei-sondergeraden-global.md`
  - `erkundung/char2-allgemein/begleitchat-lesenotiz-a10-nachbau-landkarte.md`
  - `erkundung/char2-allgemein/claude/chatgpt-a11-operatorstarrheit.md`
  - `erkundung/chatgpt-m12-defektreduktion.md`
- **Offen:** Gegenlesung von NEU §4 und §5.1 bis 5.2 durch ein Nicht-Claude-Modell, danach die Brücke von (9,0) auf (8,1) (Landkarte §5). Mehrfach belegte Sondergeraden, K₀ ≠ 0, singuläre Punkte, ganz Charakteristik 2. Vorschlag des Begleitchats: A₁₀ vor m = 12.
- **Sackgassen:**
  - Diagonalkern durch konstanten Rang drei: `versuche/V-Q1-diagonalkern-rang-drei.md`.
  - δ-Lemma an Strassen-Blöcken: `versuche/V-Q2-kleinstfall-strassen-bloecke.md`.
  - Moduldefekt η durch d beschränken: `versuche/V-M3-moduldefekt.md`.
  - Profilaufzählung A₁₀, A₁₁ in Charakteristik 2: Filter P streicht ohne Blockkopplung nichts (Übergabe, Stand 09.12.2026).

## 4. Charakteristik 2

- **Frage:** Wo unterscheiden sich die Schranken für ⟨3,2,m⟩ in Charakteristik 2 und über F₂ von denen bei 2 ≠ 0?
- **Bester Stand:**
  - Untergrenze 165/34 gilt über jedem Körper, 1626/335 nur bei 2 ≠ 0; Obergrenze 5m − ⌊m/16⌋ gilt über jedem Körper, 5m − ⌊2m/25⌋ und 54/11 nur mit einem Element außer 0 und 1: **geprüft (B-043)**. Yang + 1 ab m = 12 über jedem Körper: **geprüft (B-040)**.
  - m = 9 in Charakteristik 2: **Lean in der Erkundung** (Strang 2).
  - Über F₂: 79/16 scharf in 𝔎* (Strang 1.4, **nur Prosa**); Spektralprinzip bei n = 3 gibt über F₂ nur 135/28, keine Körpertrennung (Strang 8).
  - Kern m = 24, ℓ = 25: über F₂ kein Rahmen, über F₄ offen (Übergabe, „Steigung 5“).
- **Maßgebliche Dateien:**
  - `erkundung/char2-allgemein/bestandsaufnahme.md`
  - `erkundung/fable-char2/`
  - `erkundung/char2-fallA/`
  - `erkundung/steigung-fuenf/pappus/chatgpt-f2-schranke.md`
  - `erkundung/steigung-fuenf/claudecode-kern-24-f4.md`
- **Offen:** B₁₀, B₁₁, C₁₁, E₁₁ (Strang 3); Gegenlesung von §3 in `chatgpt-f2-schranke.md`; Kern 24 über F₄; ⟨4,2,5⟩ in Charakteristik 2 zwischen 32 und 33 (Strang 6).
- **Sackgassen:** `versuche/V-Q1-diagonalkern-rang-drei.md`, `versuche/V-Q2-kleinstfall-strassen-bloecke.md`, `versuche/V-Z2-kappe-zwei-v.md`; Schnittzahlweg in `char2-fallA/` (ohne Eintrag in `versuche/`).

## 5. Yang + 1 für ⟨n,2,m⟩, Quadrat und Rechteck

- **Frage:** Gilt R_K(⟨n,2,m⟩) ≥ (n+2)m + n − 2 für m ≥ n ≥ 5 über jedem Körper, also ein Produkt über Yang?
- **Bester Stand:**
  - Quadrat, R ≥ n² + 3n − 2 für n ≥ 5: **Lean in der Erkundung** (`n2n/lean/paket-quadrat/`, Hauptsatz `square_rank_ge`, nur Standardaxiome, Aussagen-Abgleich nur lokal). Prosa von ChatGPT, **gegengelesen durch Opus** (PR #1116, #1117).
  - Rechteck, m > n ≥ 5: **Lean in der Erkundung** (`n2n/lean/paket-rechteck/`, Satz `rectangle_rank_ge`, PR #1159); Prosa **gegengelesen durch Opus** (PR #1126), dazu zwei unabhängige ChatGPT-Läufe.
  - Zusammen mit n = 4 (m = 4: B-034; m = 5: `n425_rank_ge_final`, #1242; m ≥ 6: `n4_rank_ge_six`) gilt Yang + 1 für alle m ≥ n ≥ 4 **in Lean in der Erkundung**, verteilt auf vier Sätze; Bündelsatz `yang_plus_one_all` (für alle 4 ≤ n ≤ m) **in Lean in der Erkundung** (`n2n/lean/paket-buendel/`, #1246); Aussagen-Abgleich durch ChatGPT bestanden: genau Yangs Satz 2 plus eins in seinem ganzen Bereich (`n2n/chatgpt-aussagenabgleich-buendel.md`). Symmetrische Fassung für alle n, m ≥ 4 in Lean (`n2n/lean/paket-buendel-astra/BundleSymmetric.lean`, Codex/Astra, #1249). Scharf an zwei Stellen: ⟨4,2,4⟩ = 26 und ⟨4,2,5⟩ = 32 bei Charakteristik ≠ 2 (`n2n/codex-astra-buendel.md`); die Obergrenze ist **Lean in der Erkundung** (`n2n/lean/paket-425-obergrenze/`, Satz `rank_four_two_five_eq_32`, #1255). Zweiter Aussagen-Abgleich durch Antigravity bestanden (`n2n/antigravity-abgleich-buendel.md`, #1253). Charakteristik 2 (32 oder 33): ChatGPT (`n2n/chatgpt-425-char2.md`, **nur Prosa**) findet ≥ 33 nicht; das AlphaEvolve-Verfahren hat ein Hindernis gegen jede Reduktion nach Charakteristik 2 (gemischte Spur tr(M₂M₅) = 1/2, vom Begleitchat nachgerechnet), das gilt aber nur für seine Bahn; Profilliste bei Länge 32 nicht gegengelesen. Geparkt.
  - Katalogabgleich (78 Formate bis 16): kein Gegenzeuge (**gerechnet** in Stichproben).
  - Fall n = 4: R(⟨4,2,4⟩) = 26 **geprüft (B-034)**; die Kette greift dort nicht (Lesenotiz `n2n/begleitchat-lesenotiz-allgemein.md`). Für ⟨4,2,m⟩ allgemein: Dossier `n2n/dossier-n4-yang-plus-eins.md`; Zweikernbarriere (I1, P7, K5) schließt bei Länge 6m + 1 die Profile δ = 0, ρ ≤ 4 für m ≥ 6 aus (`n2n/chatgpt-n4-abstieg.md`, vom Begleitchat nachgerechnet, **gegengelesen durch Neon**: trägt, `n2n/antigravity-gegenlesung-zweikern.md`, PR #1167); Mehrkernschranke dim(𝒜 ⊙ b(D)) ≥ s + 5, scharf ohne (R) (`n2n/chatgpt-n4-mehrkern.md`, vom Begleitchat nachgerechnet); Gleichheitsfamilie δ = 0, ρ = 5 für alle m ≥ 8 ausgeschlossen (`n2n/chatgpt-n4-gleichheitsfamilie.md`, vom Begleitchat nachgerechnet, **gegengelesen durch Neon**: trägt, PR #1171); Gleichheitsfall dim D = m − 5 bei δ ≥ 1 für m ≥ 7 ausgeschlossen (`n2n/chatgpt-n4-gleichheitsfall-delta.md`, Matrixbüschel, vom Begleitchat nachgerechnet); **gegengelesen durch Neon**: trägt, PR #1173); Fast-Gleichheitsfall dim D = m − 6 für m ≥ 8 ausgeschlossen (`n2n/chatgpt-n4-fastgleichheit.md`, vom Begleitchat nachgerechnet); Büschelschranke δ ≤ 2 (Begleitchat, `n2n/begleitchat-lesenotiz-n4-fastgleichheit.md`, nicht gegengelesen); δ = 2 ausgeschlossen, also δ ≤ 1 (`n2n/chatgpt-n4-delta-zwei.md`, gemischter Büschelkoeffizient, vom Begleitchat nachgerechnet); daraus Kettenschluss R(⟨4,2,8⟩) ≥ 50 und R(⟨4,2,9⟩) ≥ 56 (**gegengelesen durch Neon**: alle Glieder, PR #1177); kleine Kerne bei m = 6, 7 ausgeschlossen (`n2n/chatgpt-n4-kleine-kerne.md`, vom Begleitchat nachgerechnet), also R(⟨4,2,6⟩) ≥ 38, R(⟨4,2,7⟩) ≥ 44 (**gegengelesen durch Neon**, PR #1179; `n2n/begleitchat-lesenotiz-n4-kleine-kerne.md`); Literaturwache ohne Vorrang und ohne Gegenbeleg (`n2n/chatgpt-literaturwache-n4.md`); jedes Glied der Kette m = 6 bis 9 ist von Neon gegengelesen, eine zusammenhängende Fassung fehlt (`n2n/begleitchat-lesenotiz-n4-literaturwache.md`); Obergrenzen laut Lille 39, 45, 51, 58; Gesamtlesung der Beweisfassung durch Fable: trägt (PR #1183); m ≥ 10 durch ein gleichmäßiges Argument (`n2n/chatgpt-moonshot-n4-alle-m.md`, vom Begleitchat nachgerechnet, reicht laut `n2n/begleitchat-lesenotiz-moonshots.md` für δ = 0 ab m = 6 und δ = 1 ab m = 8; **gegengelesen durch Fable**: trägt, PR #1187, nicht unabhängig von der Gesamtlesung; alles hängt an (I1), (P5) ohne Spielraum); Lean Etappe 1 (QS), (I1), (P7), (P_s), (K5) und Etappe 2 (Basiswahl mit festem x₀, U = Y/D, (S_t), (Zahl), Kopplung bis (P5)): **Lean in der Erkundung** (`n2n/lean/paket-n4/`, PR #1192, #1199, Actions grün); Etappe 3 (Büschel, (Def), (BS), δ ≤ 1, #1213) und Etappe 4: **m ≥ 10 vollständig in Lean** (`N4Large.lean`, Satz `n4_rank_ge`, #1219, ohne Yangs Satz 2); Etappe 5: **m = 6 bis 9 in Lean** (`N4Small.lean`, #1222), zusammen `n4_rank_ge_six`: 6m + 2 ≤ R_K(⟨4,2,m⟩) für alle m ≥ 6 (**Lean in der Erkundung**); gerechnet am generischen Punkt, dessen Normalform nicht die K(z)-Normalform der Prosa ist, s, ρ, l, h, δ können abweichen; trägt nur, wenn alle Etappen am generischen Punkt bleiben (`bericht-etappe-2.md` §5); Etappen 3 bis 6 offen; Polynommodell (Fable, `fable-grundfragen.md` §3.6) bei Grad 1 als echte Zerlegung ⟨4,2,4⟩ mit 26 und s = 1 (`n2n/chatgpt-zweite-familie.md`); verletzt keinen Eingang der vier n2n-Texte, die fehlende Bedingung muss aus W, den Ableitungsgleichungen, der Normalisierung oder der z-Gestalt kommen (`n2n/opus-polynommodell-abgleich.md`, **gerechnet**); Grad 2 (⟨4,2,10⟩, Länge 62) weder gefunden noch ausgeschlossen: mit konstanter Identifikation unmöglich, sonst notwendige Bedingungen an Quartikbudget und Mischrang, Gitterkandidat fällt (`n2n/chatgpt-grad-zwei.md`; §1, §3.1, §3.2 **gegengelesen durch Neon**: (V) trägt mit Reparatur, Satz 2 und (Q4) tragen, `n2n/antigravity-gegenlesung-grad-zwei.md`; übrige Teile **nur Prosa**; `n2n/begleitchat-lesenotiz-grad-zwei.md`); vierte Gleichung: weitere notwendige Bedingungen (E4), (RE4), (S4), (Z2), kein Ausschluss (`n2n/chatgpt-grad-zwei-vierte-gleichung.md`, **nur Prosa**, §§2 bis 3 vom Begleitchat nachvollzogen; §4 und §5 **gegengelesen durch Neon**: tragen, `n2n/antigravity-gegenlesung-vierte-gleichung.md`); Entscheidung durch Rechnung und Beweis an Codex mit Astra 6.3 beauftragt (`n2n/auftrag-codex-astra-grad-zwei.md`); Abstieg um sechs Produkte offen; Rest fast ganz bei δ ≥ 1.
- **Maßgebliche Dateien:**
  - `erkundung/n2n/chatgpt-allgemeiner-gemeinsamer-kern.md`
  - `erkundung/n2n/lean/paket-quadrat/`
  - `erkundung/n2n/chatgpt-rechteck-dreierkette.md`
  - `erkundung/n2n/claude/nachtrag-rechteck-dreierkette.md`
  - `erkundung/n2n/begleitchat-lesenotiz-opus-gegenlesung.md`
- **Offen:** Gegenlesung durch ein Nicht-Claude-Modell; Zitationslisten zu Yang (Strang 11). n = 4: unabhängige Lesung von (I1); Lean-Etappen ab 2; Grad 2: nach Astra (`n2n/grad-zwei-astra/bericht.md`, #1203; **gegengelesen durch Opus**: trägt, `n2n/opus-gegenlesung-grad-zwei-astra.md`, #1208) ist das Modell keine echte Zerlegung, auch bei ⟨3,2,6⟩, nur innerhalb des Modells; Länge 62 bei echten Zerlegungen: Zweig mit innerem Rückkehrkern D₀ ≠ 0 erzwingt (V) und fällt mit Astra, also h ≤ 30 − 4s; Zweig D₀ = 0: 238 Profile (`n2n/chatgpt-laenge-6m2-m10.md`); Dualspalt ≤ Yang-Schlupf (DS) (`n2n/chatgpt-moonshot-4210.md`, **gegengelesen durch Opus**, #1226); alle 139 Profile mit Schlupf 0 ausgeschlossen (`n2n/chatgpt-4210-gesaettigt.md`, **gegengelesen durch Opus**: trägt, `n2n/opus-gegenlesung-4210-gesaettigt.md`, #1229); alle 75 mit Schlupf 1 ausgeschlossen: 73 in `n2n/chatgpt-4210-schlupf-eins.md` (**gegengelesen durch Opus**: trägt, `n2n/opus-gegenlesung-4210-schlupf-eins.md`, #1238), die letzten zwei in `n2n/chatgpt-4210-rho7.md` (**gegengelesen durch Opus**: trägt, `n2n/opus-gegenlesung-4210-rho7.md`, #1244); von 24 mit Schlupf 2 fallen 10 (`n2n/chatgpt-4210-schlupf-zwei.md`, **gegengelesen durch Opus**: trägt, `n2n/opus-gegenlesung-4210-schlupf-zwei.md`, #1251), von den 14 fallen 8 (`n2n/chatgpt-4210-rest14.md`, **gegengelesen durch Opus**: trägt, `n2n/opus-gegenlesung-4210-rest14.md`, #1261; die neuen Ausschlussgründe hängen nicht am Filter, ohne Filter blieben 21 statt 42); die letzten 6 fallen nach `n2n/chatgpt-4210-rest6-kopplung.md` (gekoppelte Konduktoren nach Peng–Wu, Konduktorkette und linearer Kneser-Satz; **gegengelesen durch Opus**: trägt, `n2n/opus-gegenlesung-4210-rest6.md`, #1267; die drei Kernschritte (DM), (PW\*)/(E0)/(E1) und (K7) hat Astra unabhängig gelesen: tragen, auch in Charakteristik 2, `n2n/codex-astra-gegenlesung-4210-rest6.md`, #1271). **Kettenprüfung durch Opus** (`n2n/opus-kette-4210-63.md`, #1269): Die 22 Glieder schließen lückenlos. (Vel) und Lemma 1 sind keine Glieder. Die bis dahin ungelesenen Filterglieder in `n2n/chatgpt-laenge-6m2-m10.md` §2 (δ ≤ 3, (B+), Bildgeradeninvarianz, (C+) zweite Ungleichung) hat Opus gegengelesen: tragen. Damit gilt **R(⟨4,2,10⟩) ≥ 63 über jedem Körper, gegengelesen** (Yang + 2; Obergrenze 64 bei 2 ≠ 0). **Unabhängige Lesung durch Antigravity**: Die Glieder G7, G8 und G15–G21 tragen (`n2n/antigravity-kette-4210-teil1.md` bis `teil9.md`, #1278, #1279). Damit hat jedes nötige Glied einen Leser außerhalb von ChatGPT und Claude oder ist Lean bzw. Skript. Es gibt kein Lean für die Kette. **Länge 63** (Moonshot, `n2n/chatgpt-4210-laenge63.md`, **nur Prosa**): Der Grundfilter lässt 1.133 Profile zu, nach den übertragbaren Werkzeugen bleiben 576. Die Konduktorkette überträgt sich exakt, das Kriterium K63 streicht aber nur 75 Zustände und kein ganzes Profil. Offen sind der voll gesättigte Zweig und alles mit Δ ≥ 3. **Filter geprüft durch Opus** (`n2n/opus-laenge63-filter.md`, #1283): Die unabhängige Neuzählung stimmt, die Übertragung trägt, und der Filter ist nicht zu scharf. Offen ist, ob die Rechteckanalyse (KT) auch bei δ = 3, 4 gilt; davon hängen 17 Profile ab. Schlupf 0: 25 → 15 über (K9), nach dem gilt: konstanter Produktdualraum und j > 0 ⟹ ρ ≥ 9 (`n2n/chatgpt-4210-laenge63-schlupf0.md`, **nur Prosa**). Pausiert; **Familie ⟨4,2,m⟩ bei Länge 6m + 2** (Opus, `n2n/opus-familie-4m-yang2.md`, #1289, Bestandsaufnahme ohne Beweise): Für m = 11–14 bleiben unter D₀ = 0 nur 5, 2, 1 und 0 Profile. Ab m = 16 schließen die übertragbaren Tests allein (gerechnet bis m = 200). Bei m = 6, 7, 8 wäre Yang + 2 exakt, weil die Obergrenze 6m + 3 ist. Bei m = 5 und 2 ≠ 0 scheidet Yang + 2 aus. **Einheitlicher Satz** (ChatGPT, `n2n/chatgpt-familie-4m-einheitlich.md`, **nur Prosa**, Zahlen vom Begleitchat nachgerechnet, `n2n/begleitchat-lesenotiz-familie-4m.md`): R(⟨4,2,m⟩) ≥ 6m + 3 für alle m ≥ 16 über jedem Körper, ohne D₀-Annahme und ohne (HK). Kern: Schlupf υ ≤ 2 ab m = 15, (PZ+) in m-Form mit einer Scheibenwahl ε ≤ υ, daraus 2m ≤ 32 − 5δ + υ; m = 16 und 17 von Hand. Offen bleiben m = 11 bis 15. **Gegengelesen durch Opus** (`n2n/opus-gegenlesung-familie-4m.md`, #1295): trägt, ohne Reparatur. Mit genau den Bedingungen des Berichts bleiben bei m = 11 bis 15 noch 32, 19, 8, 4 und 1 Profile; bei m = 15 nur (8, 17, 21, 0, 7). Es fällt nach ChatGPT (`n2n/chatgpt-4215-letztes-profil.md`, **nur Prosa**): (HK) gibt dim D₀ ≥ 4, die Mehrkernschranke auf D₀ gibt dim A b(D₀) ≥ 9 > 7 = dim b(D). Also R(⟨4,2,15⟩) ≥ 93. Dieselbe Regel streicht bei m = 11 bis 14 die Restlisten auf 24, 13, 4 und 2 (Begleitchat, `n2n/begleitchat-hk-teilraum/`). **Gegengelesen durch Opus** (`n2n/opus-gegenlesung-4215.md`, #1301): trägt; Regel und Programm bestätigt, unabhängig nachprogrammiert. Damit R(⟨4,2,m⟩) ≥ 6m + 3 für alle m ≥ 15. Nach ChatGPT fallen auch m = 14 (`n2n/chatgpt-4214-rest.md`) und m = 13 (`n2n/chatgpt-4213-rest.md`), **nur Prosa**: Konduktorkette aus Rest 6 eine Stufe tiefer bis E₄, freie Rückkehr bei Schlupf 0, bei m = 13 eine konstante Scheibe mit vollem Sternrang bei Schlupf 1. Damit Yang + 2 für m = 10 und alle m ≥ 13, falls die Gegenlesung (Opus) trägt. **Gegengelesen durch Opus** (`n2n/opus-gegenlesung-4213-4214.md`, #1306): beide tragen, ohne Reparatur. m = 12 fällt nach ChatGPT (`n2n/chatgpt-4212-rest.md`, **nur Prosa**): alle 13 Profile, neu sind eine feste Bildebene bei δ = 2 mit einem A-invarianten Konduktor und ein Trägerargument bei Schlupf 1; **Gegengelesen durch Opus** (`n2n/opus-gegenlesung-4212.md`, #1309): trägt. m = 11 fällt nach ChatGPT (`n2n/chatgpt-4211-rest.md`, **nur Prosa**): alle 24 Profile, mit denselben Werkzeugen; bei einem Profil ist γ = 1 nicht ausgeschlossen, die Kette läuft ohne γ = 0. **Gegengelesen durch Opus** (`n2n/opus-gegenlesung-4211.md`, #1311): trägt. **Stand: R(⟨4,2,m⟩) ≥ 6m + 3 für alle m ≥ 10, über jedem Körper, gegengelesen** (m = 10 über die Kette G1–G22, m ≥ 11 über Familie und Restberichte). Offen m = 6–9. **Bestandsaufnahme durch Opus** (`n2n/opus-restlisten-4m-klein.md`, #1312, mit Programm): nach allen gegengelesenen Zahlentests 66, 56, 49, 38 Profile bei m = 6, 7, 8, 9; zu einem vorhandenen Muster passen 12, 18, 22, 23. Lemma 1 (υ ≤ 2) gilt für s ≥ 2 bei jedem m; Schlupf 3, 4 tritt nur bei m = 6, 7 mit s ≤ 1 auf, dort fehlen ein Ersatz für Lemma 2, ein Schluss ohne Sättigung und ein Ersatz für (P5). Neue Werkzeuge fehlen vor allem für den konstanten Zustand bei 4s ≤ m. m = 8 und 9 in je vier ChatGPT-Pakete geteilt (`n2n/auftrag-chatgpt-4m-pakete.md`). Zurück (ChatGPT, **nur Prosa**): A9-3, A9-4, A8-3, A8-4 fallen ganz (`n2n/chatgpt-4m-paket-a9-3.md` usw.), 21 von 38 bzw. 21 von 49 Profilen. Neu sind ein Teilkernargument mit (P7), die Rangschranke der Bildebene auch bei j = 2 und eine Kurzkettenbarriere. A9-1 fällt ebenfalls (`n2n/chatgpt-4m-paket-a9-1.md`, **nur Prosa**): neue Wurzel-Starrheit für konstantes R_z und eine Kommutationsschranke im Randfall von (Q20). A9-2, A8-1, A8-2 zurück (**nur Prosa**, `n2n/chatgpt-4m-paket-a9-2.md` usw.), mit neuen Hüllenwerkzeugen (HH, Q20-hull), quadratischer Injektivität auf einer Scheibe (QZ), Ankertransport und einer Zeilenzählung. Offen bleiben 5 Zustände bei m = 9 und 9 bei m = 8 (Lesenotiz). **Gegengelesen durch Opus** (`n2n/opus-gegenlesung-4m-m9.md`, #1317; `n2n/opus-gegenlesung-4m-m8.md`, #1318): trägt in allen Prüfpunkten, ohne Reparatur; Reste wie angegeben. Angriffe auf die Reste vergeben: m = 9 an Opus (`n2n/auftrag-opus-rest-4m-m9.md`), m = 8 an Antigravity (`n2n/auftrag-antigravity-rest-4m-m8.md`). Runde 1 zurück (**nur Prosa**, nicht gegengelesen): m = 9 (`n2n/opus-rest-4m-m9.md`, #1322) offen nur noch (7,11,16,0,2) bei q = 5, 6; m = 8 (`n2n/antigravity-rest-4m-m8.md`, #1321) offen 7 Zustände, neues Lemma (SPEC-t). Runde 2 vergeben (`n2n/auftrag-opus-rest-4m-runde2.md`, `n2n/auftrag-antigravity-rest-4m-m8-konstant.md`). Runde 2 zurück (**nur Prosa**, nicht gegengelesen; `n2n/opus-rest-4m-runde2.md`, #1324, Scheibenlemma SJ; `n2n/antigravity-rest-4m-m8-konstant.md`, #1325, Eigenwerttechnik): offen bei m = 9 nur (7,11,16,0,2) bei q = 6; bei m = 8 (7,10,16,0,1) und fünf Zustände mit ρ = 6. Runde 3 über Kreuz vergeben (`n2n/auftrag-opus-rest-4m-runde3.md`, `n2n/auftrag-antigravity-rest-4m-m8-rho6.md`). Runde 3 zurück (#1328, #1329, nicht gegengelesen): nur Teileinschränkungen; beide scheitern an der Lücke zwischen R_z und der Hülle R⁺. Gegenlesung über Kreuz vergeben (`n2n/auftrag-antigravity-gegenlesung-opus-rest-4m.md`, `n2n/auftrag-opus-gegenlesung-antigravity-rest-4m.md`). Parallel: Astra über Codex auf die gemeinsame Hürde (`n2n/auftrag-codex-astra-rest-4m.md`). Gegenlesungen über Kreuz zurück: Antigravity liest Opus (#1332, trägt mit Reparatur; erste Lesung außerhalb von Claude), Opus liest Antigravity (#1333, trägt); offen danach m = 9 ein, m = 8 sechs Zustände. **Astra** (`n2n/codex-astra-rest-4m.md`, #1334, **nur Prosa**, nicht gegengelesen): alle sieben fallen, also 6m + 3 auch bei m = 8, 9. **Gegengelesen durch Opus** (`n2n/opus-gegenlesung-astra-rest-4m.md`, #1336) **und Antigravity Neon** (`n2n/antigravity-neon-gegenlesung-astra-rest-4m.md`, #1337), unabhängig: trägt mit Reparatur, beide finden und reparieren dieselbe Lücke im Zähllemma. Damit in Prosa R(⟨4,2,m⟩) ≥ 6m + 3 für alle m ≥ 8 über jedem Körper; bei m = 8 exakt 51. Offen: Neon-Lesung der drei Opus-Restberichte (bisher außerhalb von Claude nur Hydrogen); m = 6, 7. Für m = 6, 7: Vorsortierung durch Opus vergeben (`n2n/auftrag-opus-vorsortierung-4m-m6-m7.md`), danach Astra (Wunsch von Justus). Neon-Lesung der Opus-Restberichte (#1340): trägt, damit Kette m = 8, 9 außerhalb von Claude gelesen. Vorsortierung zurück (`n2n/opus-vorsortierung-4m-m6-m7.md`, #1341): offen 125 bzw. 85 Zustände; Astra Paket A und B, Opus SAT2 vergeben; zurückgestellt SAT2-open, UNSAT2, Δ ≥ 3 (fehlende Grundwerkzeuge). Erste Runde zurück (**nur Prosa**, nicht gegengelesen): SAT2 ganz (#1343), Paket B je 24/29 (#1345), Paket A 16/27 und 8/11 (#1346); offen rund 20 Zustände plus Zurückgestelltes. Astra meldet: die allgemeine Schranke e ≤ 1 bei γ = 1, dim S = 2 aus der Vorsortierung ist unbegründet; ihre Verwendung bei m = 8, 9 ist zu prüfen. Reste an Antigravity Neon vergeben (`n2n/auftrag-antigravity-rest-4m-m6-m7.md`). Gerüst einer Beweisfassung 6m + 3 für m ≥ 8 an Opus vergeben (`n2n/auftrag-opus-beweisfassung-4m-geruest.md`). Werkzeuge für allgemeines n (`n2n/opus-werkzeuge-n2m-allgemein.md`, #1348): ⟨5,2,5⟩ zwei Zustände fallen (ZF, nur Prosa), Rest (b) 10, (c) 12; A₁₀ kein Ausschluss. Antigravity zu den Resten m = 6, 7 (#1351, nicht gegengelesen): 7/24 fallen, offen 17. Gerüst einer Beweisfassung für m ≥ 8 (`n2n/opus-beweisfassung-4m-geruest.md`, #1350): Vereinfachungsvorschläge S1–S9, Lesebedarf L1–L16; L13: Gilt die Obergrenze 51 bei m = 8 über jedem Körper, ist ungeprüft. Angriffe auf m = 6, 7 pausiert; gebündelte Gegenlesung über Kreuz vergeben (`n2n/auftrag-antigravity-gegenlesung-4m-m6-m7.md`, `n2n/auftrag-opus-gegenlesung-4m-m6-m7.md`). Opus-Lesung zurück (#1358): trägt; offen 66 bzw. 31 Zustände, davon 11 bzw. 6 aus den Paketen. Neon-Lesung zurück (#1359): trägt mit Reparatur; damit über Kreuz gegengelesen. Statt weiterer Fallrunden: Werkzeugauftrag an Astra für s = 0 bzw. s ≤ 1 (`n2n/auftrag-codex-astra-werkzeug-s0.md`), Prüfsteine ⟨5,2,5⟩ und K0/S1 bei m = 6, 7; Nebenfrage e ≤ 1. Zurück (#1366, nur Prosa): Rechtecklemma (Rang ≥ p + b auf bewegten Rechtecken); ⟨5,2,5⟩ bis auf drei Zustände, m = 6 ein Zustand mehr. **Gegengelesen durch Neon** (#1369): trägt; ⟨5,2,5⟩ offen nur 71, 75, 82/κ2. Für m = 6–9 gelten die Familienwerkzeuge auch, D₀ = 0 folgt dort aus (QS); grobe Restlisten 78, 65, 54, 39 (`n2n/begleitchat-hk-teilraum/ausgabe_klein.txt`), bei m = 6, 7 mit Schlupf 3 und 4, für die Lemma 2 nicht greift. Bei m = 6, 7, 8 wäre Yang + 2 exakt; die Restliste hängt am 238er-Filter (Moonshot §5): alle drei Bedingungen **gegengelesen durch Antigravity** (tragen über jedem Körper; `n2n/antigravity-gegenlesung-profilfilter.md`, #1256, und `n2n/antigravity-profilfilter-bed13.md`, #1260); Obergrenze 64 bei 2 ≠ 0; Steigung über 6 für ⟨4,2,m⟩: keine unbedingte Aussage; bedingt (ZW) 2m ≤ 67e + 72·b_mov, (AS) in jeder Charakteristik, lokales Modell mit (DS) verletzt nur die vierte Gleichung (`n2n/chatgpt-moonshot-steigung-n4.md`, Rechnungen vom Begleitchat nachgerechnet; §2 und §4.1 **gegengelesen durch Opus**: tragen, `n2n/opus-gegenlesung-steigung-n4.md`, #1232). Brückenfrage (Fable, `fable-bruecke-schnitte.md`, #1266, **nur Prosa**): Die gemeinsame Größe für ⟨4,2,m⟩ und ⟨3,3,m⟩ ist der Zeilenraum der Produktsyzygien eines Schnitts. Die Brücke (BR) b₂ ≤ C·e gäbe beide Steigungen, ist aber in jedem Format gleichwertig zur Steigung selbst. Eine schwächere gemeinsame Aussage dieser Bauart gibt es also nicht. In 44 echten Lagen ist b₂ = 0. Astra (`codex-astra-bruecke.md`, #1274, **nur Prosa**): Bei innerer Dimension zwei genügt die Rückkehr in **einer** generischen Richtung. Das verschärft (ZW) zu 2m ≤ 31e + 12b₂. Damit reicht schon die abgeschwächte Brücke b₂ ≤ Ce + δ′m mit δ′ < 1/6. Kalibrierung: bei ⟨2,2,m⟩ direkt b₂ ≤ r − 3m, daraus r ≥ ⌈7m/2⌉. **Gegengelesen durch Opus** (`opus-gegenlesung-astra-bruecke.md`, #1277): §§1–4 tragen. Die abgeschwächte Brücke ist aber zur Steigung ebenso gleichwertig wie (BR); der Gewinn ist nur quantitativ. τ + κ ≤ 6e hängt an Yangs Lemmata 10 und 11, die niemand gelesen hat (wie schon (ZW)). Inzwischen **gelesen durch Antigravity**: Yangs Lemmata 10 und 11 sowie (3) und (11) der Produktvariante tragen über jedem Körper (`n2n/antigravity-yang-lemmata-10-11.md`, #1288). Damit ist diese Abhängigkeit geschlossen. Geparkt.
- **Sackgassen:** kein Eintrag in `versuche/`.

## 6. ⟨4,2,5⟩

- **Frage:** Gilt R_K(⟨4,2,5⟩) ≥ 32 über jedem Körper?
- **Bester Stand:**
  - **Lean in der Erkundung, ohne Hypothese** (15.12.2026): `n2n/lean/paket-425/C425End.lean`, Satz `n425_rank_ge_final` (#1242), aus E1 bis E5 und der bilinearen Schranke; Build in Actions grün.
  - Gesamtfassung von ChatGPT mit L1 und L2: **nur Prosa**, als Ganzes nicht von einem anderen Modell gelesen.
  - Ihre Teile sind **gegengelesen durch ChatGPT** (Fables Teilsymmetrien), **durch Neon** (Satz Z) und **durch Opus** mit Skripten (PR #1137, neun Profile, zwei Darstellungslücken L1, L2).
  - Obergrenze 32 bei Charakteristik ≠ 2 (AlphaEvolve, Nenner 2); in Charakteristik 2 33 (Kauers–Moosbauer, laut Literaturwache).
  - Entscheidung von Justus (14.12.2026): keine Meldung, solange kein Lean-Beweis vorliegt.
- **Maßgebliche Dateien:**
  - `erkundung/chatgpt-425-geschlossene-beweisfassung.md`
  - `erkundung/begleitchat-lesenotiz-425-gesamtfassung.md`
  - `erkundung/claude-425-teilsymmetrien.md`
  - `erkundung/claude-425-pruefung/bericht.md`
  - `erkundung/chatgpt-425-literaturwache-2026-12-14.md`
- **Offen:** Gegenlesung der Gesamtfassung durch ein Nicht-ChatGPT-Modell, Schwerpunkt B2 und C2; für Lean ein Ersatz für die algebraische Geometrie in Satz B; Dots Minorenargument für B2 (`dot-vorschlag-425-b2.md`) **gegengelesen durch Opus**: trägt mit Reparatur (`opus-gegenlesung-425-b2-minoren.md`, #1211; chartfreie Matrix, Resultantenlemma, 29er-Minoren für B3; Lemma-Liste für Lean); Bestandsaufnahme für Lean (`n2n/opus-bestandsaufnahme-lean-425.md`, #1214): 7 bis 10 Sitzungen, Risiko bilineare Schranke in Satz Z; Satz B entfällt über Q1 (**gegengelesen durch ChatGPT**: trägt, `n2n/chatgpt-gegenlesung-q1-425.md`; 5-6b mit dim D = 1 bleibt bei Satz C); R3 gilt. In Lean (`n2n/lean/paket-425/`): bilineare Schranke (#1217) und B2 (#1220, für die Kette nicht mehr nötig). Gerüst E1 (#1224): Endsatz `n425_rank_ge` mit `SatzA425`, `SatzC425` als Hypothesen. Beauftragt: E3 Umnormierung, E5 Satz Z, danach E2 Satz C und E4 Satz A (`n2n/auftrag-opus-lean-425-e*.md`). ⟨4,2,m⟩ allgemein: die Dreierkette greift nur bei ρ = 3, δ = 0, geparkt (`chatgpt-n4-dreierkette-reichweite.md`). Lean-Stand 15.12. mittags: Gerüst E1 (#1224), Satz Z algebraisch E5 (#1231), Umnormierung und Transporter E3 (#1233/#1235), **Lean in der Erkundung**, ohne `sorry`; Satz A E4 (#1240); offen nur Satz C (E2).
- **Sackgassen:** ältere Restfälle aus Stufe 3 (`s3-01-restfaelle-425.md`, `s3-02-restfaelle-425.md`) und Stufe 10 (`s10-06-n4-laenge-6m1.md`; Empfehlung „lohnt nicht“ für ⟨4,2,m⟩ über 6m + 1 hinaus, `STATUS.md`). Kein Eintrag zu ⟨4,2,5⟩ in `versuche/`.

## 7. ⟨5,2,5⟩ bei Länge 38

- **Frage:** Gibt es ein Verfahren der Länge 38 für ⟨5,2,5⟩? Wenn nicht, gilt R ≥ 39 (Yang + 2).
- **Bester Stand:** R ≥ 38 ist der Fall n = 5 von Strang 5 (Lean in der Erkundung); Obergrenze 40 (Hopcroft–Kerr). Bei Länge 38: 82 Profile; Gruppe Q (25 Profile) fällt nach dem Begleitchat mit dem Quadrikenschluss (**nur Prosa**); Dreifachbüschel schließt 10 der 45 T-Profile aus, 47 Profile bleiben (`n2n/chatgpt-moonshot-525.md`, **nur Prosa**); ein abstraktes Modell erfüllt alle Büschelbedingungen in T1 bis T3, es fehlt ein Werkzeug aus der Produktform; V unberührt. Geparkt.
- **Maßgebliche Dateien:**
  - `erkundung/n2n/chatgpt-525-r38-sternprofile.md`
  - `erkundung/n2n/chatgpt-525-gemeinsamer-kern.md`
  - `erkundung/n2n/claude/gegenlesung-525-gemeinsamer-kern.md`
  - `erkundung/n2n/begleitchat-lesenotiz-525.md`
- **Offen:** neue Ideen für T1 bis T3 und V (LOG, 493. Teil). **Wieder aufgenommen am 15.12.:** Die Produktform-Werkzeuge, die bei ⟨4,2,10⟩ alle 238 Profile bei Länge 62 ausgeschlossen haben, wurden auf die 47 Profile übertragen (`n2n/chatgpt-525-werkzeuge.md`, **nur Prosa**). Ergebnis: 28 Profile fallen, 19 bleiben, darunter alle T3. Neu sind Wurzelargumente auf konstanten Hüllen (ROOT+), (Z3-525) und der Hüllenschluss (PAIR+)/(DELTA+). Das abstrakte Modell (Ex) scheitert an der Wachstumsschranke (W5). Offen: 9 T1, 2 T2 und 8 V, darunter 3 V-Profile bei voller Sättigung. **Gegengelesen durch Opus** (`n2n/opus-gegenlesung-525-werkzeuge.md`, #1286): trägt. Alle 28 Ausschlüsse halten, die Restliste ist unabhängig neu berechnet. Eine Verzweigungsbedingung (ID 75, γ = 1) gilt nur bei nichtkonstantem R_z, das ändert die Zählung nicht. Zweite Runde (ChatGPT, **nur Prosa**): T 11 → 4 (`n2n/chatgpt-525-rest-t.md`, offen 10, 52, 63; ID 21 nur in Charakteristik 2), V 8 → 6 (`n2n/chatgpt-525-rest-v.md`, Kegelschnittbarriere (CONE): Ein konstanter Raum mit allen Produktzeilen hat Dimension ≥ 13). Gesamt 10 offen, 9 bei 2 ≠ 0. **Gegengelesen durch Opus** (`n2n/opus-gegenlesung-525-rest-tv.md`, #1292): Beide Berichte tragen, ein drittes Zählprogramm bestätigt die Restliste: 10, 52, 63, 71, 75, 78, 80, 81, 82, dazu ID 21 in Charakteristik 2.
- **Stand 16.12., 16:45:** Nach Astras Rechtecklemma blieben die Zustände 71, 75 und 82/κ2. Neon schließt alle drei über jedem Körper aus (`n2n/antigravity-rest-525.md`, #1377, **nur Prosa**). Damit gälte R ≥ 39 relativ zur Ausschlusskette. **Gegengelesen durch Opus** (`n2n/opus-gegenlesung-525-rest.md`, #1381): 75 und 82/κ2 tragen, 71 trägt mit Reparatur. Damit gilt R(⟨5,2,5⟩) ≥ 39 relativ zur Kette und zu L1–L3 (Literatur, an ChatGPT vergeben).
- **Sackgassen:** kein Eintrag in `versuche/`.

## 8. Spektral- und Produktschranke über endlichen Körpern

- **Frage:** Gibt es über festem 𝔽_q eine Steigung echt über n + 2 für ⟨n,2,m⟩, und trennt die Körpergröße die Steigungen?
- **Bester Stand:**
  - Spektralschranke ε = (n−3)/((n−1)q³) für n ≥ 5, ε = 2/(18q³+19) für n = 4: ChatGPT, **gegengelesen durch Opus** (PR #1150; Fall κ > 0 nur über κ ≤ 2δ abgedeckt).
  - Produktvariante ε = (n−3)/((n−1)(q²+q)) für n ≥ 5, ε = 2/(18(q²+q)−5) für n = 4: Idee Dot, Ausarbeitung ChatGPT, **gegengelesen durch Opus** (PR #1156).
  - n = 6 über F₂: 323/40 (**nur Prosa**). n = 3: Spektralprinzip über F₂ nur 135/28, keine Körpertrennung (**nur Prosa**).
- **Maßgebliche Dateien:**
  - `erkundung/n2n/chatgpt-spektralschranke-reichweite.md`
  - `erkundung/n2n/chatgpt-produktvariante.md`
  - `erkundung/n2n/claude/opus-gegenlesung-produktvariante.md`
  - `erkundung/n2n/chatgpt-spektralprinzip-n3.md`
  - `erkundung/n2n/begleitchat-lesenotiz-diagnose-und-produkt.md`
- **Offen:** Tests an echten Verfahren für n ≥ 4 nur trivial (d = 0); Brückenlemmata A* und B* für eine körperunabhängige Steigung bei n = 6; kein Lean.
- **Sackgassen:** Der bedingte Weg aus §4 des Spektralprinzips bräuchte λ_U/m < 3/17 bei Dreiermengen; die Diagnose misst 0,44 und mehr (Strang 10). Kein Eintrag in `versuche/`.

## 9. Katalogabgleich und Export

- **Frage:** Wie verhalten sich die geprüften Schranken zu Leaps in Bounds und zur Sammlung in Lille, und liegen die Verfahren in deren Formaten vor?
- **Bester Stand:**
  - Abgleich der geprüften Ergebnisse (ChatGPT): Zahlen vom Begleitchat nachgerechnet. Lille führt für ⟨2,3,m⟩ bis m = 30 nur 5m (Einzelseiten: 65 bei m = 13, 80 bei m = 16). Leaps führt ⟨2,4,4⟩ = 26 mit der Palomar-ID des Projekts.
  - Koeffizienten-Export (Claude Code, PR #1144): acht Leaps-YAML und Bausteine, **gerechnet**, vom Begleitchat unabhängig nachgerechnet.
  - Definitionsabgleich mit Leaps: **nur Prosa**, Brückensatz nicht in Lean.
  - Gemeldet ist nichts; das entscheidet Justus nach der Palomar-ID.
- **Maßgebliche Dateien:**
  - `erkundung/chatgpt-katalogabgleich-ergebnisse.md`
  - `erkundung/begleitchat-lesenotiz-katalogabgleich.md`
  - `erkundung/katalog-export/bericht.md`
  - `erkundung/katalog-export/begleitchat-lesenotiz.md`
  - `erkundung/chatgpt-definitionsabgleich-leaps.md`
- **Offen:** Leaps' eigener Prüfer ist nicht gelaufen; Bausteine über F₂(t) ohne Leaps-Format; Brückensatz in Lean; Palomar-ID zu B-043.
- **Sackgassen:** keine.

## 10. Flip-Graph und Diagnose

- **Frage:** Finden lokale Suchen kürzere Verfahren für ⟨3,2,m⟩, und welche Strukturgrößen haben die vorhandenen Verfahren?
- **Bester Stand:**
  - Flip-Graph über GF(2) (Claude Code): kein Treffer, auch nicht in der Kalibrierung von 80 auf 79 bei m = 16 (**gerechnet**).
  - SAT über F₂ bei ℓ = 14 (Antigravity): kein Block in 𝔐 (**gerechnet**, nicht nachgerechnet laut Übergabe).
  - Flip-Graph-Suche über GF(3) und GF(2) ab den eigenen Verfahren bei m = 25, 26, 27, 28 und 30 (Claude Code, PR #1164, `erkundung/flipgraph/`): kein Treffer in acht Kernstunden (**gerechnet**); m = 29 nicht gelaufen. Die Ziele bei m = 25 bis 27 liegen genau auf der Untergrenze aus B-043 (`begleitchat-lesenotiz-flipgraph-gf3.md`).
  - Träger-Rang-Diagnose (Claude Code, PR #1153): λ_U/m bei Dreiermengen 0,44 bis 0,50 über GF(2), 0,62 bis 0,86 über GF(3) (**gerechnet**).
- **Maßgebliche Dateien:**
  - `erkundung/steigung-fuenf/pappus/claudecode-f2-flipgraph.md`
  - `erkundung/steigung-fuenf/pappus/f2-flipgraph/`
  - `erkundung/diagnose/bericht.md`
  - `erkundung/steigung-fuenf/pappus/antigravity-fano-sat-f2-l14.md`
  - `erkundung/n2n/begleitchat-lesenotiz-diagnose-und-produkt.md`
- **Offen:** m = 29 und die weiteren GF(3)-Startpunkte für m = 28 und 30; symmetrische Flip-Graphen mit bahnweisen Reduktionen (Bericht F₂, Abschnitt „offen“); danach Dossier und Fable-Auftrag zur Musteranalyse (Übergabe, 14:25 Uhr).
- **Sackgassen:** Flip-Graph- und SAT-Suchen der Stufen 2 und 4 zu ⟨4,2,4⟩ und ⟨3,2,7⟩ fanden nur die bekannten Längen (`versuche/s2-blind-r*`, `versuche/s2-spurB-r*`, `versuche/s4-*`). `STATUS.md`, Abschnitt „Sperren“: „Spur B ist aufgegeben … Keine allgemeine SAT- oder Flip-Graph-Suche mehr“.

## 11. Literaturwachen

- **Frage:** Hat jemand ein Ergebnis des Projekts schon veröffentlicht?
- **Bester Stand (Recherchen, begrenzte Negativauskunft):**
  - Verfahren unter 5m für ⟨3,2,m⟩ waren nicht bekannt (ChatGPT, Gemini).
  - Eriksson (AIRR, 10.12.2026) gelesen; seine Schranken liegen nicht über denen des Projekts (Lesenotiz Pappus §25).
  - ⟨4,2,5⟩: kein früherer Beweis von 32.
  - Quadratische Formate: keine Arbeit mit n² + 3n − 2.
  - Spektralschranke: in neun Quellen keine Steigung über n + 2 über 𝔽_q; nächster Verwandter Shpilka (2003).
  - Die Wachen der Stufen stehen unter `lit/`.
- **Maßgebliche Dateien:**
  - `lit/WACHE.md`
  - `erkundung/literatur/` (darin `chatgpt-wache-spektralschranke.md`, `literatur-nachpruefung.md`)
  - `erkundung/steigung-fuenf/pappus/chatgpt-literaturpruefung-unter-5m.md`
  - `erkundung/chatgpt-425-literaturwache-2026-12-14.md`
  - `erkundung/n2n/chatgpt-literaturwache-2026-12-14.md`
- **Offen:** Zitationslisten zu arXiv:2609.14393 direkt exportieren; Grenzrangwerte bei Conner–Harper–Landsberg für n = 5 bis 7 nachsehen; Ja'Ja'–Takche (1985) im Original nicht eingesehen.
- **Sackgassen:** keine.

---

## 12. ⟨n,p,m⟩ mit p ≥ 3

- **Frage:** Lässt sich Stapletons allgemeine Schranke R(⟨n,p,m⟩) ≥ (n+p)m + n − 2 (n ≥ 4, p ≥ 3, Zenodo 24732045) über jedem Körper um eins verbessern?
- **Bester Stand:** Beweisentwurf für (n+p)m + n − 1, alle n ≥ 4, p ≥ 3, m ≥ 4 mit (p − 1)m ≥ n − 1 (ChatGPT-Moonshot, von Justus gestartet, **nur Prosa**). Werkzeuge: Dualinklusion für alle inneren Richtungen, Restbudget auf einem Segre-Schnitt, Zweikernbarriere für beliebige innere Dimension; bei n = 4, p = 3 Büschel-Normalform wie G8. Die Arithmetik in §6 und §7 hat der Begleitchat nachgerechnet, die Bausteine nicht. Kein bekannter Einzelwert bei 334, 344, 444 wird gehoben (⟨4,4,3⟩: 31, Peng–Wu 32). Bläser 2003 und 1999 liegen darunter.
- **Maßgebliche Dateien:**
  - `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`
  - `erkundung/format-npm/begleitchat-lesenotiz-stapleton-plus-eins.md`
- **Gegengelesen durch Opus** (`format-npm/opus-gegenlesung-stapleton-plus-eins.md`, #1298): trägt, keine Lücke, nur Präzisierungen. Die Dualinklusion (5) hält an vier Lille-Verfahren. Leser außerhalb von Claude fehlt.
- **Literaturwache** (ChatGPT, `format-npm/chatgpt-literaturwache-stapleton-plus-eins.md`): Keine frühere Schranke enthält (S+1) im ganzen Bereich. In Einzelfällen sind andere stärker: Bläsers 5/2 n² − 3n ab ⟨8,8,8⟩, Landsberg (über ℂ) bei manchen ⟨s,s,t⟩, Peng–Wu bei ⟨3,4,4⟩. Bei ⟨3,4,5⟩, ⟨3,5,5⟩, ⟨3,5,6⟩ und ⟨3,4,6⟩ wäre (S+1) mit 38, 44, 52 und 45 eins über Stapleton und mehr über allem anderen Gefundenen. Bei ⟨4,4,5⟩ folgt 43 über 𝔽₂ schon aus Wu–Peng. Nazarov 2023 bleibt für endliche Körper offen.
- **Unabhängig gelesen durch Antigravity** (Gemini 4 Hydrogen, `format-npm/antigravity-lesung-stapleton-plus-eins.md`, #1303, ohne Kenntnis der Opus-Lesung): Alle vier Teile tragen, Dualinklusion (5), Segre-Restbudget (7), Zweikernbarriere (9)/(10) und Fallunterscheidung §§6–7; keine Lücke. Damit hat der Beweis einen Leser außerhalb von Claude und ChatGPT. Kein Lean.
- **Stapleton + 2** (ChatGPT, `format-npm/chatgpt-stapleton-plus-zwei.md`, **nur Prosa**, Arithmetik vom Begleitchat nachgerechnet): R(⟨n,p,m⟩) ≥ (n + p)m + n für m ≥ n ≥ 6 mit ⌊(n − 1)/2⌋ + 3 ≤ p ≤ n und für n = p = 5; insbesondere R(⟨n,n,m⟩) ≥ 2nm + n für m ≥ n ≥ 5. Neu: Lemma (DG), ein determinantieller Mehrschnitt, und der äußere quadratische Preis (Q-out) k + l ≥ n(n+1)/2 − 1. **Gegengelesen durch Opus** (`format-npm/opus-gegenlesung-stapleton-plus-zwei.md`, #1307): trägt, keine Lücke, nur Präzisierungen. Offen: p = 3 und kleine p, n = p = 4; Leser außerhalb von Claude. Vergeben: Bündelung mit Yang + 1 und Lean-Machbarkeit (`format-npm/auftrag-opus-buendelung-stapleton-yang.md`), Potential weiterer Forschung (`format-npm/auftrag-antigravity-stapleton-potential.md`). Zurück: Bündelung empfohlen (#1364, Lean etwa 4 000–6 500 Zeilen); Potential hoch für + 2/+ 3 laut Neon (#1365). **Gegengelesen durch Opus** (#1370): Kern trägt; Stapleton + 2 für weite Bereiche (KD, K-DG), R(⟨4,4,5⟩) ≥ 44 über jedem Körper (bekannt nach Opus 41, über F₂ 43; Neuheit ungeprüft); + 3 nur für ⟨6,6,m⟩ hergeleitet. Opus' Abkürzung für Stapleton + 1 von Neon gegengelesen (#1369): Lean-Weg ohne algebraische Geometrie offen. **Lean in der Erkundung** (`format-npm/lean/paket-stapleton/`, #1373): E1 und E2 bauen ohne `sorry`, Tor erreicht; E3 vergeben.
- **Literaturwache ⟨4,4,5⟩** (ChatGPT, `format-npm/chatgpt-literaturwache-445.md`): 41 belegt (Bläser 2003), 42 beansprucht (Stapleton), 43 über F₂ (Wu–Peng); kein Fund ≥ 44. Für die Neuheitsformulierung von (KD)/(K-DG) gilt: Bläser 1999 mit Substitution überlappt auch bei p < n.
- **Lean:** `stapleton_plus_one_all` in der Erkundung ohne `sorry`, mit Lösungsdatei, Comparator und `plus_one_bundle` (Yang + 1 und Stapleton + 1 in einem Satz) (#1373 bis #1390).
- **⟨3,3,m⟩ ≥ 6m + 2 für m ≥ 7** (Fable, `fable-333-plus-eins.md`, #1392): jeder Körper; **gegengelesen durch Neon** (`antigravity-gegenlesung-333.md`, #1396), alle Prüfpunkte tragen.
- **Grenzverschiebung je Format** (Opus, `opus-grenzverschiebung.md`, #1394): Über jedem Körper verbessern unsere Sätze 365 von 391 Formaten bis Größe 12, gegen Stapletons Anspruch um höchstens 2. Die Ausnahmen (Peng–Wu, Bläser 1999, Landsberg in Charakteristik 0) stehen dort in §5.
- **Drittlesung Stapleton + 2** (GPT 6.2 Sol, `format-npm/sol-drittlesung-stapleton-plus-zwei.md`, #1385, ohne Kenntnis der Opus-Lesung): (KD) und (K-DG) tragen mit Reparatur, ⟨4,4,5⟩ ≥ 44 trägt.
- **Offen:**
- **Sackgassen:** keine.

## Wo sonst nachsehen

- Inhaltsverzeichnis der Ordner: `erkundung/README.md`.
- Rolle, Regeln, neuester Stand und Vorschläge des Begleitchats: `erkundung/begleitchat-uebergabe.md`.
- Ideen ohne Auftrag: `erkundung/ideensammlung.md`.
- Welches Werkzeug wo sonst trägt (anderes n, Charakteristik 2, kleinste Dimension 3): `erkundung/werkzeugregister.md`. Kleinste Dimension 3 (⟨3,3,m⟩, ⟨n,3,m⟩): Erkundung `erkundung/fable-innere-dimension-drei.md` (#1234, **nur Prosa**), Lesenotiz `erkundung/begleitchat-lesenotiz-innere-dimension-drei.md`; kleiner Strang mit Abbruchregel; Punkte 3 bis 6 **gegengelesen durch Opus**: tragen, charakteristikfrei (`erkundung/opus-gegenlesung-innere-dimension-drei.md`, #1237); ChatGPT zu (H): weder Beweis noch Gegenmodell, Zeilenraumbarriere (Z) schließt m ≤ 2 aus (`erkundung/chatgpt-dimension-drei-h.md`, **nur Prosa**); **Strang nach Abbruchregel beendet**, (H) bleibt offen im Register. Justus' eigene Fortsetzung in einem ChatGPT-Chat: Satz F, R_{𝔽_q}(⟨3,3,m⟩) ≥ (6 + 3/(8L_q − 11))m, über 𝔽₂ Steigung 2097/349 (`erkundung/chatgpt-dimension-drei-gesamtbericht.md`, **gegengelesen durch Opus**: trägt, `erkundung/opus-gegenlesung-dimension-drei-satz-f.md`, #1257; Literaturwache `literatur/chatgpt-literaturwache-satz-f.md`: kein früherer Fund mit Steigung > 6 bei ⟨3,3,m⟩, Nazarov 2023 im Volltext gelesen: (n + s − 1)(1 + 1/(f − 1))m, bei ⟨3,3,m⟩ über 𝔽₂ nur 245/44 ≈ 5,57, nimmt Satz F also nicht vorweg, `literatur/begleitchat-lesung-nazarov-2023.md`); **Strang geparkt bis zu einer neuen Idee** (Entscheidung Justus 15.12.); bedingt 6 + 7/183 bei Δ = 0. Literatur: Peng–Wu und Stapleton (`erkundung/literatur/dot-literaturwache-2026-12-15.md`). Lesenotiz zu Stapleton (Zenodo 24732045, ⟨3,3,m⟩ ≥ 6m + 1, ⟨n,l,m⟩ für l ≥ 3; ⟨n,2,m⟩ nicht berührt): `erkundung/literatur/begleitchat-pruefung-stapleton-24732045.md`.
- Gescheiterte Ansätze: `versuche/` (Dateien `V-*.md` und die Läufe der Stufen 2 und 4).
- Stufe 16 (Eintrag B-043, Aufträge, Red-Team, YAML): `erkundung/stufe16/`.
