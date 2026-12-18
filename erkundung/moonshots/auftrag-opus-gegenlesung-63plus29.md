Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung des kurzen Schlusses gegen den Typ 63 + 29

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere genau eine Datei, `erkundung/moonshots/opus-gegenlesung-63plus29.md`, und öffne einen Pull Request an `main`. Der Titel nennt Gegenstand, keine Zahlen und keine Urteile. Keine Subagenten, keine Fremdmodell-Anfragen.

**Gegenstand.** `erkundung/moonshots/chatgpt-333-63plus29-abschluss.md` (Dot), §§1–2. Behauptet ist: Der ganze Typ 63 + 29 bei ⟨3,3,15⟩, Δ = 0 fällt, und mit den übrigen Zweigen gilt R(⟨3,3,15⟩) ≥ 93. Der Schluss in §1 ist kurz. Er ruht auf zwei Eingängen aus `erkundung/moonshots/chatgpt-m3h-gradbilanzen.md`, die bisher nicht gegengelesen sind: §1, Unabhängigkeit der h_i innerhalb eines Linkstyps, und §2, Direktheit S(v) = ⊕_λ S_λ(v), besonders bei d = 15. Hintergrund nach Bedarf: M3e–M3g mit `opus-gegenlesung-m3e-m3g.md`, `opus-gegenlesung-m3h-ca.md`.

**Prüfpunkte, in dieser Reihenfolge.**
1. M3h §1 bzw. Dots Rekonstruktion in §2: Trägt die Unabhängigkeit der h_i je Typ? Prüfe dabei auch, ob die Geradenschranke dim(D ∩ (x ⊗ Y*)) ≤ 1 aus (MM) über dem benutzten Erweiterungskörper gilt (Dots Prüfpunkt i).
2. M3h §2 (5) bzw. Dots Rekonstruktion: Gilt die Direktheit für d = 14 und für d = 15? Bei d = 15 entscheidend: die Untergrenze von 14 für den Träger der einen Relation und ker Π̄ = Π⁻¹(R(v)), beide am selben generischen v (Dots Prüfpunkt ii).
3. Injektivität von h ↦ ι_v(h ⊗ p) für ein einzelnes p ≠ 0 in v^⊥ (Dots Prüfpunkt iii), und die Identifikation ι_v(h_i ⊗ p) = Π(L_i(p) ⊗ B_i(v)).
4. Der Schluss in §1: a_λ ≤ dim S_λ(v), Summe über die Typen, 28 ≤ d ≤ 15.
5. Kurz: Trägt die Zusammensetzung zu ⟨3,3,15⟩ ≥ 93 mit den genannten Eingängen (Schwelle 16, unter 28, M3d, M3e)? Hier genügt ein Abgleich der Fallliste, keine neue Prüfung der Eingänge.

§3 von Dots Bericht (Zwischenschritte) gehört nicht zum Auftrag.

**Abbruch.** Bei der ersten Lücke in 1–4 (genau benennen) oder wenn alle Punkte beurteilt sind. Urteil je Punkt: trägt / trägt mit Reparatur / Lücke.

**Form.** Markdown auf Deutsch, Kurztabelle oben, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Autorzeile „Claude Code (Opus)“. Keine Statuswörter.
