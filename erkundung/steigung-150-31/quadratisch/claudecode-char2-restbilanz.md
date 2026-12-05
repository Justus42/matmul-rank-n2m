Außerhalb der Stufen, ungeprüft, kein Status.

# Charakteristik 2, ⟨3,2,9⟩: Restbilanz der offenen Aussagen bis `R(⟨3,2,9⟩) ≥ 45`

## 0. Auftrag, Lesestand, Maßstäbe

**Auftrag.** Eine vollständige Liste der offenen Aussagen zwischen dem jetzigen Stand und „`R(⟨3,2,9⟩) ≥ 45` über jedem Körper der Charakteristik 2“, dazu die Lean-Seite. Diese Datei enthält keinen neuen Beweisversuch. Sie ordnet Vorhandenes ein. Alle Aussagen über den Stand sind Lesestand des Autors, keine Prüfung nach Abschnitt 5 des Protokolls. Nichts hier ist durch eine solche Prüfung gegangen.

**Lesestand am 5.12.2026, Zweig `main`.** Alle Pfade relativ zu `erkundung/steigung-150-31/`, Kurzzeichen wie in den eigenen Berichten:

- Eigene Berichte, vollständig: `quadratisch/claudecode-char2-r0-sieben-n2-zwei-bauplan.md` (Plan), `-hebel.md` (H), `-zweige.md` (Z), `-f2.md` (F2), `-vplus.md` (V+). **Eine Datei `claudecode-char2-r0-sieben-bauplan.md` gibt es nicht.** Ich habe den Auftrag auf den Bauplan für `N₂ = 2` bezogen, der einzige Bauplan unter diesem Präfix.
- `quadratisch/chatgpt-37-char2-n2-drei-aenderungen.md` (C37), `chatgpt-38-char2-hebel-lesung.md` (C38), `chatgpt-39-char2-zweige-lesung.md` (C39), vollständig.
- Für die Einordnung zusätzlich: `quadratisch/claudecode-char2-r0-sieben-8.md` (A8) §14; die Kopfteile und Abschnitte „nachgerechnet / nur gelesen / nicht nachgerechnet“ der Lesenotizen `quadratisch/pruefung-char2-*.md`; `quadratisch/gemini-12-char2-m9-schritt1.md` §§1–3 und „Skizze“; `quadratisch/gemini-16-char2-m9-v1-restfall.md` (Ergebnisabsätze); `quadratisch/antigravity-char2-r0-sieben.md` (A1, Überblick), `antigravity-char2-rang-neun.md` (Überschriften und Hauptergebnis); `stand.md` (Zeilen zu `m = 9`, Charakteristik 2, und Eingangstabelle).
- Lean: `lean/paket-6/SlopeFiberK52.lean`, `lean/paket-6/SlopeGrowthTwo.lean` (Signaturen), `lean/paket-7/SmallRanksNine.lean`, `lean/paket-7/SmallRanksAnyChar.lean`, `lean/paket-8/Solution329.lean`, Signaturen in `lean/paket-2` bis `lean/paket-5`; auf `main` unter `lean/YangBounds/` nur Dateiliste und Kopf von `R328Fasern`. Nichts davon habe ich gebaut.
- Nicht gelesen: `STATUS.md`, `LOG.md`, `pruefvermerke/`, `archiv/`, der Sammelzweig `stufe12`, die Dateien `gemini-13` bis `-15`, `-17` im Einzelnen, `erkundung/astra-lage-4/`.

**Maßstab für den Aufwand.**

- **klein:** Methode liegt vor, Umfang ein Auftrag, höchstens einige hundert Zeilen Prosa oder Lean; kein neuer Gedanke nötig.
- **mittel:** Methode absehbar, ein bis zwei Aufträge mit neuer Prosa und Skript, dazu eine Lesung durch ein anderes Modell.
- **groß:** Es fehlt ein Gedanke, oder der Umfang ist mehrere Aufträge und nicht abschätzbar.

**Maßstab für „exakte Rechnung“.** Gemeint ist eine symbolische Rechnung über `GF(2)(Parameter)` bzw. in `GF(2)[Parameter]` (Gröbnerbasen, Minorenideale, Radikalzugehörigkeit), die eine Aussage über `K̄` für **alle** Parameterwerte entscheidet. Eine solche Rechnung über dem Primkörper gilt dann für jeden algebraisch abgeschlossenen Körper der Charakteristik 2: Ob ein Ideal über `GF(2)` das Einsideal ist oder ein Element in seinem Radikal liegt, ändert sich unter Körpererweiterung nicht. Rechnungen über festen `GF(2^k)` an Stichproben zählen nicht dazu. Sie können eine Aussage nur stützen, oder ein Gegenbeispiel liefern.

## 1. Die Kette im Überblick

```text
R(⟨3,2,9⟩) ≥ 45, Charakteristik 2
 └─ kein Verfahren der Länge 44 (Yang-Schranke 44 ist charakteristikfrei, Lean)
     └─ Basiswechsel K → K(z), Rahmen, Faserinklusion (charakteristikfrei, Lean)
         └─ O1  Profilreduktion: nur Fall A (3,0,0,0,1,3,0) und Fall B (3,1,0,0,0,4,1)
             ├─ O2  Fall B ausschließen                                   (ganz offen)
             └─ Fall A ausschließen
                 ├─ O3  Eingänge der Fall-A-Kette (gemini-13 bis -16, Astra)
                 ├─ O4  Zweig (V1) ausgeschlossen (antigravity-char2-rang-neun Teil 1)
                 └─ Zweig ohne (V1): nur r₀ = 7, (R1)–(R9)
                     ├─ O5  A1: rk M = 10, dim ker T = 1, N₂ ∈ {1,2,3,4}; A2, A3 Eingänge
                     ├─ O6  N₂ = 4 (A3 Satz 12)
                     ├─ O7  N₂ = 3 (A8)
                     └─ N₂ = 2 und N₂ = 1
                         ├─ O8   (V) bzw. (F2′): schädlicher Zweig D           (Kern der Lücke)
                         ├─ O9   die von S freie Fassung von (V)              (hinreichend für O8)
                         ├─ O10  M_q ≢ 0 / Proportionalitätszweige je Normalform
                         ├─ O11  Teilerfremdheit, Teilerliste, GCD-Aufzählung d > 0
                         ├─ O12  Zählung bei d = 0 in allen Lagen mit (Z8′)
                         ├─ O13  Lokale Einzelfragen (jordan₃, B₀ Quadrat, größter GCD-Grad)
                         └─ O14  Zusammengeführte Fassung N₂ = 2, 1 und Lesungen
 O15 Gesamtfassung Fall A
 O16 entbehrliche Nebenaussagen (Ψ₅, (N0), (38.18), Ψ₁ ≢ 0 bei N₂ = 1, (F2_K))
 L1–L6 Lean-Seite (§3)
```

Eine Aussage gilt in dieser Liste als **offen**, wenn sie in keiner Datei hergeleitet ist. Sie gilt als **ungelesen**, wenn eine Herleitung in Prosa vorliegt, aber keine Lesung durch ein anderes Modell oder den Chat sie nachgerechnet hat. Beides steht zwischen dem Stand und dem Ziel.

## 2. Die Liste

### O1. Profilreduktion in Charakteristik 2

- **Formulierung.** Sei `K` ein Körper der Charakteristik 2 und `M` ein bewegter, skalierter Rahmen mit Faserinklusion für ein Verfahren der Länge 44 für ⟨3,2,9⟩ über `K(z)`. Dann hat `M` das Profil `(v,g,d,e,h*,n,s) = (3,0,0,0,1,3,0)` (Fall A, `dim S = 17`, `U = 0`) oder `(3,1,0,0,0,4,1)` (Fall B, `dim S = 16`), und in Fall B gilt `dim U = 1`.
- **Gebraucht.** Einstieg in beide Fälle.
- **Dafür.** `gemini-12` §1–2: vollständige Fallunterscheidung mit DIM1, DIM3, K39a, K39b und `d = 0 ⇒ s ≤ 2·dim U ≤ 2g`, ohne die Kernungleichung `5s ≤ 12g + 24d + h*` (die in Lean `2 ≠ 0` braucht). `stand.md` Z. 34–35 und `pruefung-char2-m14.md` („Gemini d = 0 ⇒ s ≤ 2g nachgerechnet“). Alle benutzten Lean-Lemmata tragen nach ihren Signaturen keine Voraussetzung `2 ≠ 0`: `slope_dimension_identities`, `quadratic_dim_three`, `koszul_defects_nonneg`, `positive_s_defect`, `large_s_defect`, `usp_le_g`, `zero_d_s_bound`. Dieselbe Kombination trägt schon `rank_3_2_14_any` (`lean/paket-7/SmallRanksAnyChar.lean`).
- **Aufwand: klein.** Eine ganzzahlige Fallunterscheidung, die Lean-Bausteine liegen vor (siehe L1).
- **Exakte Rechnung.** Nicht nötig; ganzzahlige Arithmetik.

### O2. Fall B ausschließen

- **Formulierung.** Es gibt keinen Rahmen wie in O1 mit Profil `(3,1,0,0,0,4,1)`, `dim U = 1`.
- **Gebraucht.** Zweiter Ast der Profilreduktion. Ohne O2 gibt es kein Ergebnis.
- **Dafür.** Nur `gemini-12` §§2–3 und „Skizze“: `dim U = 1` erzwungen, `dim K₂(H) ≥ 8` in jeder Charakteristik (acht explizite Relationen aus `h₀·P₁`), `dim(H·P₂) ≤ 16 = dim S`, zwei angedeutete Angriffe (Widerspruch aus `dim U = 1`, L2, L3, `V₀ ∩ H_e = 0`; oder die Gleichheit `H·P₂ = S` bzw. eine neunte Relation). `gemini-13` Z. 578 kündigt „Schritt 3 — Fall B“ an. Eine Ausarbeitung habe ich nicht gefunden, `stand.md` Z. 35 ebenfalls nicht. In Charakteristik ≠ 2 fällt Fall B über K52 (`zero_d_quadratic_bound`, braucht `2 ≠ 0`); dieser Weg ist hier gesperrt.
- **Aufwand: groß.** Es gibt weder eine Reduktion noch ein Gleichungssystem. Zum Vergleich: Fall A hat mit `U = 0` die einfachere Fehlerlage und brauchte bisher die Kette `gemini-13` bis `-17`, die Astra-Dateien, sieben Antigravity-Dateien, A7/A8 und die Erkundungen H, Z, F2, V+, mit mehr als zehn Lesungen, und ist noch nicht abgeschlossen. In Fall B sind die Brent-Fehler nicht null (`dim U = 1`). Ob sich die Fall-A-Technik (Fasern `W_P`, `Ω`-Geraden, `T`, `M`, Vandermonde) überträgt, ist nicht untersucht. Der Umfang ist nicht abschätzbar.
- **Exakte Rechnung.** Im jetzigen Stand nein: Es gibt kein endliches parametrisches System, das man rechnen könnte. Eine Suche über festen `GF(2^k)` kann Fall B nicht für alle Körper ausschließen (`stand.md` §4, Hinweis aus `pruefung-char2-m9-v1-v2`). Sobald eine Reduktion auf ein System wie (R1)–(R9) vorliegt, wird die Frage neu zu stellen sein.

### O3. Eingänge der Fall-A-Kette vor dem Restzweig

- **Formulierung.** In Fall A gelten: die Fünf-Typen-Klassifikation aus `gemini-13` (2a–2c); (V2) `T(W_P) ⊆ W_P`; (D) für aktive Fasern (`gemini-15` 4A); höchstens vier Normalen je Faser (`astra-lage-4/schluss.md`, `gemini-17` Schritt 1); `H_{K′} = J` (`dim 9`); `r₀ ∈ {7, 8}`; „(V1) scheitert ⇒ `r₀ = 7`, `dim J₀ = 2`, `K′_good = J + v(J)`, `Φ̄ ≠ 0`“; (R1)–(R9) als notwendige Gleichungen (`gemini-16` §§1–4).
- **Gebraucht.** Für O4 und für alles ab O5.
- **Dafür.** Lesungen laut `stand.md` Z. 153–158: (V2) „gilt bedingungslos“ (`pr-char2-m9-v1-v2`), `H_{K′} = J` nachgerechnet, (R1)–(R9) „hält als notwendige Gleichungen“ (AL4). Nicht nachgerechnet laut denselben Zeilen: `gemini-16` 3.2, `pr-char2-m9-v1-v2` 2.1 (`ρ`, Eindeutigkeit), `T = S₁`, Liste 4B. Ein gemeldeter Fehler in `gemini-16` §3.3 (Zahlentabelle über GF(64), Werte um sieben zu klein) ist ohne Lesung des Begleitchats; nach `stand.md` liegen die Paare dennoch auf den angegebenen Geraden. Ob §3.3 tragend ist, habe ich nicht entschieden.
- **Aufwand: mittel.** Keine neue Mathematik erwartet, aber die Eingänge liegen über mindestens sechs Dateien und zwei Modelle verstreut. Es fehlt eine zusammengeführte Fassung mit einer vollständigen Lesung.
- **Exakte Rechnung.** Teilweise. Dimensionsaussagen wie `H_{K′} = J` oder `r₀ ≥ 7` sind Rangaussagen über Familien und ließen sich symbolisch gegenrechnen. Die Klassifikationsschritte sind Prosa.

### O4. Zweig (V1) ausgeschlossen

- **Formulierung.** Im Zweig (V1) von Fall A führen (V1), (V2), (D), `W = H_Y·P₂` mit Kern `R` und `rk Sym³(n) = 10` über jedem Körper der Charakteristik 2 auf einen Widerspruch (`antigravity-char2-rang-neun.md` Teil 1, §§1.1–1.4).
- **Gebraucht.** Damit bleibt in Fall A nur `r₀ = 7`.
- **Dafür.** Herleitung in Prosa samt Skript 1 (ganzzahlige Kombinatorik vollständig, Vandermonde-Dichotomie über GF(64) stichprobenhaft). Eine Lesung: `pruefung-char2-geradentraeger.md`, „kein Fehler gefunden in Teil 1“, Skript wiederholt; Eingänge aus O3 als gegeben genommen. Kein zweites Modell.
- **Aufwand: klein.** Eine Lesung durch ein anderes Modell; die Herleitung ist kurz (etwa 200 Zeilen).
- **Exakte Rechnung.** Die Kombinatorik ist schon vollständig ganzzahlig gerechnet. Die lokale Geradenauswertung (`rk ev_{2,L} ≤ 8`, Vandermonde-Dichotomie) ist eine Rangaussage über eine kleine Familie; eine symbolische Gegenrechnung wäre leicht.

### O5. A1, A2, A3: noch nicht nachgerechnete Eingänge

- **Formulierung.** Die folgenden Teile aus A1–A3 gelten:
  1. A1 Satz 2 (Vandermonde-Dichotomie auf `l_ω`, Verweis auf die Doppelzählung);
  2. A1 Satz 3 Teile 1–4, insbesondere die Trägerschranke `3d_S ≤ 2|S| + 1` (§3.1);
  3. A1 §6 (`trial = 6`) und §7.1 (Zählung mit 199 Profilen), beide skriptgestützt;
  4. A2 Satz 9: `K₂` für `J₂ ⊕ J₁`;
  5. A3 §0.2: die Zuordnung `L·R ↦ L(A)²h_R`;
  6. A3 Korollar 5b (`dim U₀P₁ = 7`, Basis aus `v^{(i)}`, `A_j v^{(i)}`).
- **Gebraucht.** 1–3 für den Rahmen `rk M = 10`, `N₂ ≤ 4`, `N₁ ≥ 9`; 4–6 werden in A8, Plan, H, Z, F2, V+ als übernommen benutzt.
- **Dafür.** Herleitungen in Prosa. Lesungen: `pruefung-char2-r0-sieben.md` („Nicht nachgerechnet“: 1–3, dazu Satz 5 Schritt 3, der später geschlossen wurde), `pruefung-char2-r0-sieben-2.md` (4 „weiterhin nur gelesen“; die Isomorphie `W_even/⟨w*⟩ ≅ I₃*` im Nachtrag nachgerechnet), `pruefung-char2-r0-sieben-3.md` (5, 6 „nur gelesen“). Hilfssatz 2(1) ist in `pruefung-char2-r0-sieben-4.md` nachgerechnet, Satz 11 in H und C38.
- **Aufwand: klein bis mittel.** Lesearbeit; Punkt 3 hängt an einem Skript, das jemand Teil für Teil lesen muss.
- **Exakte Rechnung.** 4–6 sind lineare Algebra über festen Normalformen und ließen sich exakt nachrechnen (wenige Parameter). 3 ist eine endliche Aufzählung, also schon exakt, wenn das Skript gelesen ist.

### O6. `N₂ = 4` ausgeschlossen

- **Formulierung.** A3 Satz 12.
- **Gebraucht.** Einer der vier Fälle `N₂ ∈ {1,2,3,4}`.
- **Dafür.** `pruefung-char2-r0-sieben-3.md`: Satz 12 Schritt für Schritt nachgerechnet, kein Fehler. Eine Lesung, Chat.
- **Aufwand: klein.** Zweite Lesung.
- **Exakte Rechnung.** Ja, als Gegenprobe möglich: Normalform `diag₃` fest, wenige Unbekannte.

### O7. `N₂ = 3` ausgeschlossen

- **Formulierung.** A8 (zusammengeführte Fassung mit den Änderungen aus C35).
- **Gebraucht.** Einer der vier Fälle.
- **Dafür.** Lesungen C33 (alte Kette), C35 (A7), C37 (Änderungen A7 → A8: alle drei nachgerechnet, Textvergleich exakt). Offen bleiben die in A8 §14 als übernommen markierten Eingänge 1–8 (A2 Sätze 5–9, Ordnungstabelle, `ν`-Rechnung, binäre Quadrik, Fasergleichung `q₃`, Satz 17 Ordnungen, `L_ν` über GF(16), Fasergleichung `Φ̃₂^{(1)}`); sie sind teils in den Lesungen zu A4–A6 nur gelesen (`pruefung-char2-n2-drei-zweitlesung.md`: Punkte „nur gelesen“).
- **Aufwand: klein bis mittel.** Die Kette hat drei Lesungen. Es fehlt eine Lesung, die die acht Eingänge selbst nachrechnet.
- **Exakte Rechnung.** Die lokalen Eingänge (Ordnungen, Fasergleichungen in festen Normalformen) ja; die Teilerlisten nein (siehe O11).

### O8. Der schädliche Zweig D bei `N₂ = 2` und `N₂ = 1`: Aussage (V)

- **Formulierung.** Für die tatsächlichen Daten `E(v¹), E(v²)` gilt (V+ §6):

  ```text
  (V_c)  ker Λ_Q ⊆ {Tv¹|_{p*} = 0};
  (V_a)  für jedes Paar verschiedener Richtungen v_a, v_b ∈ ℙ(U′):
         M_∞ ⊆ {Tv_a|_{p*} = 0} oder M_∞ ⊆ {Tv_b|_{p*} = 0} (für den Vektor ≠ v²)
         oder, bei N₂ = 2, M_∞ ⊆ {θ_a = θ_b}; dasselbe für M₀ ∩ ker B bei N₂ = 1;
  (V_b)  für jede Richtung v_a ∈ ℙ(U′) mit Komplement v_b:
         M_∞(A′, B′) ⊆ {w = 0} oder ⊆ {Tv|_{p*} = 0} für den Vektor vom Typ v¹;
         dasselbe für ker B′ bei N₂ = 1.
  ```

  Gleichwertig für den Zweck: `V₊ ≠ 0` bei `N₂ = 2` und `dim P₀ ≥ 2` bei `N₂ = 1`. Eine stärkere hinreichende Alternative ist (F2′) = (F2_K) (F2 §6): Es gibt kein `v ∈ U₀ \ K w*` über `K̄` mit `Q(v) ≡ 0`.
- **Gebraucht.** Ohne (V) oder (F2′) gilt im Zweig D nur der Rückfall `M_q × Ψ₁` mit Rand −1 (Z §2.6, Skript Teil D2). Jede Zählung bei `N₂ = 2` und `N₂ = 1` setzt voraus, dass D ausgeschlossen ist.
- **Dafür.**
  - Die Reduktion von D auf die drei Fälle (a), (b), (c) und auf die linearen bzw. additiven Systeme `Λ_Q`, `A y^{[2]} + τ B y = 0`, `A′ z^{[2]} = c B′ z` (V+ §§2–5), mit dem `τ`-freien absteigenden Raum `M_∞` (V+ §4.3).
  - In allen gerechneten Fällen schließen die Kriterien D aus: 140 allgemeine Paare (c), 168 + 168 Paare (a), (b), Paarmodelle mit `|S| = 6` bzw. 8. Die 17 Ausnahmen in (c) und die 7 in (a), (b) fallen alle in `{Tv|_{p*} = 0}` bzw. `{θ_a = θ_b}` bzw. `{w = 0}`.
  - Lesung `pruefung-char2-vplus.md` (Chat): Reduktion nachvollzogen, Ergebnis „nicht ausgeschlossen“.
  - Dagegen spricht nichts Konkretes. Warum die Rechnungen nicht reichen: Die tatsächlichen Daten liegen auf `|S| ≥ 11` Punkten in spezieller Lage (F2 §5: Überbestimmtheit 28 bzw. 26 Bedingungen gegen 21), die Ausnahmemenge ist Zariski-abgeschlossen, und ein Parameter kann sie treffen.
  - Nicht benutzte Zutaten (V+ §6): die `Ω`-Seite, die Eigenfasern in `P₁`, die Kette `T(Tv) = T²v` (Charaktere `χ_P`, `ε`), die Parallelität in `p*`.
- **Aufwand: groß.** Es fehlt ein Gedanke. Zwei Wege sind benannt, keiner begonnen: (i) die von `S` freie Fassung (O9); (ii) ein Paritäts- und `r_λ`-Argument nach A2 Hilfssatz 8b und Satz 8 (Z §2.6, „Einschätzung“), das die Überbestimmtheit auf `S` ausnutzt. C39 §5 nennt (F2_K) „plausibel genug, um gezielt untersucht zu werden“, ohne erkennbaren Widerspruch.
- **Exakte Rechnung.** Für (V) selbst kaum: (V) spricht über die tatsächlichen Daten, also über ein System, das die `S`-Relationen auf `|S| ≥ 11` Punkten enthält. Eine exakte Rechnung müsste die Punktlagen von `S` als weitere 22 oder mehr Parameter samt der Relationen mitführen. Das ist im Kern die ganze offene Frage A3 §4 (`2|S| ≥ 22 > 21`). Ich halte das für außer Reichweite einer direkten Gröbnerrechnung. Für die S-freie Fassung siehe O9.

### O9. Die von `S` freie Fassung von (V)

- **Formulierung.** (V) gilt für **alle** Paardaten `E(v¹), E(v²)` über `K̄`, die nur die Bedingungen in `p*` (`v²|_{p*} = 0`, `ker T_{p*} = K w*|_{p*}`, Konstantenfreiheit `[Tv²]₀ = [T²v²]₀ = 0`) und in `q` (Wurzelwerte, `T′`, (39.6), (39.7)) erfüllen, je Normalform `diag₃`, `jordan₂₊₁`, `jordan₃` und Lage von `q`. Sie ist hinreichend für O8, aber stärker.
- **Gebraucht.** Als Ersatz für O8.
- **Dafür.** Alle gerechneten Fälle, auch die Ausnahmen (V+ §6). Die Kriterien benutzen in (a) und (b) nur die Bedingungen in `p*` und `q` und die Konstantenfreiheit; in (c) zusätzlich nichts aus `S`. Die Lesung `pruefung-char2-vplus.md` nennt diese Fassung „am ehesten erreichbar“.
- **Risiko.** Die Fassung kann falsch sein, obwohl (V) gilt. Ein Gegenbeispiel zur S-freien Fassung wäre kein Gegenbeispiel zu (V) und kein Verfahren der Länge 44. Es würde nur zeigen, dass dieser Weg `S` braucht.
- **Aufwand: mittel bis groß.** Mittel, falls der Ausnahmeort eine übersichtliche Beschreibung hat (etwa als Vereinigung weniger Komponenten, die man explizit in `{Tv|_{p*} = 0}` legen kann). Groß, falls nicht. Die Fälle (a), (b), (c) und `N₂ = 2` / `N₂ = 1` multiplizieren sich mit drei Normalformen und den Lagen von `q`; das sind etwa 15 bis 20 Teilfälle.
- **Exakte Rechnung über dem Funktionenkörper.** Hier liegt die beste Chance, und zugleich die meisten Fallstricke.
  1. **Gestalt.** Für (V_c) ist die Aussage „`rank [Λ_Q; ℓ] = rank Λ_Q` an jedem Punkt der Parameterfamilie“, mit `ℓ = φ¹₀ × p̂*^{[2]}`. Das ist äquivalent zu: Das System `Λ_Q(x) z = 0`, `ℓ(x) z · u = 1` hat keine Lösung über `K̄`. Das ist ein Einsideal-Test in `GF(2)[x, z, u]` und gilt dann für jeden Körper der Charakteristik 2 (§0).
  2. **Größe.** `Λ_Q` hat 27 Unbekannte `z` und 42 Zeilen (`par1`, `par2` je 9, `r0` 3, `psi4` 21), bei `N₂ = 2` skalar 21 weitere (`psi1`). Die Parameter `x` sind die Einträge von `E(v¹), E(v²)` (je drei `3×3`-Matrizen) nach Normierung und nach den Bedingungen in `p*` und `q`: nach meiner Zählung rund 30 bis 40 freie Parameter. Ein Einsideal-Test in etwa 70 Variablen mit bilinearen Gleichungen ist direkt sehr wahrscheinlich nicht machbar. Minoren der Größe 27 aus 42 Zeilen kommen erst recht nicht in Frage.
  3. **Wurzeln.** (Par) und `g_{k,i} = √φ_{k,i}` enthalten Quadratwurzeln der Parameter. `GF(2)(x)` ist nicht vollkommen. Abhilfe: Parameter als Quadrate ansetzen, `x = s²`. Für (V_c) genügt das einmal.
  4. **(V_a), (V_b) sind schwerer.** Das Kriterium `M_∞` entsteht aus einer absteigenden Kette mit `(ker A₀)^{[1/2]}` und Urbildern unter `y ↦ A y^{[2]}`. Jeder Schritt verlangt Quadratwurzeln der Koeffizienten der vorigen Stufe. Über einem Funktionenkörper heißt das im schlimmsten Fall `x = s^{2^N}` mit `N` gleich der Kettenlänge (bis 12), also eine Gradexplosion. Zusätzlich ist die Rechnung nach `dim M_k` zu schichten, denn die Kette ist nur stückweise rational in `x`. Die Richtungen `v_a, v_b` lassen sich als Teil der Daten ansetzen (Daten `E(v_a), E(v_b)` direkt, `v²` als Kombination mit Koeffizienten `C₀(v_b)(p*)`, `C₀(v_a)(p*)`). Damit fällt der Allquantor über `ℙ(U′)` weg, und `τ` fällt wegen der `τ`-Freiheit von `M_∞` weg.
  5. **Machbarer Zuschnitt, in drei Stufen.**
     - (i) Exakte Rechnung auf Zufallsgeraden und Zufallsebenen im Parameterraum, über `GF(2)(s)` oder `GF(2)(s, t)`. Ergebnis: Grad und Komponentenzahl des Ausnahmeorts. Das ist Orientierung, kein Ausschluss.
     - (ii) Eine Beschreibung des Ausnahmeorts aufstellen, etwa „`ker Λ_Q ≠ 0` nur auf `Z₁ ∪ … ∪ Z_m`“.
     - (iii) Symbolisch zeigen: Auf jedem `Z_i` gilt `ℓ = 0` auf dem Kern, und außerhalb ist der Kern null. Stufe (iii) ist dann ein Radikaltest pro Komponente in deutlich weniger Variablen.
     
     Eine gezielte Suche nach Gegenbeispielen auf dem Ausnahmeort ist billig und klärt das Risiko früh. Die bisherigen Zufallsläufe treffen eine Teilmenge der Kodimension ≥ 1 fast nie; nur die `S`-Modelle haben sie mit etwa 3 % getroffen.
  6. **Einschätzung.** (V_c) S-frei: durch exakte Rechnung wahrscheinlich entscheidbar, mit Schichtung, Aufwand mittel. (V_a), (V_b) S-frei: entscheidbar im Prinzip, praktisch unsicher wegen der Frobenius-Kette; vorher sollte man prüfen, nach wie vielen Schritten die Kette tatsächlich stationär wird (in den Läufen ist meist schon `M₁` oder `M₂` null; das habe ich nicht gezählt).

### O10. `M_q ≢ 0` und die Proportionalitätszweige je Normalform

- **Formulierung.** In jeder Lage bei `N₂ = 2` ist die Sextik `M_q` nicht identisch null. Ist sie es doch, ist dieser Zweig eigens auszuschließen (Gegenstück zu A8 Hilfssatz 14b und Satz 17), je Normalform `diag₃`, `jordan₂₊₁`, `jordan₃`. Bei `N₂ = 1` entsprechend für das benutzte Paar aus `P₀`.
- **Gebraucht.** Alle Ränder in H, Z und C38 setzen `M_q ≢ 0` voraus (Z §0 „Vorbehalte“, Tabelle §5).
- **Dafür.** Das Gerüst von Hilfssatz 14b ist übertragbar (`c₁M̃₁ + c₂M̃₂ ≡ 0` ⇒ Proportionalität der Kubiken zu einer Form; Plan §2, Tabelle). Die Quotienten `Q₃`, `Q̃₃` durch `L₁₂` gibt es aber nur in kollinearen Lagen; in allgemeiner Lage fehlt eine eigene Fassung (Plan §2, Plan §5 Punkt 4).
- **Aufwand: mittel.** Methode vorhanden, neue Fassung für 23 Lagen in drei Normalformen nötig. Der Zweig ist strukturell dem Zweig D verwandt (Identität einer Form vom Grad 6). Wenn er wie D auf eine Nichtentartungsaussage hinausläuft, wird er groß.
- **Exakte Rechnung.** Teilweise. „`M_q ≡ 0` erzwingt eine lineare Relation der Kubiken“ ist eine Aussage über eine Familie mit wenigen Parametern je Normalform und ließe sich exakt rechnen. Der anschließende Ausschluss braucht wie in A8 eine `r_λ`- oder Ordnungsaussage, die von den tatsächlichen Daten abhängt.

### O11. Teilerfremdheit, Teilerliste und GCD-Aufzählung für `d > 0`

- **Formulierung.** Für jedes eingesetzte Paar (`M_q × Ψ′` mit `Ψ′ ∈ V₊` bei `N₂ = 2`; zwei Elemente von `P₀` bei `N₂ = 1`) und jede Lage: Für jeden möglichen gemeinsamen Teiler vom Grad `d ∈ {1, …, 5}` (nach Teilung durch `L` bis 4) ist die Bilanz nach Buchung (7.1) auf `S`, Eigenpunkten, `p*` und `q` mindestens 1 über der zulässigen Zahl. Dazu gehören die Teilerliste (welche Faktoren mit welchen Ordnungen auftreten können), die kollinearen Quotienten und die Proportionalitätszweige.
- **Gebraucht.** Alle Ränder in Z und H gelten nur bei `d = 0`. Bei `N₂ = 3` brauchte A8 für `d = 4` drei Zusatzregeln, obwohl der Rand bei `d = 0` schon 1 bis 2 war.
- **Dafür.** Bei `d = 0` ist der Rand +1 bzw. +2 (H, Z §5, C38, C39 §4). Die Methode von A8 (Ableitungslemma, gewichtete Schnittzahlen `⌈ab/r⌉` (38.16), Teilerliste, Buchung) liegt vor. Der größte GCD-Grad ist `min(6, 5) = 5`, nach Teilung durch `L` 4, bei `N₂ = 1` 5 (Z §6 Punkt 9, nicht gerechnet). Nichts davon ist für `N₂ = 2` oder `N₂ = 1` begonnen.
- **Aufwand: groß.** Nach Umfang, nicht nach Idee: Plan §4 schätzt das Zwei- bis Dreifache von A8, also 1200 bis 1800 Zeilen Prosa und ein Skript von etwa 2000 Zeilen, dazu ein bis zwei Lesungen. Ein Risiko kommt hinzu: Der Rand bei `d = 0` ist nur +1 (`N₂ = 2`) bzw. +1 bis +2 (`N₂ = 1`). Ob Teiler vom Grad 3 bis 5 die Bilanz kippen, ist offen. Fällt die Bilanz für einen Teilergrad negativ aus, braucht dieser Zweig einen eigenen Ausschluss, und der Aufwand steigt weiter.
- **Exakte Rechnung.** Die Buchung über alle Teilergrade, Lagen und Ordnungsvektoren ist eine endliche Aufzählung und wird ohnehin exakt im Skript gemacht. Ob ein Teiler mit gegebenen Ordnungen existieren kann, ist eine Strukturfrage. Für einzelne lokale Fragen (Ordnung eines Faktors in einem gewichteten Eigenpunkt) hilft lokale Algebra in fester Normalform. Insgesamt entscheidet keine einzelne Funktionenkörperrechnung O11.

### O12. Zählung bei `d = 0` in allen Lagen

- **Formulierung.** Unter `V₊ ≠ 0` bzw. `dim P₀ ≥ 2`, Teilerfremdheit und `M_q ≢ 0` ist der Rand in jeder der 23 Lagen bei `N₂ = 2` mindestens +1 (in kollinearen Lagen mit gezähltem `b_L ≤ 1`, Z §3.4) und bei `N₂ = 1` mindestens +1 mit der gewichteten Tangentenregel (Z8′) = (39.18).
- **Gebraucht.** Grundlage von O11.
- **Dafür.** Z §5 mit Skript; C38 und C39 haben die Ordnungen, (38.16), (Z8′) und zwei Tabellenzeilen nachgerechnet (`N₂ = 2`, `q = J` auf `Y`; `N₂ = 1`, `jordan₂₊₁`). (Z8) im ursprünglichen Wortlaut gilt nicht; (Z8′) mit den garantierten Ordnungen `a = b = 2r` reicht nach C39 §3.3 für alle Tabellenzeilen.
- **Aufwand: klein bis mittel.** Lesung der übrigen Tabellenzeilen mit (Z8′) statt (Z8); das Skript neu laufen lassen.
- **Exakte Rechnung.** Ja. Die Zahlen sind ganzzahlig; die lokalen Ordnungen in festen Normalformen lassen sich symbolisch bestätigen.

### O13. Lokale Einzelfragen

- **Formulierung.**
  1. `jordan₃`: lineare Faktoren in `I₂*` und die Schnittzahl im gewichteten Eigenpunkt mit Gewicht `(1, 3)`. Das ist im Plan und in H nur für die Bilanz bei `d = 0` behandelt.
  2. Reduzible binäre Zweige: `B₀` kann ein Quadrat sein. In (Z8) ist der doppelte Faktor `(v + √μu)²` zugelassen; sonst offen (Z §6 Punkt 4).
  3. Größter GCD-Grad je Lage (Z §6 Punkt 9).
- **Gebraucht.** In O11 und O12.
- **Dafür.** Plan §1 und H §§1.4–1.7; C39 §3 für die gewichtete Regel.
- **Aufwand: klein** je Punkt.
- **Exakte Rechnung.** Ja, lokale Algebra mit wenigen Parametern.

### O14. Zusammengeführte Fassung für `N₂ = 2` und `N₂ = 1` und ihre Lesungen

- **Formulierung.** Eine Datei, die H, Z, F2, V+ samt den Korrekturen aus C38 und C39 ((Z8′), `Ψ₅` herausgenommen, `V₊ = ker L_q`, Formulierung über `K̄`) und O8 bis O13 zu einem Ausschluss von `N₂ = 2` und `N₂ = 1` zusammenführt, und zwei Lesungen durch ein anderes Modell, wie bei A8.
- **Gebraucht.** Abschluss des Restzweigs.
- **Dafür.** Gliederung in Plan §5.
- **Aufwand: mittel bis groß.** Nach Plan §4 etwa 1500 bis 2500 Zeilen Prosa und ein Skript von etwa 2500 Zeilen, falls O8 bis O11 geschlossen sind.
- **Exakte Rechnung.** Wie O11 und O12.

### O15. Gesamtfassung Fall A

- **Formulierung.** Eine durchgehende Herleitung „Fall A ⇒ Widerspruch“ aus O3 bis O14, mit einheitlicher Bezeichnung (die Dateien benutzen teils `Y`-, teils `P`-Fasern, `h₀` in verschiedenen Normierungen, Punktbezeichnungen wurden in A3 §0.1 korrigiert).
- **Gebraucht.** Für jede spätere Prüfung und für die Lean-Seite.
- **Dafür.** Alle Teile liegen in Prosa vor, außer O8 bis O11.
- **Aufwand: mittel.** Redaktionell, aber lang. Abhängigkeiten zwischen rund 25 Dateien.
- **Exakte Rechnung.** Entfällt.

### O16. Entbehrliche Nebenaussagen

Für die Vollständigkeit; keine steht zwischen Stand und Ziel, sofern O8 auf dem Weg über (V) geschlossen wird.

| Aussage | Quelle | warum entbehrlich |
|---|---|---|
| Leitteil von `Ψ₅` ist Vielfaches von `B₀` | Z §2.3, C39 §1.3 | Z §2.4 benutzt nur `Ψ₁` bis `Ψ₄` |
| (N0) `𝔈 = 0` | F2 §2.5 | verkürzt (F2′) nur; (V) braucht sie nicht |
| Invarianz (38.18) | Z §3.3 | nach Z §3.2 genügt `b_L ≤ 1` |
| `Ψ₁ ≢ 0` bei `N₂ = 1` | Z §4.1 | V+ §2.3 behandelt `Ψ₁ = 0` als (ii-a), (ii-b), (iii) |
| (F2_K) | Z §2.6, F2 §6, C39 §5 | stärker als nötig; Alternative zu (V) |
| Rechnerläufe über GF(8), GF(16), GF(64) zur Orientierung | A1 §6, A2 §6.2, gemini-16 §3.3 | nur Orientierung |

## 3. Lean-Seite

Vergleich mit dem Weg für Charakteristik ≠ 2 unter `lean/` (Pakete 1 bis 10, zusammen 4443 Zeilen, auf `lean/YangBounds/` von `main` aufgesetzt, dort rund 100 Dateien). Dort sieht die Kette so aus (`paket-7/SmallRanksNine.lean`, `paket-8/Solution329.lean`):

```text
rank_three_two_nine_eq_45 (hTwo)  ← rank_3_2_9 (hTwo) ← nine_algorithm_length_bound (hTwo)
  ← Yang-Schranke 44 (charakteristikfrei) + removeZeroAlpha + Basiswechsel nach RatFunc K
  ← Fam.frame_gen (Rahmen, Faserinklusion; charakteristikfrei)
  ← exclude_nine_short_scaled (hTwo):
       nine_short_profiles (braucht hker aus quadratic_kernel_inequality, moving_joint_budget: hTwo)
       + zero_d_quadratic_bound (K52, hTwo)  ⇒ beide Profile fallen durch Zählung
```

Die Ausschlüsse in Charakteristik ≠ 2 sind also reine Dimensionszählungen. In Charakteristik 2 fällt genau diese Zählung weg (K52 und die Kernungleichung brauchen `2 ≠ 0`). An ihre Stelle tritt die ganze Geometrie von Fall A und das noch fehlende Fall-B-Argument.

### L1. Profilreduktion ohne `2 ≠ 0` — klein

- **Was.** Ein Satz „Länge 44, bewegter skalierter Rahmen mit Faserinklusion ⇒ Fall A oder Fall B mit `finrank Usp = 1`“, nach dem Muster von `exclude_fourteen_short_scaled` in `paket-7/SmallRanksAnyChar.lean`: `slope_dimension_identities`, `quadratic_dim_three`, `koszul_defects_nonneg`, `positive_s_defect`, `large_s_defect`, `usp_le_g`, `zero_d_s_bound`, dann `omega`.
- **Vorhanden.** Alle Bausteine; keiner trägt nach Signatur `hTwo`. Ob sie ohne versteckte Annahme bauen, habe ich nicht gebaut.
- **Umfang.** Etwa 40 bis 80 Zeilen.

### L2. Zusammenbau `45 ≤ tensorRank K 3 2 9` für `CharP K 2` bzw. für jeden Körper — klein, sobald L3 und L4 da sind

- **Was.** Wie `nine_algorithm_length_bound`, mit `exclude_nine_short_scaled` ersetzt durch „Fall A ⇒ False“ und „Fall B ⇒ False“. Zusammen mit dem bestehenden Satz für `2 ≠ 0` ergibt eine Fallunterscheidung `rank_three_two_nine_eq_45` ohne `hTwo`. `Upper3x2x9.lean` gilt schon für jeden Körper.
- **Umfang.** Unter 100 Zeilen.

### L3. Fall A in Lean — groß

Zu formalisieren wäre, gemessen am Vorhandenen fast alles neu:

1. **Fasergeometrie in Charakteristik 2.** Fasern `W_P`, Ω-Punkte und -Geraden `L_ω`, die Abbildungen `T`, `M`, `L`, `N = M ∘ S₀`, `χ`, die Zerlegung `W_even`, Frobenius-semilineare Abbildungen (`f_{p*}`, `C_{aw+bv} = √a C_w + √b C_v`). Vorhanden auf `main`: `R328Fasern` (Fasern L-11 bis L-15, `K^Ω ⊆ K″`, für beliebige `m`, `r`), `R328Buendel`, `K327Fibers`, `Fam3*`. Ob diese Infrastruktur ohne `2 ≠ 0` auskommt und ob sie die Objekte von gemini-15/-16 trägt, habe ich nicht untersucht. Der Sammelzweig `stufe12` (Lean für ⟨3,2,8⟩) kann weitere Bausteine enthalten; nicht gelesen.
2. **O3, O4.** (V1), (V2), (D), `H_{K′} = J`, `r₀ ∈ {7, 8}`, Vandermonde-Dichotomie, Doppelzählung: lineare Algebra über Fasern, mittlerer Umfang je Aussage.
3. **O5 bis O7.** Normalformen `diag₃`, `jordan₂₊₁`, `jordan₃` von `E*`, die Ideale `I*`, `I₂*`, `I₃*` (`dim 3`, `7`), Isomorphie `W_even/⟨w*⟩ ≅ I₃*`, Kubiken `C_w = (E_wP)·Q*`, `r_λ = 3`, Quintiken `Ψ_{Ω,1}, Ψ_{Ω,2}` (Satz 11).
4. **Ebene Kurven.** Der Ausschluss von `N₂ = 3` und die geplanten Ausschlüsse von `N₂ = 2`, `N₂ = 1` beruhen auf dem Satz von Bézout für ebene projektive Kurven mit Schnittvielfachheiten, gewichteten Schnittzahlen `⌈ab/r⌉` in Eigenpunkten (38.16), (Z8′), dem Ableitungslemma und Teilerlisten über `K̄`. In den Lean-Dateien unter `lean/` gibt es dazu nichts (keine Treffer für Bézout oder Resultante). Ob der fixierte Mathlib-Stand (`lake-manifest`, Revision `fc4f59e5…`) Schnittvielfachheiten ebener Kurven oder Bézout enthält, habe ich nicht nachgesehen; eine lokale Mathlib-Kopie fehlt in dieser Umgebung. Meinem Kenntnisstand nach fehlt Bézout für ebene Kurven in Mathlib. Dann wäre dieser Teil allein ein eigenes Projekt. Ein Ausweg wäre, jede Bézout-Anwendung durch eine Resultanten- oder Dimensionsrechnung im Quotientenring `K[x,y]/(F,G)` zu ersetzen. Für die affine Fassung mit lokalen Längen ist das immer noch umfangreich.
5. **Skriptgestützte Aufzählungen.** A1 §7.1 (199 Profile), die Buchungstabellen von A8 und die geplante GCD-Aufzählung (Plan: Skript um 2000 bis 2500 Zeilen) müssten als `decide`-Rechnungen oder als Zertifikatprüfung nach Lean. Die Orientierungsläufe über festen `GF(2^k)` brauchen keine Formalisierung.
6. **O8/O9.** Wird (V) über eine exakte Rechnung entschieden (O9), braucht Lean ein Zertifikat: etwa eine Darstellung `1 = Σ c_i f_i` für den Einsideal-Test oder Radikalzeugen je Komponente. Solche Zertifikate lassen sich mit `ring`/`linear_combination` prüfen, werden bei 30 bis 40 Parametern aber sehr groß. Mit der Frobenius-Kette (`x = s^{2^N}`) kann das unpraktisch werden.

**Umfang.** Grob geschätzt ein Vielfaches der 4443 Zeilen unter `lean/`, wahrscheinlich in der Größenordnung von zehntausend Zeilen oder mehr; ohne Bézout in Mathlib deutlich mehr. Die Schätzung ist unsicher, weil die Prosa selbst noch nicht vollständig ist.

### L4. Fall B in Lean — nicht abschätzbar

Es gibt keine Mathematik, die man formalisieren könnte (O2).

### L5. Was aus dem Weg für `2 ≠ 0` wiederverwendbar ist

- Unverändert: Yang-Schranke, `removeZeroAlpha`, Basiswechsel nach `RatFunc K`, `Fam.frame_gen`, `exists_moving_frame`, `moving_fiberProp`, die Profilbausteine aus L1, `Upper3x2x9`.
- Nicht verwendbar: `moving_joint_budget`, `quadratic_kernel_inequality`, `zero_brentU_brentQ`, `zero_d_quadratic_bound` und die Rangaussagen in `paket-2/SlopeBrentMoving.lean` (`moving_second_brent_range` und Folgende), die `hTwo` tragen.

### L6. Reihenfolge, falls die Lean-Seite begonnen wird

L1 lohnt sofort, unabhängig vom Rest: Der Satz hält die Profilreduktion in Charakteristik 2 fest. Alles Weitere in Lean ist erst sinnvoll, wenn O15 als Prosa vorliegt und O2 wenigstens eine Reduktion hat.

## 4. Zusammenfassung

| Nr. | Aussage | Art | Aufwand | exakte Rechnung |
|---|---|---|---|---|
| O1 | Profilreduktion Charakteristik 2 | Prosa vorhanden, Lean fehlt | klein | nicht nötig |
| O2 | Fall B ausschließen | offen | groß | jetzt nein |
| O3 | Eingänge Fall A (gemini-13 bis -16, Astra) | teils ungelesen | mittel | teilweise |
| O4 | Zweig (V1) | eine Lesung | klein | leicht als Gegenprobe |
| O5 | Restteile A1–A3 | ungelesen | klein–mittel | teilweise |
| O6 | `N₂ = 4` | eine Lesung | klein | ja (Gegenprobe) |
| O7 | `N₂ = 3` (A8) | Eingänge §14 übernommen | klein–mittel | lokal ja |
| O8 | (V) bzw. (F2′), Zweig D | offen | groß | für (V) selbst kaum |
| O9 | S-freie Fassung von (V) | offen | mittel–groß | (V_c) wahrscheinlich; (V_a), (V_b) unsicher |
| O10 | `M_q ≢ 0`, Proportionalitätszweige | offen | mittel | teilweise |
| O11 | Teilerfremdheit, GCD-Aufzählung `d > 0` | offen | groß | Buchung ja, Existenz nein |
| O12 | Zählung `d = 0`, alle Lagen | teils nachgerechnet | klein–mittel | ja |
| O13 | lokale Einzelfragen | offen | klein | ja |
| O14 | Fassung `N₂ = 2`, `N₂ = 1`, Lesungen | offen | mittel–groß | — |
| O15 | Gesamtfassung Fall A | offen | mittel | — |
| L1 | Profilreduktion in Lean | offen | klein | — |
| L2 | Zusammenbau | offen | klein | — |
| L3 | Fall A in Lean | offen | groß | Zertifikate für O9 |
| L4 | Fall B in Lean | offen | nicht abschätzbar | — |

**Kritischer Pfad.** Zwei Aussagen sind groß und brauchen einen neuen Gedanken: O2 (Fall B) und O8 (Zweig D). O11 ist groß nach Umfang und trägt das Risiko, dass der knappe Rand von +1 an einem Teilergrad nicht reicht. Alles andere ist Lese-, Fassungs- oder Rechenarbeit.

**Zur Frage nach der exakten Rechnung.** Sie ist am aussichtsreichsten für den Teil (V_c) der S-freien Fassung (O9): ein Einsideal- bzw. Radikaltest über `GF(2)`, der dann für jeden Körper der Charakteristik 2 gilt. Für (V_a) und (V_b) steht die Frobenius-Kette im Weg. Für (V) selbst, für Fall B und für die Teilerlisten ersetzt sie keinen Gedanken. Bevor jemand sie baut, lohnt eine billige, gezielte Suche nach Gegenbeispielen zur S-freien Fassung auf ihrem Ausnahmeort; die bisherigen Zufallsläufe treffen ihn kaum.
