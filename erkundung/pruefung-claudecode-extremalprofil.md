Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zum Extremalprofil (`claudecode-extremalprofil.md` und `.py`, PR #951)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code (Sonnet). Programm und Bericht habe ich nicht gelesen.

**übernommen (Quelle)** — Das exakte LP aller charakteristikfreien Zeilen der Grenzanalyse plus RET-v ergibt 63/13 mit einem einzigen Optimalpunkt. Dort gilt (r, Zahl der Rang-zwei-Terme, Δ_A) = (63, 21, 6)·m/13, außerdem g = e = h* = v = 0, d = d_Ω = q = 3m/26 und u = 3m/13. Weiter:

- **Fables Lesart trifft nicht zu:** Das Profil (63, 27, 12)/13 ist im LP nicht zulässig. Bei Δ_A = 12/13 erzwingt das LP r/m ≥ 2713/559 ≈ 4,853.
- **Die Kappe ist bei c = 4/3 aktiv, nicht bei 7/6:** Jede Kappe ℓ ≤ m + c·Δ_A mit c < 4/3 hebt über 63/13. Das widerspricht dem Satz in `steigung-fuenf/begleitdatei-konik-rahmen.md` §2 („erst bei c < 7/6“).
- **Duales Zertifikat:** Es reproduziert das Zertifikat aus RET §5.
- **Hypothetische Strata-Zeilen (PR #555, nicht gegengelesen):**
  - Sie reproduzieren 243/50 und 73/15.
  - Die Zeile A1 allein gibt 606/125.
  - Mit d_Ω = 0 und t_λ = 0 kommt 44/9 heraus (über jedem Körper) bzw. 93/19 (bei 2 ≠ 0).
- **Ansatzstelle:** Am meisten bringt eine Verschärfung der Paarraum- und Ω-Zeilen D_S ≤ u + d + q, q ≤ g + d und d_Ω ≤ d, mit dr/dε = 5/26 je Zeile. LPQ, RET-v und L ≤ n + 5v bringen nur 1/65.

**hergeleitet (Prosa)** — Drei Folgen:

1. **Moonshot:** Das Optimum liegt bei Δ_A = 6m/13, nicht bei Δ_A = 0. Eine Aussage nur im exakten Split-Fall bewegt die allgemeine Schranke also weiterhin nicht. Fables Schlussfolgerung bleibt richtig, auch wenn ihr Zahlenprofil falsch war.
2. **Richtung 1 (Extremalprofil):** Sie ist bestätigt und schärfer gefasst. Die Ansatzstelle sind die Paarraum- und Ω-Zeilen am Punkt d = d_Ω = q = 3m/26.
3. **Zentral ist PR #555:** Die ungeprüften Strata-Zeilen aus `steigung-150-31/quadratisch/antigravity-rangschranke.md` heben bei d_Ω = 0 bis 44/9 ≈ 4,889. Ihre Gegenlesung ist damit der wichtigste offene Prüfpunkt der Steigungsforschung.

**offen** — Die Begleitdatei §2 und Fables Leitbeobachtung sind durch das LP berichtigt; die Dateien bleiben unverändert. Das LP habe ich nicht nachgerechnet. Ein zweiter Lauf oder eine Gegenprobe mit einem anderen Löser fehlt.
