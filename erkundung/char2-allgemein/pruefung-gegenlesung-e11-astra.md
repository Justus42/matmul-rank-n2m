Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `gegenlesung-e11-astra-antigravity.md`

**übernommen (Quelle)** — Antigravity (Gemini 4 Neon, Reasoning hoch) hat nach `auftrag-gegenlesung-e11-astra.md` zwei Texte gegengelesen, eingereicht als PR #539 (Zweig `antigravity/gegenlesung-e11-astra`, Grundlage `main` bei `cdecc73`). Bei Abfassung dieser Notiz war PR #539 noch nicht gemergt.
- Teil 1, `chatgpt-e11-deltaA-eins-gram.md` (E₁₁, Δ_A = 1): Alle vier Kontrollpunkte tragen nach Antigravity, nämlich (G6)–(G10), der Spurschluss (G11)–(G13), das Annullatorverbot in §5 mit §5.1 und der Diagonalkern in §6.
- Teil 2, `openrouter/astra-a-familie.md`: Astras Rangtest (A) u_Ω ≤ m − 1 und (B) dim D ≤ m − 1 − u_Ω tragen. Der Ausschluss der vollständigen Inzidenz (I) bei A₉ in Charakteristik 2 trägt ebenfalls.
- Präzisierungen nach Antigravity:
  - Es gilt ker Y_A ≅ 𝒟, also dim 𝒟 = Δ_A, allgemein für jedes skalierte Verfahren. (G10) folgt direkt aus dem Matrixvergleich (G8) = (G9).
  - Die Skalarerweiterung auf F̄ in (G23)–(G24) ist wesentlich. Über 𝔽₂ gibt es einen dreidimensionalen Raum invertierbarer 3×3-Matrizen.
  - rk(π₀|𝒱) = m folgt schon aus Schritt 1 von §3.3 ohne Spektraltest.
- Antigravity nennt die Grenze k_H ∈ {10, 11} im Annullatorverbot „exakt scharf“. Die Begründung ist ein Gegenbeispiel mit j_H = 3, also k_H = 9. Das ist eine Aussage der Quelle.
- Antigravity hat außer der Leseliste des Auftrags auch `radar/methodentransfer-antigravity.md`, drei Lean-Dateien und `verfahren/3x2x6-r30-hk71.json` (als Testdaten) gelesen. Die frühere Lesenotiz `pruefung-a9-e11-astra.md` hat es nach eigener Angabe nicht geöffnet.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet:
- Alle drei Skripte aus dem Anhang wurden extrahiert und ausgeführt (`python -I`, Arbeitsverzeichnis Repo-Wurzel). Jedes endet mit Exitcode 0. Die Ausgaben stimmen zeilengleich mit den abgedruckten Rohausgaben überein. Einziger Unterschied: Im Bericht steht am Ende jeder Ausgabe die Zeile `exitcode=0`, die Antigravitys Ausführungsumgebung angefügt hat.
- Formel dim 𝒟 = 2 dim K′ − |Y| = 2(r − 3m) − (r − |Ω|) = r + |Ω| − 6m = Δ_A nachgerechnet.
- Das Gegenbeispiel zu j_H = 3 von Hand geprüft. Es ist R₁ = (X₁, 0, X₀, 0), R₂ = (X₂, X₁, 0, X₀), R₃ = (0, X₂, 0, X₀).
  - Es gilt X₂²R₁ − X₁X₂R₂ + X₁²R₃ = X₀ · (0, 0, X₂², X₁² − X₁X₂), also modulo X₀ die angegebene Syzygie vom Grad zwei.
  - Q = (0, 0, X₂², X₁² − X₁X₂) liegt nicht in P₁R₁ + P₁R₂ + P₁R₃. Aus der ersten und zweiten Komponente folgt für die Koeffizienten l₁ = cX₂, l₂ = −cX₁ und dann c = 0, l₃ = 0.
- Die Markierungsbilanz in Teil 2 (§2.2) nachgerechnet:
  - e ≥ 3: 3·8 − 3·2 = 18 > 17.
  - e = 2: Es bleiben 3 Dimensionen mit höchstens 5 Markierungen, nötig sind 8.
  - e = 1: höchstens 9 + 2·4 = 17 Markierungen, nötig sind 18.
  - e = 0, f ≤ 4: höchstens 17 + 8 + 4 = 29 < 30.
  - e = 0, f = 5: höchstens 20 + 7 = 27 < 30.

**offen** — Nicht nachgerechnet:
- Die Indexrechnung (G5)–(G9) und die Primitivitäts- und Reduktionsschlüsse in §5.1.
- Die Behauptung, es gebe für die drei Spalten modulo keiner Linearform D eine Syzygie vom Grad eins. Das Skript prüft sie nur über 𝔽₂, 𝔽₃ und mit zehn Testformen über ℚ. „Scharf“ bezieht sich damit auf das algebraische Lemma, nicht auf ein realisiertes Verfahren.
- Der Veronese-4-Rang und das Matching-Argument im Fall f = 5.

**offen** — Ergänzung zur Kubik: Beim Ausschluss dreier kollinearer, vierfach markierter Punkte fehlt in Astras Text ein Satz. Nach Antigravity decken die drei Büschel 1 + 3·3 = 10 Geraden ab. Dann verschwindet die reduzible Kubik (P₁·X)(P₂·X)(P₃·X) auf allen zehn Normalen, entgegen der Kubikbedingung. Dieser Schritt sollte in einer Neufassung von `astra-a-familie.md` oder in der Lean-Fassung ausdrücklich stehen.

**offen** — Bleibt unberührt:
- E₁₁ mit Δ_A ≥ 2.
- Der nichtinzidente Fall D ≠ 0 bei A₉ in Charakteristik 2.
- Die Gegenlesung außerhalb von OpenAI zu `chatgpt-b10-b11-deltaA-zwei-gram.md` steht noch aus.
