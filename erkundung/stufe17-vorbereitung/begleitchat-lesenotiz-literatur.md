Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Gemini Deep Research zur Neuheit der Stufe-17-Sätze (17.12.2026)

Quelle: `erkundung/literatur/gemini-deep-research-plus-eins-2026-12-17.pdf`, 22 Seiten, Prompt im Begleitchat vom 17.12. Ohne Status. Sie ist Vorarbeit für die Literaturwache der Stufe 17, keine Wache nach Abschnitt 7.

## Kernaussagen

- **Satz 1 (Yang + 1):** neu außer bei ⟨4,2,4⟩, das wir selbst registriert haben (B-034). Yang v3 ist die neueste Fassung. Alle klassischen und geometrischen Schranken sind schwächer.
- **Satz 2 (Stapleton + 1):**
  - Die Formel ist asymmetrisch. Stark ist sie in der Orientierung 3 ≤ p ≤ n ≤ m.
  - Für p > m ist Bläser 1999 (Comput. Complexity 8) am wörtlichen Tripel stärker. Der Satz ist dort nicht falsch, nur schwächer.
  - Stärkere Schranken auch in dieser Orientierung:
    - über jedem Körper: Bläser FOCS 1999 bei quadratischen Formaten ab n = 8, dazu Substitutionsfolgerungen ab ⟨10,10,11⟩;
    - über ℂ: Landsberg 2014 bei ⟨n,n,n⟩ ab n = 8, bei ⟨m,p,m⟩ mit 8 ≤ p ≤ m und bei ⟨n,n,m⟩ mit n ≥ 8 und m ≤ 2n − 8;
    - über GF(2): Wu und Peng mit ⟨3,4,4⟩ ≥ 32 und ⟨4,4,4⟩ ≥ 39; Tomar erreicht dieselben Werte wie wir.
- **Satz 4 (⟨3,3,m⟩ ≥ 6m + 2, m ≥ 5):** über keinem Körper eine gleich starke oder stärkere Schranke gefunden.
- **Satz 5:** ⟨4,2,5⟩ = 32 bei 2 ≠ 0 ist neu. Über GF(2) ist 33 (Hopcroft–Kerr) die beste Obergrenze. Ein öffentlicher Check (wbeni95/complexity-pairs-dataset) sagt, AlphaEvolves 32er-Zerlegung habe keine 2-ganze äquivalente Form.
- **Nicht auffindbar:**
  - **Peng–Wu, „All-field lower bounds for three small matrix multiplication tensors“** (github.com/zxcipo753/all-field-matmul-lower-bounds). Weder das Repo noch der Titel ist öffentlich auffindbar, und das GF(2)-Papier derselben Autoren erwähnt es nicht.
  - **Sun, binär ⟨3,3,4⟩ ≥ 28.** Tomar lässt {27, 28, 29} offen.
  - **Stapletons Volltext** (Zenodo 24732045) ist nicht abrufbar.

## Folgen

1. **Peng–Wu und Sun gehören nicht in den Eintragstext,** solange sie nicht belegt sind. Beide stammen aus der Vorarbeit `erkundung/format-npm/chatgpt-literaturwache-stapleton-plus-eins.md`. Damit entfällt „6m + 2 für jedes m ≥ 1“:
   - m = 1, 2, 3 sind belegt (9, 15, 21);
   - für m = 4 ist über jedem Körper nur Bläser 2003 mit 24 belegt, gegen 26.
   
   Der Eintragstext ist entsprechend angepasst.
2. **Satz 2:** Der Eintragstext nennt die Orientierung 3 ≤ p ≤ n ≤ m und die Bereiche, in denen andere stärker sind. Die Aussage in Lean bleibt; sie ist für alle p ≥ 3 richtig.
3. **Die Literaturwache der Stufe** soll Peng–Wu, Sun und Stapletons Volltext gezielt nachsehen.
4. **Möglicher Zusatz:** Die Lücke bei m = 4 (⟨3,3,4⟩ ≥ 26 über jedem Körper) wäre klein. Astras Werkzeuge für m = 5 und 6 könnten auch m = 4 tragen. Das ist nicht für Stufe 17.

## Nachtrag 17.12.2026, 9:00: Peng–Wu und Sun sind doch öffentlich

Dot hat beide Quellen gefunden. Der Begleitchat hat sie selbst nachgesehen.

- **Peng und Wu, „All-field lower bounds for three small matrix multiplication tensors“,** 9. Dezember 2026. Repo `zxcipo753/all-field-matmul-lower-bounds`, Kopf `46e9f51`, geklont. Theorem 1.1: Über jedem Körper gilt R(⟨3,3,4⟩) ≥ 26, R(⟨3,4,4⟩) ≥ 32 und R(⟨4,4,4⟩) ≥ 37. Ihr Text zitiert unser ⟨2,4,4⟩ = 26 (B-034). Den Beweis haben wir nicht geprüft.
- **Wusiyuan Sun, `Lotus-in-Igne/rank334-f2`,** 3. Dezember 2026: R(⟨3,3,4⟩) ≥ 28 über F₂, Lean-Satz `Lower28.bilinear_rank_ge_28`. Gelesen ist nur die Repo-Seite.

**Folgen:**
- Deep Research hat in diesen beiden Punkten danebengelegen. Gefunden hat es Peng–Wu und Sun nicht, obwohl beide öffentlich sind.
- „6m + 2 für jedes m ≥ 1“ darf wieder in den Begleittext. Dabei bleibt klar getrennt, was Literatur ist (m ≤ 4) und was Lean (m ≥ 5).
- **Neu für Satz 2:** Peng–Wu ist **über jedem Körper** stärker bei ⟨4,3,4⟩ (32 > 31) und ⟨4,4,4⟩ (37 > 35). Das steht jetzt im Eintragstext. Die Literaturwache der Stufe muss es bestätigen.
