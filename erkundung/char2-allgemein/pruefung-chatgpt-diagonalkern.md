Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zum B-Anteil des Diagonalkerns

Gegenstand: `chatgpt-diagonalkern.md` (ChatGPT, Auftrag `auftrag-chatgpt-diagonalkern.md`, Lesestand `main` bei `474740e`, SHA-256 der Datei beginnt mit `83b195db1b15493a`). Von Justus übergeben, unverändert abgelegt.

**übernommen (Quelle)** — Urteil von ChatGPT: **extensiver Abzug, dritte Zielstufe.** Neue homogene Zeile in Charakteristik 2:
- **DK:** δ_T ≤ L + ℓ₀ − 3t + 3v + 6R + 7ν.
- Die schärferen Fassungen DK-a und DK-b haben 7R + 6ν bzw. 5R + 8ν.
- **Ergebnis im LP:** Im LP `all` der Grenzanalyse ergibt das exakt x/m ≥ 63/278, also r/m ≥ 1347/278 ≈ 4,84532 über jedem Körper. Bisher stand dort 591/122 ≈ 4,84426. Das ist derselbe Wert wie unter der hypothetischen Kappe δ_T ≤ 3N/2, ohne sie vorauszusetzen.
- **Offen:** δ_T ≤ N, δ_T ≤ 2v und damit 606/125 über jedem Körper sind nicht erreicht.

Die Bausteine:
- **§2.1, Koszul-Anteil:** Der gemischte Koszul-Anteil verschwindet im vollständigen Dreieckszeugen auch bei 2 = 0. Die erste Zeile des Zeugen gibt (c₁a₂ + c₂a₁)y = 0, also y = 0. Die Zerlegung in `claudecode-606-char2.md` §2.2 betraf nur G_x und ist für den vollen Zeugen nicht nötig. Schon in der Kernungleichung (KU §1.2) angelegt.
- **§2.2, Herkunft des B:** Er entsteht, weil ψ(a₁f₁ + a₂f₂) = −(c₁f₁ + c₂f₂) in ψ(H) liegt und nicht in E.
- **§3.1, voller Komponentenrang:** Im Nullraum des zweiten Fehlers w hat jedes Tripel vollen Komponentenrang 3, auch bei s > 0. Die genaue Kernform der Koszulabbildung beseitigt dort das Hindernis aus V-Q1, nicht aber im ganzen Diagonalkern.
- **§3.2/3.3, DK1 (neuer Mechanismus):**
  - Für vollständig fehlerfreie Vektoren ist der Eingaberaum konstant über F₀.
  - Deshalb liegt auch die Hasse-Ableitung zweiter Ordnung wieder im Raum.
  - In Charakteristik 2 ist die erste Hasse-Ableitung von A_i(z)² null und die zweite B_i².
  - Folge: Der zweite Fehler w(𝒟₀) liegt in E₀P₂ ∩ S ∩ U ⊂ HP₂ ∩ F^Ω.
- **§4.1, DK3:** dim O_Y = g + d_Ω + q − u = ℓ₀, ohne die Annahme d_Y = 0. Das ist GK1 in allgemeiner Form und identifiziert die GA-Variable ℓ₀ mit einer Überlappungsdimension.
- **DK4:** dim(H ∩ F^Ω) ≤ ℓ₀ + dim(ψ(H) ∩ U).
- **§4.2, DK5:** Drei unabhängige ψ-Bilder modulo U aus dem tiefen Teil von T geben dim(ψ(H) ∩ U) ≤ B − 3t + 3v + 3R + 6ν.
- **§8, Gegenprobe:** Ein lokales Modell über GF(2) hat Diagonalkern 15 > 2v + h* = 14. Es scheitert an den vollen Brent-Ausgaben (Ausgaberang 60 statt 108) und ist kein Verfahren.

**hergeleitet (Prosa)** — Vom Chat nachgesehen:
- **DK3:** dim V = r − 3m − u, |Y| = r − |Ω|, |Ω| − q = u + ρ_J + d_Ω mit ρ_J = 6m − r + g. Daraus folgt dim O_Y = 2(r − 3m − u) − r + |Ω| = g + d_Ω + q − u. Stimmt, und es ist genau die Gleichung `ell0` im GA-Modell.
- **Zusammensetzung:** Es gilt δ_T ≤ N + min(4R, 2R + 2ν) + (L − n + ℓ₀ + B − 3t + 3v + 3R + 6ν), mit N = n − B. Das ergibt genau DK-a (4R) und DK-b (2R + 2ν), und DK ist ihr Mittelwert. Stimmt.
- **LP-Skript aus Anhang A:** Das Modell ist zeichengleich mit GA Anhang A, nur der Hauptlauf ist neu. In Claude Science neu ausgeführt: Die Ausgabe ist identisch mit der Rohausgabe des Berichts, einschließlich der rationalen Zertifikate. Mit DK allein: 1347/278.
- **Lokales Modell aus Anhang B:** neu ausgeführt, die Ausgabe ist identisch.

**hergeleitet (Prosa)** — Einordnung:
- **Rang des Ergebnisses:** Es ist das erste Ergebnis seit Tagen, das die charakteristikfreie Prosa-Grenze tatsächlich hebt: von 591/122 auf 1347/278. Es liegt über dem bisher besten Lean-Wert für alle Körper (1647/340 ≈ 4,84412, Stufe 14) und über 402/83 (B-039).
- **Status:** Es ist eine LP-Folgerung aus GA-Zeilen, die selbst teils nur Prosa sind. Dazu kommen die neuen DK-Zeilen. Nichts davon ist gegengelesen oder in Lean. Der Abstand zu dem, was tatsächlich in Lean steht, bleibt unverändert.
- **Kritischster Schritt:** §3.2. Dass der Raum der fehlerfreien Eingaben konstant ist, trägt die Hasse-Ableitung zweiter Ordnung in DK1. Zu prüfen ist:
  - ob die Gleichungen (10) bis (12) tatsächlich konstante Koeffizienten haben;
  - ob dabei die volle Fehlerfreiheit auf Y richtig übersetzt ist.
- **Ebenso zu prüfen:**
  - die Kostenrechnung in DK2: Wie viel kostet der Übergang zu 𝒟₀ je Komponente?
  - DK5: die Kodimensionen v, R, 2ν in (16) und die gemeinsame Injektivität in (17).
- **Nächster Schritt:** eine Gegenlesung dieser drei Stellen durch Opus, Fable oder GPT 6.2 Astra.

**offen** — Nicht im Einzelnen nachgelesen:
- §2.1, die erste Zeile des Zeugen in (3);
- §3.1, die Kernform (8) der Normalenabbildung;
- §3.2/3.3 (Hasse-Lift);
- DK2, DK4 und DK5;
- §6.

Die Profilangaben in §9 stammen laut Bericht teilweise aus früherem Gesprächskontext von ChatGPT, nicht aus der Leseliste.
