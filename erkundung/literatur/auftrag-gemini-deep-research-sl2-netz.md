Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Gemini Deep Research: Vorarbeit zu Netzen von Kreuzoperatoren

Ein einziger Prompt. Ab der nächsten Zeile unverändert in Gemini Deep Research einfügen.

---

Recherche-Auftrag (Mathematik, Literatur, keine eigenen Beweise). Antworte auf Deutsch.

**Hintergrund.** Wir untersuchen untere Schranken für den Tensorrang der Matrixmultiplikation ⟨3,2,m⟩, also 3×2 mal 2×m. Die Hopcroft–Kerr-Obergrenze ist 5m. Gegeben sei eine bilineare Zerlegung mit r Termen (A_t, B_t, C_t). Dabei ist A_t eine 3×2-Matrix mit den Spalten a_{t0}, a_{t1} und B_t eine 2×m-Matrix mit den Zeilen b_{t0}, b_{t1}.

- Für jede 2×2-Matrix M bilden wir die lineare Abbildung D_M: K^r → K^{3×m} mit den Spalten Σ_{ij} M_ij·a_{ti}⊗b_{tj}. Das ist die Kontraktion des inneren Index mit M.
- Aus der Zerlegung folgt D_M·E = tr(M)·Id. Dabei ist E: K^{3×m} → K^r die Auswertung der Ausgabefunktionale.
- Für spurfreies M ∈ sl₂ ergibt sich ein dreidimensionaler linearer Raum („Netz“) von Matrizen. Er ist äquivariant unter der Konjugation durch GL₂, die einem inneren Basiswechsel entspricht.
- Uns interessiert, wie der Rang dieses Netzes auf der nilpotenten Konik det M = 0 gegenüber dem generischen Rang abfällt, und ob sich dieser Abfall gegen die Zahl der Terme mit rk A_t = 2 bzw. rk B_t = 2 abschätzen lässt.
- Wir arbeiten über beliebigen Körpern, auch in Charakteristik 2. Dort ist die Einheitsmatrix spurfrei und sl₂ nicht einfach.

**Gesucht** sind Vorarbeiten, die bei dieser Frage helfen können, auch aus anderen Gebieten. Durchsuche mindestens diese Bereiche:

1. **Lineare Räume von Matrizen auf P²:**
   - Netze von Matrizen, Degenerationsorte, Räume konstanten oder beschränkten Rangs (Westwick, Eisenbud–Harris, Atkinson–Lloyd, Ellia–Menegatti, Landsberg–Manivel „Equivariant spaces of matrices of constant rank“, Boralevi–Faenzi u. a.);
   - Kern- und Kokernbündel auf P², Porteous- oder Chern-Klassen-Schranken für den Ort, an dem der Rang fällt;
   - besonders SL₂-äquivariante Räume, die durch die adjungierte Darstellung parametrisiert sind.
2. **Darstellungstheorie:**
   - Darstellungen des verallgemeinerten Kronecker-Köchers mit drei Pfeilen;
   - Moduln konstanten Rangs oder konstanten Jordan-Typs (Carlson–Friedlander–Pevtsova, Friedlander–Pevtsova, Bissinger, Worch);
   - der Rang auf dem nilpotenten Kegel bzw. dem restringierten Nullkegel von sl₂ in Charakteristik p, besonders p = 2.
3. **Komplexitätstheorie:**
   - Strassens Gleichungen für Tensoren mit drei Scheiben;
   - Koszul- und Young-Abflachungen (Landsberg–Ottaviani);
   - die Substitutionsmethode und die Originalbeweise für ⟨n,2,m⟩ (Hopcroft–Kerr 1971, Ja'Ja' und Ja'Ja'–Takche, Alekseev, Bläser, Shitov).
   - Frage dazu: Benutzt einer dieser Beweise ausdrücklich die Kontraktion des inneren 2×2-Index oder eine sl₂-Struktur?
   - Bekannt und nicht erneut zu suchen: Der Grenzrang von ⟨2,3,3⟩ über C ist 14 < 15 (Conner–Harper–Landsberg 2023). Methoden, die nur abgeschlossene Bedingungen benutzen, reichen also nicht an 5m heran. Gefragt sind deshalb nur Methoden, die die exakte Zerlegung benutzen.
4. **Neue Arbeiten 2025–2026, auch KI-gestützte:**
   - untere Schranken für ⟨n,2,m⟩ und kleine Formate (etwa Yang, Tsyganov u. a., Wang, Arbeiten zu ⟨3,3,3⟩ über F₂ und Z);
   - Suchverfahren (AlphaEvolve, Flip-Graphen nach Kauers–Moosbauer und Nachfolger);
   - die bekannten Unterbietungen der verallgemeinerten Hopcroft–Kerr-Schranke für ⟨4,2,5⟩ (Rang 32) und ⟨6,2,6⟩ (Rang 56?). Bitte die zweite mit Quelle bestätigen oder richtigstellen, und angeben, ob und wo die Zerlegungen öffentlich liegen und unter welcher Lizenz.

**Form der Antwort:**

- Eine Tabelle mit den Spalten Quelle (Autoren, Titel, Jahr, arXiv-Nummer oder DOI), genaue Fundstelle (Satz, Abschnitt, Seite), Aussage in einem Satz und „Was davon übertragbar wäre“.
- Danach eine kurze Liste der wichtigsten **Nicht-Treffer**: Bereiche, die du durchsucht hast, ohne Brauchbares zu finden.
- Zum Schluss höchstens fünf Sätze: Welche zwei Quellen würdest du zuerst lesen, und warum?
- Jede Quelle nur mit überprüfbarer Fundstelle. Bei Unsicherheit „nicht bestätigt“ schreiben. Nichts erfinden. Keine eigenen Beweise.
