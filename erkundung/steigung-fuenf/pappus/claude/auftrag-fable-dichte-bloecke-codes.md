Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Warum tragen die dichten Blöcke, und skaliert das?

Repo github.com/Justus42/matmul-rank-n2m. Mitgeschickt sind deine eigenen früheren Texte (`claude/fable-pappus-mechanismus.md`, `claude/fable-dichte.md`, `claude/fable-satz10-reparatur.md`), die ChatGPT-Berichte `chatgpt-pappus-g2.md` und `chatgpt-g2-klein.md`, der G2-Kern `chatgpt-g2-kern-gf7.json` und eine Lagebeurteilung durch Gemini (`gemini-neon-lagebeurteilung.md`, dort vor allem §2 und §3). Alles ist ungeprüft.

## Was seit deinem letzten Text dazugekommen ist

Alle Zertifikate wurden unabhängig nachgerechnet:

- **G2:** e = 4, ℓ = 29, m = 27, x = σ = 0, ohne private Terme, mit 133 Produkten. Es gibt Tensorzertifikate über ℤ[1/6], GF(3), GF(4) und F₂(t). Damit gilt R ≤ 133 über jedem Körper außer F₂. Über F₂ hat ChatGPT nur einen Kern mit (x, σ) = (1, 1) gefunden.
- **Kleiner Block:** e = 2, ℓ = 14, m = 13, x = σ = 0, mit 64 Produkten über GF(7), GF(11) und GF(13). Zusammen mit der Untergrenze 24m + 7 ≤ 5R (m ≥ 12) ist R(⟨3,2,13⟩) = 64 dort genau. Für m = 13 hatten alle bisher geprüften Klassen nichts geliefert; dieser Block liegt also außerhalb von ihnen, ebenso G2 außerhalb von 𝔓.
- Auf derselben Grundlage fand ChatGPT Blöcke mit ℓ = 28, 42, 43. Sie bringen nur Summen aus dem 64er-Block, keine bessere Steigung.
- **Gemini schlägt eine Lesart vor:** Die fächererzeugten Kerne sind verallgemeinerte Tanner-Codes auf dem dreipartiten Inzidenzhypergraphen. Lokal ist dim(N_{c,p} ∗ L_{c,p}) = 2 dim N_{c,p} eine Maximalitätsbedingung für Schur-Produkte, global wird die Transversalität der drei Produktcodes verlangt. In der Klasse x = σ = 0 gilt r/m = 5 − e/(2ℓ − e). Die Folgerung e ≤ ℓ/3 hängt an der Annahme D̃ ≤ 3ℓ, die bisher niemand geprüft hat.

## Die Frage

Was macht diese Blöcke möglich? Gibt es daraus einen Weg zu Familien mit wachsender Dichte e/ℓ, also zu einer Steigung deutlich unter 64/13?

Ob dabei ein Konstruktionssatz herauskommt, eine Erklärung der bisherigen Treffer, ein Hindernis oder etwas ganz anderes, entscheidest du. Ob Geminis Codelesart weiterhilft, ebenso. Wenn du sie für eine Sackgasse hältst, sag warum.

Hilfreich wären konkrete Ansatzpunkte, die man mit endlichen Rechnungen testen kann, und eine ehrliche Einschätzung, wie weit die Konstruktionsklasse reichen kann. Parallel rechnet ein ChatGPT-Chat kleinere Breiten (e = 2 mit ℓ = 13, 12, 11); das brauchst du nicht zu wiederholen.

Trenne in der Antwort hergeleitet, gerechnet, vermutet und offen. Kopfzeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
