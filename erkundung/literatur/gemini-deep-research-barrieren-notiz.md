Außerhalb der Stufen, ungeprüft, kein Status.

# Notiz zum Bericht „Untere Tensorrangschranken für ⟨3,2,m⟩“ (Gemini Deep Research, 7.12.2026)

Gegenstand: `erkundung/literatur/gemini-deep-research-barrieren.pdf`, 26 Seiten, SHA-256 beginnt mit `9651f58d797afa2e`. Bericht aus Gemini Deep Research mit einem Prompt von Justus zu zwei Blockaden: (1) Interpolation durch Kubiken und Koniken samt Charakteristik 2, (2) Verschärfung der projizierten Rangschranke 4t ≤ 4d_Y + d + 3g. Von Justus übergeben, unverändert abgelegt, vom Begleitchat gelesen.

## Kernaussagen

**übernommen (Quelle)** — Nicht einzeln nachgeprüft, außer wo vermerkt:
- **Literaturstand:** Keine veröffentlichte Arbeit beweist über jedem Körper eine Steigung über 24/5. Die neuen Arbeiten verbessern nur das Restglied (Yang ⌈(24m + 2)/5⌉; Tsyganov u. a. > 24m/5 und m = 5). Der Bericht nennt die vier Palomar-Einträge des Projekts und stellt fest, dass Yang + 1 für alle m ≥ 12 in den Restklassen 0, 1, 4 mod 5 über den veröffentlichten Stand hinausginge.
- **Grenzrang-Decke:** Aus R̲_ℂ(⟨2,3,3⟩) = 14 (Conner–Harper–Landsberg) und Blockzerlegung folgt R̲_ℂ(⟨3,2,m⟩) ≤ 14m/3 + 4/3. Keine Methode, die auch den Grenzrang über ℂ beschränkt, kommt auf ⟨3,2,m⟩ über die Steigung 14/3 ≈ 4,667 hinaus.
- **Koszul-Abflachungen** erreichen auf ⟨3,2,m⟩ höchstens 4m (Tabelle S. 12–13).
- **Zu Blockade (2):** Kein fertiger Satz liefert die gesuchte Ungleichung. Hebel, die über den Grenzrang hinausgehen:
  - Kronecker-Normalform und Rangformel für Büschel A + zB (Grigoriev 1978, Ja'Ja' 1979): Jeder singuläre Minimalblock und der Jordan-Überschuss max d_λ kosten exakt +1 über dem Normalrang.
  - Forney-Minimalbasen.
  - Exakte Substitution, danach Koszul- oder Split-Abflachung auf dem Rest.
  - Kompressionsräume und geometrischer Rang.
  - Warnung: Eine zweite Fundamentalform über d/dz versagt in Charakteristik 2 ((z²)′ = 0). Sie muss algebraisch oder mit Hasse-Ableitungen gefasst werden.
- **Zu Blockade (1):**
  - Charakteristikfreie Werkzeuge: Davis' Zerlegung bei Plateaus von Δh_Z, Cayley–Bacharach für nichtreduzierte Schemata (Kreuzer–Long–Robbiano 2019), Chandlers Curvilinear Lemma, geteilte Potenzen bzw. Hasse-Kontraktion für binäre Kubiken.
  - Inzidenzschranken (Sylvester–Gallai, Green–Tao, Hirzebruch, Rudnev) versagen in Charakteristik 2. Gegenbeispiele: Fano-Ebene, Hesse-Konfiguration über F₄.
  - Unerwartete ebene Kubiken gibt es nur in Charakteristik 2. Kettinger (2026) klassifiziert acht Konfigurationen mit expliziten Kubiknetzen, darunter das Fano-Netz ⟨xy(x+y), xz(x+z), yz(y+z)⟩.

## Einordnung durch den Chat

**hergeleitet (Prosa)** — **Die Grenzrang-Decke ist der wichtigste Befund für die Wegekarte, und sie hält:**
- Den Wert R̲(⟨2,3,3⟩) = 14 habe ich in der Zusammenfassung von Conner–Harper–Landsberg (arXiv:1911.07981, Forum Math. Pi 2023) nachgesehen; er steht dort.
- ⟨3,2,3⟩ ist eine zyklische Vertauschung von ⟨2,3,3⟩ und hat denselben Grenzrang.
- Ein Verfahren für ⟨3,2,m₁ + m₂⟩ entsteht durch Nebeneinanderstellen von Verfahren für ⟨3,2,m₁⟩ und ⟨3,2,m₂⟩, auch im Grenzfall. Mit R̲(⟨3,2,1⟩) ≤ 6 folgt R̲(⟨3,2,m⟩) ≤ 14⌊m/3⌋ + 6·(m mod 3) ≤ 14m/3 + 4/3.

**hergeleitet (Prosa)** — Folgen für das Projekt:
- **Alle bisherigen Steigungen** (24/5 bis 1647/340) liegen schon über 14/3. Jedes Werkzeug, das sie trägt, ist also nicht grenzrangfest. Das passt: Die Substitution im SC/FE-Rahmen und die Brent-Gleichungen sind exakte Bedingungen.
- **Was nur Abflachungsränge benutzt,** kann allein nicht weiterhelfen: Δ_A und Split-Abflachung, Koszul-Ränge, Grenz-Apolarität. Es kann Steigung 5 nur in Kopplung mit exakter Substitution stützen. Für die Wegekarte ist das ein Barrieresatz der Art (a) für diese Werkzeuge, für sich genommen.
- **Für den Weg über (9):** Die Kronecker-Rangformel ist ein konkreter Kandidat für einen relativen Verlust unter 1. Kleine Minimalindizes kosten α/(α + 1), Jordanblöcke +1 über dem Grenzrang. Sie gilt über dem algebraischen Abschluss in jeder Charakteristik. Das passt zu Antigravitys Befund, dass H_λ ≠ 0 im reinen d-Stratum nur in Charakteristik 2 auftrat.
- **Für die Restprofile in Charakteristik 2:** Die acht Kubiknetze von Kettinger sind eine endliche Prüfliste für die Stellen, an denen ein Kubik-Argument in Charakteristik 2 scheitern kann. Sie gehören neben W1 und W2 in den Blick.

**hergeleitet (Prosa)** — Kleine Fehler im Bericht:
- Die Familie m = 5k + 3 ist in B-037 für k ≥ 2 registriert; k = 1 (m = 8) ist B-038.
- Die Steigung des Projekts nennt der Bericht „um 4,84“, ohne den Stand: 402/83 ≈ 4,843 ist nach Stufe 13 geprüft (B-039); 1647/340 liegt ungeprüft in `erkundung/`.

**offen** — Viele Quellen von 2026 hat der Chat nicht nachgeprüft: Lovitz (arXiv:2610.08504), Buczyńska–Buczyński (arXiv:2601.19558), Mańdziuk (arXiv:2609.12121), Doležálek–Michałek (arXiv:2602.12762), Kettinger (arXiv:2510.06365v2), Shuxing Yang u. a. (arXiv:2609.18722), Rudich–Rousseau, der OpenAI-Preprint zu ω = 9/4. Deep Research kann Quellen erfinden. Bevor eine davon trägt, ist sie im Volltext zu lesen. Der OpenAI-Anspruch ist für ⟨3,2,m⟩ ohne Belang.
