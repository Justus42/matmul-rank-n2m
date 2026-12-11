Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable: Schnittterm χ und das Paketbudget (VD₀)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die beigefügten Dateien, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht. Die Bridge legt deine Antwort ab.

## Beigefügt

- `erkundung/steigung-fuenf/chatgpt-moonshot-operatorstarrheit-I.md` (kurz MI): Rahmen, (M1)–(M13).
- `erkundung/steigung-fuenf/claude/fable-moonshot-lift-kernlemma.md` (kurz FB): deine eigene frühere Antwort mit 𝔥₂, (P1)–(P6) und (VD₀).
- `erkundung/steigung-fuenf/chatgpt-vd0-viereck.md` (kurz VQ): Vierecksfall, Kanalbilanz (V5) 2b_I ≥ 4s − 3r_I, Träger ≤ 7 ausgeschlossen.
- `erkundung/steigung-fuenf/chatgpt-vd0-summierbarkeit.md` (kurz SU): (V5) auf dem Gesamtträger gibt nur (M12). Die Bruchstelle ist der Schnittterm χ(I, J) = Σ_P dim(Z_{I,P} ∩ Z_{J,P}) in b_{I∪J} = b_I + b_J − χ (S5). In SU fehlen Formelstellen, die Definitionen stehen in VQ §2.1.

## Lage

**übernommen (Quelle)** — Im exakten Split-Fall Δ_A = 0 mit d = 0, blocktreu, gilt h₂ = 𝔥₂ (FB §2.1). Gilt (VD₀): 𝔥₂ ≤ 4η, so folgt 7r ≥ 34m > 63/13·m. Lokal sind kleine Paketträger ausgeschlossen (VQ). Global gibt (V5) mit (M5) nur 𝔥₂ ≤ η + 2(ℓ − m) (SU). Echte HK-Verfahren haben ℓ ≤ m, dort ist alles trivial (FB §2.0).

## Ein Ziel

**Eine Schranke für den Schnittterm χ, die (V5) summierbar macht und daraus (VD₀) liefert oder ein konkretes c < 1 in 𝔥₂ ≤ 4η + c·(ℓ − m).** Gleichwertig: eine globale Ungleichung, die Blocküberschneidungen verschiedener Paketkanäle durch zusätzliche Paarrelationen oder durch η bezahlt.

Mögliche Hebel, nicht verbindlich:

- Die Paketkanäle w ∈ G₂ sind linear unabhängig, und τ_w ist injektiv (FB, P2). Überschneiden sich die aktiven Anteile zweier Kanäle in einem Block X_P, dann hängen ihre rechten Vektoren dort voneinander ab. Erzwingt das eine zusätzliche Paarrelation oder Bilddimension?
- Die Normalenidentität (P3) und der Kanalausschluss (P4).
- Eine gewichtete Fassung von (V5), etwa mit Gewichten je Blockpunkt nach der Zahl der beteiligten Kanäle, statt Mengenvereinigung.

Liefere eines von drei Ergebnissen:

- **Beweis:** ein Beweis in Prosa mit allen Eingängen markiert;
- **Bedingter Beweis:** ein bedingter Beweis mit genau einer benannten offenen Aussage, kleiner als (VD₀);
- **Gegenbefund:** ein Gegenbefund, also eine lokale Konfiguration aktiver Blockanteile, die alle bekannten Bedingungen ((V5), (P1)–(P6), Quotientenbasis) erfüllt und große χ hat. Er muss so konkret sein, dass Claude Code ihn nachrechnen kann. Dann ist der χ-Weg nicht tragfähig, und du sagst das klar.

## Form der Antwort

- Höchstens vier Seiten, mit den Marken „hergeleitet (Prosa)“ oder „offen“. Nie „bewiesen“.
- Formeln als Klartext.
- Am Ende eine Zeile Urteil: trägt der χ-Weg, trägt er bedingt, oder ist er erschöpft.

**Abbruchregel:** Plane dein Denken so, dass Text übrig bleibt. Schreibe spätestens bei der Hälfte des Budgets den Zwischenstand. Schließt das Ziel nicht, liefere den bedingten Beweis oder die genaue Stelle, an der es hängt.
