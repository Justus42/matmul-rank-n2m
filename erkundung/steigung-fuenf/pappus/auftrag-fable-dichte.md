Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Wie dicht kann man sparen? Die wahre Steigung von ⟨3,2,m⟩

Außerhalb der Stufen. Repo `Justus42/matmul-rank-n2m`. Antwort auf Deutsch als eine Markdown-Datei mit der ersten Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken: „hergeleitet (Prosa)“, „übernommen (Quelle)“, „offen“. Keine Statuswörter. Du kannst nichts ausführen. Was du nicht von Hand rechnen kannst, beschreibst du als Messauftrag für Codex.

## Lage

**übernommen (Quelle)** — vorbehaltlich einer Prüfung nach Abschnitt 5, alle Verfahren mit Zertifikat und von mehreren Prüfern nachgerechnet:

- Dein Mechanismus (`claude/fable-pappus-mechanismus.md`) hat sich bewährt. ChatGPT hat Satz 3 und 4 gegengelesen, beide tragen (`chatgpt-gegenlese-pappus-satz3-4.md`). Dein F₂-Kandidat aus §4 trägt ebenfalls: ⟨3,2,17⟩ mit 84 Produkten über F₂ (Codex, PR #985).
- Ränge über jedem Körper außer F₂, mit Claim A (24m + 7 ≤ 5R für m ≥ 12):
  - R(⟨3,2,14⟩) = 69;
  - R(⟨3,2,15⟩) = 74;
  - R(⟨3,2,16⟩) = 79.
- Über F₂ gilt 83 ≤ R(⟨3,2,17⟩) ≤ 84.
- **m = 14 widerlegt deine Erwartung zu M7** (`chatgpt-pappus-m7.md`). Zwei Pappus-Keime teilen sich einen Term. Ergebnis: ℓ = 15, D = 18, e = 2, ε = 2, σ = 0, m = 14. Deine Satz-6-Klasse (disjunkte Träger) war also die bindende Annahme.
- Weitere Messungen:
  - M6 (ChatGPT): Keine Keime mit höchstens sieben Termen über F₃, F₄, F₅ (805 Strukturen, auch nichtlinear). Pappus mit acht Termen ist der kleinste Baustein.
  - m = 13, gesucht mit 64 Produkten (`chatgpt-pappus-m7-r64.md`): Bei zwei Pappus-Keimen mit Schnitt 2 oder 3 über GF(4) bis GF(8) scheitern alle Kandidaten mit D = 17 an der Q-Unabhängigkeit (Rang 38 statt 39).
- Untergrenzen: 63/13 ≈ 4,846 (Lean, geprüft) und 354/73 (Erkundung). Das Hasse-LP mit erzwungenem Δ_A = 0 bleibt bei 44/9 ≈ 4,889 stehen („Mauer 1“).
- Obergrenze der Steigung über jedem Körper außer F₂: 69/14 ≈ 4,929.

**hergeleitet (Prosa, Begleitchat)** — Aus deinem Satz 2 (σ = 2ℓ − 2D + 3e und ℓ − m = D − ℓ − e) folgt, dass die Ersparnis ℓ − m höchstens e/2 ist. Eine naive Kette aus k Keimen mit k − 1 gemeinsamen Termen und D = 9k hätte σ = 2 − k. Längere Ketten gehen also nur, wenn auch D sinkt.

## Ziel

**Bestimme, so weit du kommst, die wahre Steigung lim R(⟨3,2,m⟩)/m im exakten Split, oder engere die Lücke [4,846; 4,929] von einer Seite ein.**

Du hast freie Hand beim Weg. Mögliche Ansatzpunkte, ohne Verpflichtung:

- **Konstruktion:** Strukturen mit mehr Gewichten pro Term. Gesucht sind Überlappungen, die D senken (gemeinsame Punkte, nicht nur gemeinsame Terme), Kreise aus Keimen, Gewichtsräume als Tanner-Codes mit guter Rate, andere Grundkonfigurationen als Pappus.
  - Jede Familie mit e Gewichten auf ℓ Termen und σ = 0 gibt die Steigung 6 − ℓ/(ℓ − e/2).
  - Unter 69/14 kommt man genau dann, wenn (e/2)/ℓ > 1/15 ist, zum Beispiel mit e = 4 und ℓ ≤ 29.
- **Schranke:** eine allgemeine Ungleichung der Form ε − σ ≤ c·ℓ für alle farbdirekten, fächerreinen Kerne (oder ohne diese Annahmen), mit einem klaren c. Sie gäbe im exakten Split eine Untergrenze. Dabei wäre zu zeigen, wo die Q-Unabhängigkeit bei m = 13 bricht und ob das allgemein gilt.
- **Fälle mit Defekt (Δ > 0):** Lässt sich der exakte Split ohne Verlust erzwingen, oder braucht der Fall mit Defekt eine eigene Schranke?
- **F₂:** das Analogon mit Fano-Keimen, also überlappende Fano-Keime für eine kleinere Breite als 17.

## Lieferung

1. Die Kernaussage, genau formuliert, mit Beweis oder Skizze und ehrlich markierten Lücken.
2. Messaufträge für Codex, die die Aussage testen oder eine vorgeschlagene Konstruktion als Verfahren bauen.
3. Zum Schluss eine Zeile: die Steigungsschranken je Körperklasse nach deinem Stand, mit Herkunft.

**Abbruchregel:** Bleibt nur eine Umformulierung des Bekannten, sag das klar und hör auf.
