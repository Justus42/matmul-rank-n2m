Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable: Moonshot M3, defektstabile Operatorstarrheit (erster Schritt)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die beigefügten Dateien, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht. Die Bridge legt deine Antwort ab.

## Beigefügt

- `erkundung/steigung-fuenf/forschungsstrategie-steigung-5.md` (kurz ST): §3.2, §4 und §5, M3.
- `erkundung/steigung-fuenf/chatgpt-moonshot-operatorstarrheit-I.md` (kurz MI): Operatorbrücke (M1)–(M2), Lift-Büschel, Minimalindizes, (M5)–(M6). Gilt nur für den exakten Split-Fall Δ_A = 0.
- `erkundung/steigung-fuenf/claude/fable-moonshot-lift-kernlemma.md` und `erkundung/steigung-fuenf/claude/fable-schnittterm-chi.md`: deine früheren Antworten. Der χ-Weg ist erschöpft, und nur T und N tragen.
- `erkundung/steigung-fuenf/chatgpt-moonshot-hasse-paarraum.md` (kurz HP): der Hasse-Graph w + S = G(f) für alle Brent-Paare, charakteristikfrei und **auch bei Δ_A > 0**. Er ist ein möglicher Baustein für den gestörten Operator.
- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`: Rahmen und Δ_A.

## Lage

**übernommen (Quelle)** — Das 63/13-Optimum liegt bei Δ_A = 6m/13, das Optimum von 354/73 bei Δ_A/m um 0,57. Eine Aussage nur für Δ_A = 0 bewegt die allgemeine Schranke nicht. Nach ST §4 genügt für eine Steigung über 4,9 die Kappe ℓ ≤ m + c·Δ_A mit c < 21/20. ST §5, M3, nennt als Prüfziel die beiden Schranken h ≥ 2(ℓ − m) + η − a·Δ_A und h ≤ η + b·Δ_A mit a + b < 2,1.

## Ein Ziel

**Konstruiere für Δ_A > 0 einen gemeinsamen Operator oder ein erweitertes Lift-Büschel und bestimme, wie stark die Operatoridentitäten aus MI (M1), (M2) und (M7) gestört sind. Gemessen wird der Rang der Störung in Abhängigkeit von Δ_A.**

1. Wo genau braucht MI §1 den exakten Split? Benenne die Schritte, also die Biorthogonalität der Y-Basis, die Basis c_s von V² und die Definition von K, und für jeden, was bei Δ_A > 0 fehlt.
2. Welche Ersatzstruktur bietet HP (Hasse-Graph, Quotientenoperator G) bei Δ_A > 0? Lassen sich T und N als Operatoren modulo eines Störraums Σ definieren, und ist dim Σ ≤ a·Δ_A mit einer festen Konstanten a?
3. Was folgt für (M6) und die Rechtsnullität h, also für die Konstanten a und b?

Liefere eines von drei Ergebnissen:

- **Störsatz:** ein Störsatz mit konkreten Konstanten und markierten Eingängen;
- **Bedingt:** ein bedingter Satz mit genau einer offenen Aussage;
- **Quantifizierter Verlust:** die Stelle, an der die Störung nicht linear in Δ_A beschränkt ist, mit dem Verlust beziffert, so wie die Abbruchregel in ST M3 es verlangt.

## Form

- Höchstens vier Seiten, Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“. Nie „bewiesen“.
- Formeln als Klartext.
- Am Ende eine Zeile: welche Konstanten a und b, und ob a + b < 2,1 in Reichweite ist.

**Abbruchregel:** Keine Klassifikation aller Minimalindizes. Ist die Störung nur mit einem großen Vielfachen von Δ_A kontrollierbar, beziffere den Verlust und hör auf. Plane das Denken so, dass Text übrig bleibt, und schreibe spätestens bei der Hälfte des Budgets.
