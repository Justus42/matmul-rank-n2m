Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable: Moonshot I gegenlesen und zum Paketlemma weiterführen

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die beigefügten Dateien, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht. Die Bridge legt deine Antwort ab.

## Beigefügt

- `erkundung/steigung-fuenf/chatgpt-moonshot-operatorstarrheit-I.md` (kurz MI): ChatGPT, exakter A-Split-Fall Δ_A = 0.
- `erkundung/steigung-fuenf/pruefung-chatgpt-moonshot-operatorstarrheit-I.md`: die Lesenotiz. Nachgerechnet sind schon (M9) und (M11)–(M13). Wiederhole das nicht.
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`: Rahmen und Konventionen. §5 listet gescheiterte Wege, die du nicht wiederholen sollst.
- `erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md` (kurz GO): Q1–Q5 und Q14, als Kontext.

## Teil 1: Gegenlesung

Gib für jeden Punkt ein Urteil: **trägt**, **trägt mit Ergänzung** oder **Lücke**.

1. **§1:** Folgen (M1) und (M2) wirklich nur aus dem exakten Split und der Biorthogonalität des Konik-Rahmens? Prüfe vor allem die Normalisierung g(a_t) = 1 über einem Erweiterungskörper, die Surjektivität von π_g auf V und das gemeinsame Bild der B_f in D.
2. **§2:** Stimmen (M3)–(M6)? Dazu gehören die Rangbilanz u = 2m − ℓ − d − η und die Wohldefiniertheit von η.
3. **§3:** Folgt (M7) aus der Kommutation der 𝒜_f? Ist 𝒮 injektiv (über die Ω-Quotientenbasis)? Ist die Einbettung (M8) in Γ²H_∞ ⊗ W, auch in Charakteristik 2?
4. **§4:** (M10): Ist h₂ = dim G₂? Gilt G₂ ⊆ G_∞(g)?

## Teil 2: Weiterführung (ein Ziel)

**Ziel:** Ein Paketlemma h₂ ≤ 4η + c·d mit c < 1 im exakten Split-Fall, am besten mit c = 0, also G₂ = 0 bei η = 0. Oder die genaue Stelle, an der es scheitert.

Hinweise aus MI §7:

- Ein abstraktes symmetrisches Büschel kann ein ganzes Paket Γ²H_∞ ⊗ w enthalten. Der Beweis muss also die eingebetteten Ω- und Y-Daten benutzen, insbesondere die vollständige duale Y-Basis.
- Mögliche Nebenbedingungen sind die antisymmetrischen Normalenkoeffizienten aus §3 und die Injektivität aus GO (Q4).
- Setze w nicht mit einem beliebigen Element des Ω-Netzkerns gleich. HK8⊕naiv1 hat G_∞ ≠ 0, aber keine Pakete.

Liefere eines von drei Ergebnissen:

- **Beweis:** ein Beweis in Prosa für ein konkretes c < 1, mit allen Eingängen markiert;
- **Bedingter Beweis:** ein bedingter Beweis mit genau einer benannten offenen Aussage, so klein wie möglich, als Auftrag für den nächsten Schritt;
- **Gegenbefund:** ein Gegenbefund, also ein Rahmen, der die Daten erfüllt und h₂ > 4η + d hat. Er muss so konkret sein, dass Claude Code ihn mit vollständiger Brent-Prüfung nachrechnen kann.

Zusätzlich: ein kleiner Testfall mit η > 0 oder B_f ≠ 0, den Claude Code als Nächstes rechnen soll. Beschreibe ihn nur, rechne ihn nicht.

## Form der Antwort

- Teil 1: je Punkt erst das Urteil, dann höchstens zehn Zeilen.
- Teil 2: höchstens drei Seiten, mit den Marken „hergeleitet (Prosa)“ oder „offen“. Nie „bewiesen“.
- Formeln als Klartext.

**Abbruchregel:** Teil 1 kommt zuerst und vollständig. Findest du dort eine Lücke in §1 oder §3, dann beschreibe sie und gib Teil 2 nur als Skizze, wie es mit dieser Lücke weiterginge. Schließt Teil 2 nicht, liefere den bedingten Beweis oder den Zwischenstand. Antworte mit Text; verbrauche nicht das ganze Budget mit Nachdenken.
