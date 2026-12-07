Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zur Restlücke des Atomtests

Gegenstand: `chatgpt-atomtest-iteration.md` (ChatGPT, Auftrag `../auftrag-chatgpt-atomtest-iteration.md`, Lesestand `main` bei `468dcc2`, SHA-256 der Datei beginnt mit `1e43a4d7ec456e77`). Von Justus übergeben, unverändert abgelegt.

**übernommen (Quelle)** — ChatGPT meldet für den Fall d = d_Ω = 1, g = d_Y = 0:
- **FP5-Grad 1 entfällt über jedem Körper (IT4).** Dort gilt t_λ = 0.
  - Werkzeug ist eine duale Regel (IT3): Ist auf dem Träger der Form l eine konstante linke Richtung r mit proportionalen Rohzeilen A_r, B_r, dann ist lE_r = 0.
  - Sie folgt aus der Symmetrie R_iB_kJ = R_kB_iJ (Minorenrelation) und der vollen Zerlegung F^r = C ⊕ B₀J ⊕ B₁J ⊕ B₂J (T7).
  - Im Grad 1 ist B₁ = 0 auf dem Träger, also verschwindet l auf Ω. Das widerspricht L(b₀c_λh₀) ≠ 0.
- **Grad 0, neue notwendige Bedingung (IT7):** Die Rohmatrizen auf dem Träger von L müssen den ganzen vierdimensionalen Raum V₀ ⊗ F₀² aufspannen. Jede gemeinsame Rohrelation auf Ω und den Y-Fasern der Geraden schließt aus. In Charakteristik 2 bleibt eine Zwischenmöglichkeit, die FE erledigt.
- **Grad 0 mit drei einfachen Ω-Fasern (IT8 bis IT14):**
  - Der projizierte Quadratikraum ist konstant, und χ_B(C ∩ F^Ω) = 0.
  - Die Y-Fasern auf der Geraden koppeln über konstante Abbildungen F_y. Diese müssen zusammen mindestens Rang 5 haben (IT-Y).
  - Daraus folgt: Mit drei einfachen Ω-Fasern und genau vier einfachen Y-Fasern geht es nicht. Offen bleibt nur der Rang-eins-Fall mit einer doppelt wirksamen Y-Faser.
- **Restlücke im Grad 0 allgemein (IT17):** G(KH_λ) ⊆ ker(xc|_V). Bekannt ist nur die schwächere Stabilität IT16.
- **Lokaler Drei-plus-vier-Versuch (§6):** kein Gegenverfahren. Er scheitert generisch an der Quadratikdimension und an den Ausgabeidentitäten.

**hergeleitet (Prosa)** — Vom Chat nachgesehen:
- **IT3:**
  - Aus sA_r + tB_r = 0 mit konstanten s, t folgt B_r = λE_r auf dem Träger, mit einem einzigen λ ∈ F: λ = 1/z bei t = 0, sonst λ = 1/(z − t/s) bzw. B_r = 0.
  - Dann ist R_iB_rJ = λ·lE_iE_rJ = 0, denn E_rJ ⊆ C, E_iC ⊆ Q und l ∈ Q^⊥.
  - Mit der Symmetrie annulliert R_r = lE_r den Raum C und alle B_iJ. Die Zerlegung T7 gibt R_r = 0.
  - Schlüssig, unter der Voraussetzung, dass T7 so gilt, wie dort angegeben (W_out bildet ⊕B_iJ isomorph auf die drei Ausgabekopien ab, C = ker W_out).
- **IT4:** Im Grad 1 ist die neue Zeile 1 auf dem Träger E₁ = α mit B₁ = 0. IT3 gibt l_tα_t = 0, und α_t ≠ 0 auf Ω, weil die Rohspalten dort Rang 2 haben. Schlüssig.
- **Skript §6.1:** in Claude Science neu ausgeführt (SymPy 1.14, exakt). Die Ausgabe stimmt mit §6.2 überein, unter anderem det = 24, generische Ränge 5, 7, 4, 4 und Rang 7 statt nötiger 11.

**hergeleitet (Prosa)** — Einordnung:
- Der Grad-1-Ausschluss ist das erste vollständige Teilergebnis zum kleinsten Fall von (9). Er gilt in jeder Charakteristik, ohne Spezialnormierung.
- Der Rest des kleinsten Falls ist jetzt eng:
  - Grad 0 mit vollem Rohspann (IT7);
  - bei drei einfachen Ω-Fasern mindestens fünf Y-Kopplungsdimensionen auf der Geraden;
  - sonst mehr Ω-Fasern oder mehrfach besetzte Ω-Fasern.
- Nach dem Abbruchkriterium der Wegekarte ist das weiter ein Kleinfallresultat. Es zeigt aber, dass die vollen Ausgabeidentitäten (T7) ein Hebel sind, den die Büschelsymmetrie allein nicht hat. Das könnte auch für d_Ω > 1 tragen.
- Der Suchauftrag an Antigravity (`../auftrag-antigravity-ausnahmegerade.md`) ist entsprechend angepasst: kein Grad 1 mehr, und bei drei einfachen Ω-Fasern mindestens fünf Y-Fasern.

**offen** — Vom Chat nicht im Einzelnen gelesen:
- IT8 bis IT14, besonders die Konstanz von Q_B und IT9;
- die Charakteristik-2-Stelle in IT6;
- §5 (IT15 bis IT17).

Eine Gegenlesung durch ein anderes Modell steht aus. Sie lohnt vor allem für IT3, IT4 und T7, weil darauf künftig aufgebaut werden kann.
