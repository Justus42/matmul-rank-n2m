Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Wegekarte zur Steigung 5 für ⟨3,2,m⟩

Übersichtsarbeit eines Modells außerhalb der Claude-Familie. Ergebnis als neue Datei `chatgpt-wegekarte-steigung-fuenf.md`; Justus legt sie ab. Kein Lean-Lauf nötig. Lies auf `main` des Repos `Justus42/matmul-rank-n2m` und nenne den Commit.

## Ziel

Hopcroft und Kerr geben R_K(⟨3,2,m⟩) ≤ 5m. Das Projekt hat bisher untere Schranken mit Steigungen bis 1647/340 ≈ 4,844 über jedem Körper und Yang + 1 (24m + 7 ≤ 5R). Gefragt ist eine ehrliche Karte:

- Welche Forschungswege können **nicht** zur Steigung 5 führen, und warum?
- Welche Wege bleiben deshalb für dieses Ziel übrig, und was müsste auf jedem von ihnen als Nächstes gelingen?

Trenne dabei drei Zielstärken und sage bei jedem Weg, welche er höchstens erreichen kann:
- **(Z1)** Steigung 5 asymptotisch: Für jedes ε > 0 gilt R ≥ (5 − ε)m für alle großen m.
- **(Z2)** R ≥ 5m − c mit fester Konstante c.
- **(Z3)** R = 5m (für alle m ab einer Schwelle oder für alle m ≥ 3).

## Kontrollpunkte

1. **Bestandsaufnahme der Wege.** Stelle jeden Ansatz im Repo mit seiner besten erreichten Steigung zusammen, mindestens:
   - die Substitutionsmethode mit skalarer Defektbuchhaltung und linearem Programm (Steigungen 198/41 bis 1647/340, 591/122, 606/125);
   - die projizierte Rangschranke (9) und gerichtete Ränge (Ziel 39/8 bei 2 ≠ 0);
   - die nächste Koszul-Schicht (Weg (c) der Grenzanalyse);
   - Abflachungen, Split-Flattening-Überschuss Δ_A, Blockorthogonalität;
   - Restprofil-Ausschlüsse für kleine m und die Familien in m ≡ 2, 3 mod 5 (Induktion über m);
   - Rechnersuchen (SAT, Flip-Graph, lokale Suche) und Empirie an echten Verfahren.
2. **Art der Grenze.** Ordne jeder Obergrenze eines Weges genau eine Art zu und belege sie:
   - (a) **Barrieresatz:** eine allgemeine Aussage, dass die Methode nicht weiter reichen kann (zum Beispiel weil ihre Ungleichungen auch für den Grenzrang gelten, weil zulässige Lösungen mit r < 5m existieren, oder ein bekannter Satz aus der Literatur);
   - (b) **LP- oder Relaxationsgrenze:** mit den heute bekannten Zeilen nicht mehr, neue Zeilen könnten helfen;
   - (c) **fehlender Fortschritt ohne bekannte Grenze.**
   Was nur Art (b) oder (c) hat, ist kein Ausschlussgrund für Steigung 5.
3. **Grenzrang.** Welche der Werkzeuge im Repo sind abgeschlossen unter Grenzwerten (gelten also auch für den Grenzrang von ⟨3,2,m⟩), welche nicht? Was ist über den Grenzrang von ⟨3,2,m⟩ oder ⟨n,2,m⟩ bekannt? Liegt er asymptotisch unter 5m, dann deckelt er jede grenzrangfeste Methode; sage, welche Wege das betrifft. Der Deep-Research-Bericht (Leseliste) nennt R̲_ℂ(⟨3,2,m⟩) ≤ 14m/3 + 4/3 aus R̲(⟨2,3,3⟩) = 14; prüfe diese Herleitung und ihre Reichweite (über ℂ, über anderen Körpern).
4. **Ist 5 die richtige Zielgröße?** Was spricht dafür und dagegen, dass R(⟨3,2,m⟩) asymptotisch 5m ist: bekannte Gleichheiten (m = 2, 3, 7, 8 im Repo), Verfahren über anderen Körpern, Ergebnisse von Suchläufen, Vermutungen in der Literatur. Würde ein Verfahren für ⟨3,2,k⟩ mit weniger als 5k Multiplikationen die Steigung 5 für alle m widerlegen? Was wäre nötig, um das auszuschließen?
5. **Charakteristik.** Welche Wege hängen an 2 ≠ 0, und gibt es Gründe, dass Charakteristik 2 eine andere Steigung hat oder nur andere Beweise braucht?
6. **Übrig bleibende Wege.** Für jeden Weg, der nicht ausgeschlossen ist:
   - was genau als nächster Satz fehlt (als Ungleichung in den Größen des Repos, wo möglich);
   - welche Steigung er bei Erfolg höchstens bringt;
   - welche Arbeit im Repo am nächsten daran ist.
   Ordne die Wege nach Aussicht auf (Z1) und begründe die Reihenfolge.
7. **Ehrliche Gesamteinschätzung:** Ist Steigung 5 mit den Mitteln des Projekts derzeit realistisch, oder sollte das Ziel kleiner gefasst werden (etwa 39/8 oder Z2 für bestimmte Restklassen)?

## Lies

Lies gründlich. Was du nur überflogen hast, sag ausdrücklich.

- `erkundung/README.md` (Inhaltsverzeichnis), `erkundung/lage-n2m.md`, `erkundung/stufe14-vorbereitung.md`
- `STATUS.md` nur die Tabelle „Hauptergebnisse“; `ergebnisse/` (alle Dateien)
- `erkundung/s7-einschaetzung.md`, `erkundung/s10-einschaetzung.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` (ganz, mit Anhängen)
- `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md`, `antigravity-rangschranke.md`, `antigravity-empirie-rangschranke.md`, `antigravity-kurzverfahren-tlambda.md`, `fable-rangschranke.md`, `gemini-5-kronecker.md`
- `erkundung/steigung-bauplan/bauplan.md`
- `erkundung/char2-allgemein/bestandsaufnahme.md`; `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0
- `erkundung/abflachung-bloecke/antwort.md`, `erkundung/abflachung-bloecke/allgemein/antwort.md`, `erkundung/abflachung-bloecke/literatur/einordnung.md`
- `archiv/gedaechtnis/grenzrang-244.md`
- `erkundung/radar/radar-2026-12-06.md`, `erkundung/radar/methodentransfer-antigravity.md`
- `erkundung/literatur/literatur-nachpruefung.md`, `erkundung/literatur/gemini-literatur-32m-notiz.md`, `erkundung/s7-05-literatur.md`, `erkundung/s10-02-literatur.md`, `lit/QUELLEN.md`
- `versuche/README.md` und alle Dateien `versuche/V-*.md`
- `erkundung/literatur/gemini-deep-research-barrieren.pdf` (Gemini Deep Research zu Barrieren, Grenzrang und den beiden Blockaden; Quellen von 2026 dort sind nicht nachgeprüft, lies eine im Volltext, bevor du dich auf sie stützt)

Du darfst im Netz nach Literatur suchen, besonders zu Grenzrang, Barrieren für Rangmethoden (Abflachungen, Koszul-Abflachungen, Substitutionsmethode) und zu ⟨n,2,m⟩. Gib jede Quelle mit Autor, Titel, Jahr und Link an und sag, ob du den Volltext oder nur eine Zusammenfassung gelesen hast. Erfinde keine Quellen.

Nicht öffnen: `LOG.md`, `pruefvermerke/`, Dateien `pruefung-*.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang eine Kurzfassung von höchstens zwölf Zeilen.
- Eine Tabelle: Weg | beste Steigung im Repo | Obergrenze des Weges | Art der Grenze (a/b/c) | Beleg (Datei und Abschnitt oder Quelle) | erreichbar höchstens Z1/Z2/Z3.
- Dann je Kontrollpunkt ein Abschnitt. Trenne klar, was aus dem Repo übernommen ist, was du selbst herleitest und was du vermutest.
