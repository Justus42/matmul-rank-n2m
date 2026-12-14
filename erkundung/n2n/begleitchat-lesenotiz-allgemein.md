Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Verallgemeinerung auf ⟨n,2,n⟩, n ≥ 5 (ChatGPT, 14.12.2026)

Zu `chatgpt-allgemeiner-gemeinsamer-kern.md` (Lesestand `379ea8c`). Auftrag aus dem Begleitchat; von Justus in den Begleitchat gegeben, unverändert abgelegt.

## Anspruch

übernommen (ChatGPT, ungeprüft). R_K(⟨n,2,n⟩) ≥ n² + 3n − 2 für alle n ≥ 5 über jedem Körper, ein Produkt über Yangs Schranke. Weg wie bei ⟨5,2,5⟩. Die Sternabschätzung mit δ für allgemeines n lautet h − l ≥ (n−3)ρ + δ + (n−5)(l−ρ)/2. Mit Yangs Gl. (1), h − l ≤ (n−1)(n−3), folgen ρ = n−1 und δ = 0. Gemeinsamer eindimensionaler Kern, Symmetrie (S), Quadrikenschluss mit n(n+1)/2 > 3n − 3.

## Was der Begleitchat nachgesehen hat

hergeleitet (Prosa).

- Die Verallgemeinerung deckt sich mit der Skizze, die der Begleitchat vorab gegeben hatte. Die Umformung in (4) ist nachgerechnet: (n−2)ρ + δ + (n−3)(l−ρ)/2 − l = (n−3)ρ + δ + (n−5)(l−ρ)/2.
- Die Schwelle n ≥ 5 ist plausibel. Bei n = 4 ist der l-Koeffizient negativ, dort erzwingt nichts die Gleichheit; das passt zum aufwendigen Beweis für ⟨4,2,4⟩.
- Konsistenz mit bekannten Werten: Hopcroft–Kerr gibt (3n² + n)/2, und (3n² + n)/2 − (n² + 3n − 2) = (n−1)(n−4)/2 ≥ 0. Die neue Schranke widerspricht also keiner bekannten Obergrenze. Bei n = 4 fällt sie mit dem Lean-Ergebnis 26 zusammen, obwohl dieser Beweis dort nicht greift.
- Die Rechteckfälle m > n sind ehrlich als offen markiert.

## Nächste Schritte

offen.

1. Die Gegenlesung durch Claude Code (Opus, high) sollte die allgemeine Fassung prüfen, mit ⟨5,2,5⟩ als Spezialfall. Positivkontrolle an Hopcroft–Kerr-Verfahren für n = 5 und n = 6.
2. Danach ein Nicht-Claude-Modell, Literaturwache, Entscheidung über ein Lean-Paket.
