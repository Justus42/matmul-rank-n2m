Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: den B-Anteil des Diagonalkerns in Charakteristik 2 beschränken

Ergebnis als neue Datei `chatgpt-diagonalkern.md`; Justus legt sie unter `erkundung/char2-allgemein/` ab. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — Über jedem Körper liegt die Schranke des Projekts bei 591/122, bei 2 ≠ 0 bei 606/125 (Grenzanalyse `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` §2, Anhang A). Die Kette zu 606/125 braucht 2 ≠ 0 an zwei Stellen (`quadratisch/claudecode-606-char2.md`):
- Q19 hat einen charakteristikfreien Ersatz.
- Die Injektivität des quadratischen Zeugen (Q17/Q18) hat keinen. In Charakteristik 2 bleibt der Kern δ_T des Dreieckszeugen, ein Koszul-Anteil y ∈ T_E und ein Diagonalanteil e₀ + a₁²e₁ + a₂²e₂ = 0. Bekannt ist δ_T ≤ min(h* + v + B, 2v + B, 2N, 2(N − t) + B).

**übernommen (Quelle)** — Rechnung des Begleitchats mit dem LP aus Grenzanalyse Anhang A, Modell „all“, je eine Zusatzzeile:

| Zusatzzeile | Steigung über jedem Körper |
|---|---|
| keine | 591/122 ≈ 4,84426 |
| δ_T ≤ (3/2)N | 1347/278 ≈ 4,84532 |
| δ_T ≤ N oder δ_T ≤ d | 63/13 ≈ 4,84615 |
| δ_T ≤ N/2 | 412/85 ≈ 4,84706 |
| δ_T ≤ 2v oder δ_T ≤ h* + v | 606/125 = 4,848 |
| δ_T = 0 | 606/125 |
| δ_T ≤ B oder δ_T ≤ u + N | 591/122 (kein Gewinn) |

**Die ganze Lücke zwischen Charakteristik 2 und ungerader Charakteristik ist also der Summand B in den bekannten Kappen.** Am optimalen Punkt ist v = h* = 0, δ_T = 2N.

**übernommen (Quelle)** — Frühere Versuche:
- V-Q1 (`versuche/V-Q1-diagonalkern-rang-drei.md`): K35a schließt nur Tripel vom Rang eins aus. Tripel vom Rang zwei führen auf A²f = B²g mit unabhängigen f, g ∈ E und Linearformen A, B. Ein Ausschluss müsste die Ω-Bedingung benutzen und K35a über dem algebraischen Abschluss sichern.
- Die Kernungleichung (`chatgpt-kernungleichung.md`) und die Messung (`messung-p-delta.md`) entscheiden nichts: In allen gemessenen Verfahren ist N ≤ 3 und K₂ = 0.

## Ziel

1. **Herkunft des B-Summanden:** Zeige genau, an welcher Stelle der Herleitung von δ_T ≤ h* + v + B bzw. 2v + B der Summand B entsteht. Gemeint ist: welcher Teil des Diagonalkerns auf ψ(H) abgebildet wird, statt auf E.
2. **Hauptziel, in dieser Reihenfolge:**
   - δ_T ≤ 2v oder δ_T ≤ h* + v (gibt 606/125 über jedem Körper);
   - sonst δ_T ≤ N, δ_T ≤ d oder eine andere Kappe aus der Tabelle (gibt 63/13);
   - sonst irgendeine Kappe δ_T ≤ cN mit c < 2 oder ein Abzug der Form δ_T ≤ 2v + B − f mit extensivem f.
   Jeweils mit der Zeile, die du ins LP einsetzt, und dem neuen Wert. Der Satz muss in Charakteristik 2 gelten. Sag, wo er anderswo gebraucht wird.
3. **Werkzeuge,** die bisher nicht auf δ_T angewandt wurden:
   - die Ω-Bedingung aus V-Q1 (Tripel auf Ω proportional zu n^[2], auf einem Büschel von Rohgeraden getragen);
   - die charakteristikfreien Bausteine aus Wegekarte §5.1: Split-Flattening, Spurdualität (sl₂), die Koszul-Schicht k₂ = 0, Hasse-Ableitungen;
   - die neuen Identitäten GK1, GK2 und GK5 aus `quadratisch/chatgpt-globale-kopplung.md`, falls sie den B-Anteil sehen;
   - die Rechteckregel BL5 aus `quadratisch/chatgpt-rangschranke-bloecke.md`, die bei 2 = 0 über eine zweite Anwendung von IT3 läuft.
4. **Gegenprobe:** Wenn sich der B-Anteil nicht beschränken lässt, beschreibe ein lokales Modell mit δ_T > 2v + h* in Charakteristik 2. Prüfe, ob es mit den vollen Brent-Identitäten verträglich ist. Ein echtes Verfahren mit großem B-Anteil würde den Weg zu 606/125 in Charakteristik 2 schließen.
5. **Prüfsteine:**
   - die HK-Konstruktion m = 3, r = 15 in Charakteristik 2 (Wegekarte §5.2);
   - die vier Profile #3, #6, #8, #16;
   - Antigravitys Familie `4Om+k·HK` in Charakteristik 2 (dim H_λ = k bis 3; `quadratisch/antigravity-ausnahmegerade.md`).
   Wo die Größen nicht angegeben sind, sag das, statt sie zu schätzen.
6. **LP:** Führe das Skript aus Grenzanalyse Anhang A selbst aus, mit deiner neuen Zeile. Gib Code, Rohausgabe und das rationale Zertifikat an. Prüfe die Tabelle oben nach.

## Lies

- `CLAUDE.md`, `versuche/README.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`, `versuche/V-K1-koszul-kette-untere-schranke.md`
- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` §0, §1.4, §2, Anhang A
- `erkundung/char2-allgemein/bestandsaufnahme.md`
- `erkundung/char2-allgemein/chatgpt-kernungleichung.md`
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0, §2.1
- `erkundung/char2-allgemein/chatgpt-e11-deltaA-eins-gram.md` §3, §6.2
- `erkundung/char2-allgemein/messung-p-delta.md`
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.2, §2.1, §5
- bei Bedarf `erkundung/steigung-150-31/quadratisch/chatgpt-globale-kopplung.md` §2, §3 und `chatgpt-rangschranke-bloecke.md` §2.2

Nicht öffnen: Dateien `pruefung-*.md`, `opus-gegenlesung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil: welche Kappe hergeleitet ist und welche Steigung daraus über jedem Körper folgt; oder Gegenmodell; oder offen mit genauer Restlücke.
- Jeder Schritt nennt die benutzte Gleichung. Charakteristik-2-Stellen ausdrücklich markieren. Rechnungen mit Code und Rohausgabe im Anhang.
