Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: R(⟨5,2,5⟩) ≥ 38 (ChatGPT, 14.12.2026)

Zu `chatgpt-525-gemeinsamer-kern.md` (Lesestand `2dcf30e`). Von Justus in den Begleitchat gegeben, unverändert abgelegt.

## Anspruch

übernommen (ChatGPT, ungeprüft). Beweisvorschlag für R_K(⟨5,2,5⟩) ≥ 38 über jedem Körper; mit Hopcroft–Kerr also 38 bis 40. Weg: Bei r = 37 erzwingen Yangs Ungleichungen Gleichheit. Eine präzisierte Sternabschätzung h ≥ l + 2ρ + δ liefert dann δ = 0 und einen gemeinsamen eindimensionalen Kern aller F_i. Daraus folgt eine generische Symmetrie b(Ex) = μ ⊙ a(x). Die Ableitungs- und Quadrikenmethode aus Satz C des ⟨4,2,4⟩-Beweises schließt sie aus: 15 Quadriken, aber dim P ≤ 12.

## Was der Begleitchat nachgesehen hat

hergeleitet (Prosa, eigene Durchsicht, keine vollständige Gegenlesung).

- Yangs Gl. (1) (arXiv:2609.14393v3, abgerufen 14.12.2026) lautet (n−1)·dim U + dim U^∧(n−1) − dim ker H ≤ rk L + (n−1)·dim(ker W/J). Für n = 5, r = 37: dim U = 5, dim U^∧4 = 6·5 = 30, dim(ker W/J) = 12 − 5 = 7. Das gibt 20 + h ≤ l + 28, wie im Text.
- Yangs Lemma 13 (h ≥ 2ρ + l für n = 5) und Lemma 14 (ρ ≥ 4) zusammen mit Gl. (1) erzwingen schon die Gleichheit ρ = 4, h = l + 8. r = 37 ist also genau Yangs Gleichheitsfall; neu ist der Zusatz δ.
- Nachvollzogen ohne Fehlerfund: die Sternrechnung (2) und (3) einschließlich dim H(Γ) = 3ρ + δ; ρ ≥ 4 aus SN-L; (5) und (S); die Identitäten (6) und (7) mit ihren Vorzeichen; §4.2 (Monome landen in P); §4.3 in beiden Charakteristiken.
- Nicht selbst geprüft: Yangs Lemma 6 (starke Normalisierung) und Lemma 10 im Wortlaut. Laut Abruf ist die Definition von Φ in der HTML-Fassung verstümmelt; der Text stützt sich auf Gl. (1) als Ungleichung.
- Literatur: eine kurze Websuche (14.12.2026) fand keine frühere Schranke 38 für ⟨5,2,5⟩; Yang selbst nennt ⟨5,2,5⟩ nicht. Das ist keine Literaturwache.

## Einschätzung

hergeleitet (Prosa). Kurz, geschlossen und in den Einzelschritten nachrechenbar. Er stützt sich auf schon formalisierte Methoden (Satz C, Transposition bei ⟨4,2,4⟩). Wenn er trägt, ist das eine neue Schranke für ein klassisches Format und ein Kandidat für ein Lean-Paket und einen späteren Eintrag.

## Nächste Schritte

offen.

1. Unabhängige Gegenlesung durch Fable (über die Claude-App), danach durch ein Nicht-Claude-Modell, zuerst §2.1 und §4.
2. Literaturwache zu ⟨5,2,5⟩ und zu Arbeiten, die Yang zitieren.
3. Danach Entscheidung über ein Lean-Paket.

## Nachtrag 15.12.2026, 18:10: Werkzeuge von ⟨4,2,10⟩ übertragen

`chatgpt-525-werkzeuge.md` (ChatGPT, Lesestand `b54f576`): **47 → 19.** Die Bilanz wird zu υ = 12 + l − h = Δ + η₁ + η₂; sie reproduziert Yangs h − l ≤ 12. Neu hinzu kommen Wurzelargumente auf konstanten Scheiben und Hüllen: (FR5), (SV5), (STR5), (ROOT+). Dazu kommen (Z3-525), wonach eine konstante Dreierscheibe l_Z ≥ 5 und ρ_Z ≥ 4 hat, die Punktklassen bei Δ = 0, die Dualklassifikation bei Δ = 1 und der Hüllenschluss (PAIR+)/(DELTA+)/(H6). Damit fällt Δ = 0 in allen T-Profilen. Δ = 1 fällt bei δ ≥ 2 oder l ≤ 6, und alle T3 fallen. Das abstrakte Büschelmodell (Ex) verletzt die Wachstumsschranke (W5): Es bräuchte A′B′ ⊆ B mit dim A′ = 4 und dim B′ = 3, also dim A′B′ ≥ 6 > 5. Die Konduktorkette überträgt sich nur zum Teil. Bei vier Sternen hat die Kompatibilitätsabbildung den Typ U⁴ → L⁶, die Profilaugmentation aber U⁶ → L⁴, deshalb fehlt die Steuerung über h.

Vom Begleitchat neu laufen lassen: Das Zählprogramm in §6 gibt dieselbe Ausgabe, 28 ausgeschlossen und 19 übrig, mit derselben Schlupfverteilung. Die Herleitungen hat der Begleitchat nicht geprüft. Die Gegenlesung ist an Opus beauftragt.

## Nachtrag 15.12.2026, 18:30: Gegenlesung

`opus-gegenlesung-525-werkzeuge.md` (#1286, Opus, Lesestand `66140be`): **trägt** an allen vier Prüfpunkten. Insbesondere stimmen die Sternkerne von Produktnormalform und Hülle auf der generischen Zweierscheibe als Teilraum überein, daraus folgt (DELTA+), und (H6) trägt. Eine Lücke gibt es: ID 75, γ = 1 ist nur bei nichtkonstantem R_z ausgeschlossen. Das ist eine Verzweigungsbedingung, ID 75 bleibt ohnehin im Rest. Opus hat die Restliste aus den 82 Profilen unabhängig neu berechnet und kommt auf dieselben 19. Die 28 Ausschlüsse verteilen sich so: 15 allein über Dualspalt null, 11 zusätzlich über Dualspalt eins, 2 über den V-Filter. Nächste Runde: V (8) und T (11) getrennt an ChatGPT.
