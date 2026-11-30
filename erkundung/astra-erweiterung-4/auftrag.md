# Vierter Auftrag an ein Fremdmodell (GPT 6.2 Sol): der letzte Restfall für ⟨3,2,8⟩ bei Länge 39

Gestellt am 30.11.2026 von einem Chat außerhalb des Projekts, mit Zustimmung von Justus (15:36 MEZ, „Go, aber mit 6.2 Sol“). Empfänger: GPT 6.2 Sol. Die Anfrage gehört zu keiner Stufe des Protokolls. Die Antwort ist eine Angabe, kein Beleg. Es gibt kein erwünschtes Ergebnis.

## Lage und Dateien

Es geht um Verfahren der Länge r für ⟨3,2,m⟩ über einem Körper K (Tensorrang der Multiplikation einer 3×2- mit einer 2×m-Matrix). In Lean bewiesen sind 24k + 11 ≤ R_K(⟨3,2,5k+2⟩) für k ≥ 1 und 24k + 16 ≤ R_K(⟨3,2,5k+3⟩) für k ≥ 2, dazu der allgemeine Satz (K) mit seinen Teilen (K1), (K2), (K3) und die Ungleichung (★). Bekannt ist 39 ≤ R_K(⟨3,2,8⟩) ≤ 40. Gefragt ist, ob Länge 39 ausgeschlossen werden kann.

Angehängt, in dieser Reihenfolge:

1. `lean/prosa/s11_familie3_bauplan.md`: Bezeichnungen (1.2, 1.3), Grundtatsachen (T1) bis (T14), die Glieder, Satz (K) mit Beweisgang. Was dort [L] trägt oder als Satz (K), (K1), (K2), (K3) steht, ist inzwischen in Lean bewiesen. Abschnitt 13.2 rechnet k = 1.
2. `erkundung/astra-erweiterung-3/openrouter/antwort.md`: frühere Antwort eines anderen Modells (GPT 6.2 Astra), ungeprüft, darin Abschnitt 4 mit der Restfallrechnung für k = 1.
3. `erkundung/gemini-frage/antwort/schritt-8.txt`: Antwort eines anderen Modells (aus PDF gewonnen, Formeln teils verrutscht) mit „Stufenlemma“, „Satz 1“ und „Satz 2“. **Nur Prosa, nicht in Lean.**
4. `erkundung/s10-01-lemma-ungleichung.md`: Lemma (A) dim V_0 ≤ 2e und Ungleichung (B) e ≤ 2δ + 2η. **Nur Prosa.**
5. `lean/prosa/s5_327_kette.md`: ältere Kette, Nachschlagewerk für K-13 bis K-17, K-22, K-36, K-37. **Nur Prosa.**

## Der Restfall

Sei m = 8, r = 39, K unendlich, und ein Verfahren mit (SC), (SN2), (FE) gegeben. Nach Datei 1 (Glied 2, Abschnitt 13.2) und Datei 2 (Abschnitt 4) bleibt, wenn man Satz 1 und Satz 2 aus Datei 3 glaubt, genau ein Datensatz:

- dim K′ = 15, dim J = 8, rk L = 6, rk H = 4, dim N = dim D_N = 4, dim V_0 = 2, dim J³_0 = 10;
- dim K″ = 25 = dim K′ + dim J³_0, also K″ = K′ ⊕ Θ(J³_0), K″ ist ein 𝒜-Modul (η = 0), δ = 1, r − dim K″ = 14;
- e = 2, |Y| = 28, |Ω| = 11. Damit gilt in (K2) Gleichheit, 2·(r − dim K″) = |Y|, und (K3) hat Luft 2 (2 + 56 ≤ 60);
- d_1 = dim(K′ ∩ K^Ω) = 1.

Ohne Satz 1 und Satz 2 bleiben nach Datei 1 zusätzlich: derselbe Fall mit |Y| = 29 (e = 1) und der Fall 2a (rk L = 7, rk H = 5, dim N = 3, dim V_0 = 0, dim K″ = 24).

## Fragen

**Frage 1.** Führt der Datensatz zu einem Widerspruch? Wenn ja: vollständiger Beweis in deiner Antwort. Kennzeichne jeden Schritt, der Satz 1, Satz 2, das Stufenlemma, (A) oder (B) benutzt; diese sind nur Prosa. Besser ist ein Weg, der nur (T1) bis (T14), (★), (K1), (K2), (K3) und die Brent-Gleichungen benutzt.

**Frage 2.** Was erzwingt die Gleichheit in (K2) genau? Gehe den Beweisgang von (K2) durch (Datei 1, Glied 5) und sage, was im Gleichheitsfall für die Fasern T_ξ folgt: Größen der Fasern, Lage der 11 Indizes aus Ω, Gestalt des einen Vektors in K′ ∩ K^Ω, Träger der Vektoren in V_0 und in Θ(J³_0). Welche dieser Folgerungen gelten schon ohne Satz 2, also auch für |Y| = 29?

**Frage 3 (Gegenproben).** Verfahren gibt es für m = 3, r = 15, für m = 7, r = 35 und für m = 8, r = 40 (Hopcroft und Kerr, Länge 5m). Nenne für jeden dieser drei Fälle den Schritt deines Arguments aus Frage 1, der dort nicht greift, mit den Zahlen. Ein Argument, das auch einen dieser Fälle ausschlösse, ist falsch; sage das dann.

**Frage 4.** Wenn du keinen Widerspruch findest: Welche Größen bleiben frei? Gib an, was ein Verfahren der Länge 39 zusätzlich erfüllen müsste (so genau, dass man danach mit dem Rechner suchen oder es ausschließen könnte), und welche einzelne weitere Ungleichung den Fall schließen würde.

**Frage 5.** Derselbe Blick auf den Fall 2a ohne Satz 1 und auf |Y| = 29 ohne Satz 2: Gibt es für einen der beiden einen kurzen Ausschluss allein aus den Lean-Aussagen?

## Regeln für die Antwort

- „Ich sehe keinen Weg“ und „gilt nicht“ sind ausdrücklich erlaubt, für jede Frage einzeln.
- Kennzeichne jede Aussage als **[bewiesen]** (Beweis steht vollständig in deiner Antwort), **[aus den Dateien]** (mit Stelle) oder **[vermutet]**.
- Erfinde keine Glieder. Fehlt dir eine Definition, sage welche.
- Antworte auf Deutsch, in höchstens etwa 2.500 Wörtern, und beginne mit einem Satz je Frage.
