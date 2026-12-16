Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): zweiter Restangriff ⟨4,2,9⟩ und ⟨4,2,8⟩ bei ρ ≥ 6, Δ = 1

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11) und `versuche/`, besonders `V-R4M9-schlupf-eins-rho7.md`.

## Ziel

Zwei Gruppen von Zuständen, alle mit Δ = 1 und nichtkonstantem R_z. Schließe sie aus oder verkleinere sie. Neue Ideen sind ausdrücklich erwünscht.

**A. m = 9, Länge 56:** (7,11,16,0,2) bei q = 5, 6, beide γ. Das ist der letzte Rest bei m = 9. Die Restlage steht in deinem Bericht `opus-rest-4m-m9.md` §5.5 und §7.

**B. m = 8, Länge 50:** Restlagen laut `antigravity-rest-4m-m8.md` §6:
- (6,8,13,0,2): nur γ = 0, q ∈ {4,5}.
- (6,9,14,0,2): nur γ = 0, q ∈ {4,5}.
- (6,10,15,0,2): nur γ = 0, q = 5, G^c = S ⊗ J₀, b_* = 3, e = 2.
- (6,10,15,1,0) und (6,10,15,1,1): nur q ∈ {4,5}.

Die beiden letzten Profile hast du bei m = 9 mit HH9, GL und KZ vollständig geschlossen. Prüfe, ob sich dieser Weg auf m = 8 übertragen lässt.

## Hinweis des Begleitchats (ohne Beweiskraft)

Antigravity hat in `antigravity-rest-4m-m8.md` §1 das Lemma (SPEC-t) hergeleitet. Gilt l − ρ = 2t, so liegt W ⊗ K in R_z für **jede** Ebene W ∈ Gr(2, X*), mit einem t-dimensionalen K, das von W abhängt.

Nach den Zahlen aus ZB tritt dieser Gleichheitsfall ein bei:
- m = 9: (7,11,16,0,2) mit t = 2, sowie (6,10,15,1,s);
- m = 8: (6,10,15,1,0), (6,10,15,1,1) und (6,8,13,0,2), jeweils mit t = 2, 2 bzw. 1.

Das ist eine neue Struktur, die in deiner m = 9-Arbeit noch nicht vorkam. Bei (7,11,16,0,2) gilt dann S_Z ⊗ K ⊆ G_z mit dim 4, für g = 6 bzw. 5. Ob das zusammen mit GL oder der Hülle reicht, ist offen.

## Eingänge

Die Berichte `opus-rest-4m-m9.md` und `antigravity-rest-4m-m8.md` sind noch nicht gegengelesen. Verwende sie als Eingang und nenne, was du daraus übernimmst. Prüfe (SPEC-t), bevor du es benutzt, besonders den Schritt von der generischen zu jeder Ebene. Alle übrigen Werkzeuge sind wie in deinem ersten Restbericht.

## Regeln

Höchstens zwei Ansätze je Zustand. Teilantwort zulässig. Jede Aussage als übernommen, hergeleitet oder offen kennzeichnen. Neue Lemmata vollständig, auch für Charakteristik 2. Gescheiterte Ansätze nach Regel 7 unter `versuche/` (zweite Datei im selben PR). Rechnen erlaubt, je Block höchstens 30 Minuten.

## Form

Bericht `erkundung/n2n/opus-rest-4m-runde2.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Ende eine Tabelle der dann noch offenen Zustände. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
