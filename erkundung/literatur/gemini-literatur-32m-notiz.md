Außerhalb der Stufen, ungeprüft, kein Status.

# Notiz zum Literaturbericht ⟨3,2,m⟩ (Gemini Deep Research, 5.12.2026)

Gegenstand: `erkundung/literatur/gemini-literatur-32m.pdf`, 24 Seiten. Der Bericht stammt aus Gemini Deep Research in der Gemini-App und wurde mit einem Prompt des Chats erstellt. Justus hat ihn als PDF übergeben, er ist unverändert abgelegt. Gelesen hat ihn der Chat außerhalb der Stufen am 05.12.2026. Das ist keine Prüfung nach Abschnitt 5.

## Kernaussagen des Berichts

Alles hier ist übernommen (Quelle) und nicht einzeln nachgeprüft.

- **Obere Schranke:** 5m für m ≥ 3 (Hopcroft–Kerr 1971, über jedem Ring). Kein bilinearer Algorithmus für ⟨3,2,m⟩ mit weniger als 5m Produkten ist bekannt, in keiner Charakteristik. Geprüft wurden der FMM-Katalog, AlphaTensor, Flip-Graph-Suchen und AlphaEvolve.
- **Allgemeine Vermutung von Hopcroft und Kerr für ⟨p,2,n⟩:** Für p ≥ 4 ist sie durch Gegenbeispiele widerlegt (AlphaEvolve, Kauers–Moosbauer). Für p = 2 ist sie über jedem Körper gezeigt (Shitov 2026, Preprint). Für p = 3 ist sie offen ab m = 9, bis m = 8 bestätigt.
- **Exakte Ränge über jedem Körper:**
  - m = 2: Alekseyev 1985
  - m = 3: Burichenko 2024
  - m = 4, 5, 6: Yang und Tsyganov et al. 2026, Preprints
  - m = 7, 8: die Palomar-Einträge dieses Projekts, im Bericht als unbegutachtet gekennzeichnet

  Damit ist m = 9 nach dem Bericht der kleinste offene Fall, mit 44 ≤ R ≤ 45.
- **Charakteristik 2:**
  - Ja'Ja'–Takche 1985: R_{F₂} ≥ ⌈105m/23⌉
  - D'Ambrosio 2026: R_{F₂}(⟨2,3,4⟩) = 20, Zenodo
  - Seit September 2026 sind diese Schranken von den körperunabhängigen Schranken überholt.
- **Steigung:** Nach dem Bericht ist keine Schranke R ≥ c·m mit c > 4,8 bekannt.
- **Zusammengefasst** folgt aus Yang v3 und den Familienschranken dieses Projekts R ≥ ⌈(24m+4)/5⌉ für m ≥ 4. Vom Chat nachgerechnet für alle fünf Restklassen: 24k+1, 24k+6, 24k+11, 24k+16, 24k+20.

## Kontrolle des Chats

- Eine Websuche am 05.12.2026 bestätigt die Kernquellen: Yang (arXiv:2609.14393, Abstract mit ⌈(24m+2)/5⌉), Tsyganov et al. (arXiv:2609.22054, R(⟨3,2,5⟩) = 25) und Wang (arXiv:2603.07280). D'Ambrosio (Zenodo) wird in arXiv:2610.01639 zitiert.
- Nicht geprüft sind die Angaben zu Tomar (arXiv:2610.11823), zum FMM-Katalog, zu Burichenko und zu Nazarov 2023/2024. Für den Volltext von Nazarov hat der Bericht selbst keinen Zugang gemeldet.
- Abgleich mit `lit/QUELLEN.md`: Dort fehlen D'Ambrosio, Burichenko, Ja'Ja'–Takche, Alekseyev, Kauers–Moosbauer, Tomar sowie Rudich–Rousseau. Die Liste zu ergänzen ist Sache der Stufen bzw. des Palomar-Chats, nicht dieser Notiz.

## Einordnung für das Projekt

- **Die Erkundungsergebnisse mit Lean-Dateien wären neu, wenn sie halten.** Die README führt sie ohne Status. Darunter sind 606m ≤ 125R, also Steigung ≈ 4,848 in Charakteristik ≠ 2, und R(⟨3,2,9⟩) = 45 in Charakteristik ≠ 2. Nach dem Bericht kennt die Literatur keine Steigung über 4,8. Der Fall m = 9 ist dort der kleinste offene Fall. Beide Ergebnisse haben schon Lean-Dateien. Ihnen fehlt nur das Prüfverfahren nach Abschnitt 5.
- **Es gibt Wettbewerb:** Mehrere Gruppen arbeiten 2026 mit KI-Modellen an genau diesen Formaten (Yang, Tsyganov et al., Shitov, Wang).
- **Die Prosa zu m = 10 und 11 ist dagegen weit von einer Lean-Fassung entfernt.**

## Formales

Die PDF ist unverändert abgelegt. Die Notiz beginnt mit der Statuszeile. Die Wörter „bewiesen“ und „gelöst“ verwendet sie nicht als eigenes Urteil.
