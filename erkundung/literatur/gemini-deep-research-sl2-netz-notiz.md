Außerhalb der Stufen, ungeprüft, kein Status.

# Notiz zum Deep-Research-Bericht „Netze von Kreuzoperatoren für ⟨3,2,m⟩“

**übernommen (Quelle)** — Gemini Deep Research nach `auftrag-gemini-deep-research-sl2-netz.md`, von Justus am 12.12.2026 eingebracht, unverändert als `gemini-deep-research-sl2-netz.pdf` abgelegt. Die Aussagen des Berichts sind nicht nachgeprüft. Er markiert selbst, welche Fundstellen er nicht bestätigen konnte.

**Kernaussagen laut Bericht:**

- **Keine Vorarbeit zum Netz D_M.** Keiner der gesichteten Beweise für ⟨n,2,m⟩ oder ⟨3,3,3⟩ wertet die Kontraktion des inneren 2×2-Index als GL₂-äquivariantes Netz aus. Für die Preprints von 2026 hat der Bericht das im Volltext geprüft, für die klassischen Arbeiten nur über Sekundärquellen.
- **Grenzrang:** Der Grenzrang von ⟨3,2,3⟩ ist genau 14 < 15. Smirnov gibt Schranken ≤ 23 für m = 5 und ≤ 28 für m = 6. Methoden, die nur Zariski-abgeschlossene Bedingungen benutzen, erreichen also 5m nicht. Das deckt sich mit dem früheren Bericht `gemini-deepresearch-a9-kern.pdf`.
- **Die beiden Unterbietungen sind bestätigt:**
  - ⟨4,2,5⟩ mit Rang 32, AlphaEvolve, über ½Z;
  - ⟨6,2,6⟩ mit Rang 56, Kauers–Moosbauer 2023, über Z. Abgedruckt im Anhang von arXiv:2306.00882, auch im Repo `jakobmoosbauer/flips` unter GPL-3.0.
- **Nächste Literatur für das Netz** (alles über C oder in Charakteristik ≠ 2):
  - Landsberg–Manivel (arXiv:2212.04228, §7): Rang auf der Konik gegen generischen Rang bei sl₂-äquivarianten Netzen;
  - Carlson–Friedlander–Pevtsova (Satz 7.1): Rangabfall in Charakteristik p;
  - Ja'Ja' 1979: Kronecker-Normalform, anwendbar auf Geraden im Netz, also Sekanten.
- **Nicht-Treffer:** Kein Resultat koppelt den Rangabfall eines rechteckigen Netzes auf einer Konik an die Rangverteilung der Zerlegungsterme. Keine Theorie für GL₂-äquivariante Darstellungen des 3-Kronecker-Köchers.

**hergeleitet (Prosa)** — Einordnung durch den Begleitchat:

- Für die laufende Arbeit ist vor allem der Nicht-Treffer wichtig: Die Sekanten- und Schnittgraph-Struktur (ChatGPT, Fable) hat offenbar keine direkte Vorarbeit.
- Landsberg–Manivel §7 wäre die erste Lektüre, falls der Konikvergleich wieder wichtig wird.
