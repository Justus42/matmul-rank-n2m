Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Chats zu `claudecode-char2-r0-sieben-vplus.md` (PR 494)

Der Chat außerhalb der Stufen hat die Datei am 05.12.2026 gelesen, und zwar §0, §1.1, §6 und die Gliederung. Das ist keine Prüfung nach Abschnitt 5.

## Inhalt

- **Ergebnis.** Der schädliche Zweig für V₊ ≠ 0 ist nicht ausgeschlossen. Die fehlende Aussage ist (V) in §6, mit den Teilen (V_a), (V_b) und (V_c).
- **Reduktion.** Nach der Form q = Q/Ψ₀ gibt es drei Fälle:
  - (c) ist ein lineares System Λ_Q mit 27 Unbekannten.
  - (a) und (b) sind additive Systeme. Für sie gibt es ein von τ freies Kriterium über einen absteigenden Raum M_∞.
- **Rechnung an Zufallspaaren** (allgemeine Paare sowie Modelle mit |S| = 6 bzw. 8): Alle drei Fälle sind dort ausgeschlossen. In (a) und (b) trägt die Konstantenfreiheit von v².
- **Nichtentartung in p\*.** Diese Herleitung in §1.1 hat der Chat nachgerechnet. Aus v²|_{p*} = 0, ker T_{p*} = K w*|_{p*} und C₀(v¹)(p*) ≠ 0 folgt Tv|_{p*} ≠ 0 für jedes v ∉ K v² + K w*.

## Kontrolle

- SHA-256 stimmt.
- Lauf mit `python3 -I -B`: Exitcode 0, `violations: 0`, 54,4 s.

## Einordnung des Chats

- **Die fehlende Aussage verschiebt sich von Runde zu Runde**, von (F2) über (F2′) zu (V). Die Belege an Zufallsdaten sind jedes Mal einheitlich, ein Ausschluss für die tatsächlichen Daten fehlt aber weiterhin.
- **Am ehesten erreichbar ist die von S freie Fassung von (V)** (§6, letzter offener Punkt). Sie ist eine Aussage über eine algebraische Familie mit wenigen Bedingungen, nämlich nur denen in p* und q. Sie ließe sich vielleicht durch exakte Rechnung über dem Funktionenkörper und explizite Beschreibung des Ausnahmeorts entscheiden, statt durch Stichproben.
- **Für die Charakteristik 2 bleiben außerdem** M_q ≢ 0, die Teilerfremdheit und d > 0 offen.
