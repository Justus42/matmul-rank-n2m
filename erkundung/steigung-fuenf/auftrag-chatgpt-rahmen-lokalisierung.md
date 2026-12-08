Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Lokalisierung von Konik-Rahmen auf Blocksummen

Ergebnis als neue Datei `chatgpt-rahmen-lokalisierung.md`; Justus legt sie unter `erkundung/steigung-fuenf/` ab. Am besten im Chat von `chatgpt-gegenlesung-fable-rang-zwei.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- Fable (`claude/fable-rang-zwei-kosten.md`):
  - Bei Δ_A = 0 ist ein Verfahren genau ein exakter Blockkern plus ein biorthogonaler Konik-Rahmen (i) bis (iii) mit Bedingung (KR). Kandidat K₀: Ein solcher Rahmen erzwingt ℓ ≤ m.
  - Hindernis (§3): Vier gedrehte Sechserkerne über F₂ und ein angebautes Rang-2-Paar geben einen exakten Blockkern mit m = 24, ℓ = 25. Aus den Blockgleichungen allein folgt also keine Kappe.
  - Deine Gegenlesung trägt alle fünf Punkte.
- Claude Code (`claudecode-kern-24-f4.md`):
  - Über F₄ ist offen, ob dieser Kern einen Rahmen trägt.
  - Ein Rahmen mit Zeilen nur in den drei F₂-rationalen y-Punkten ist ausgeschlossen, und jeder Rahmen braucht alle fünf y-Punkte.
  - Bis auf einen Rest der Dimension 6 zerfällt das Problem in vier lokale Stücke V_i der Dimension 22 (§2.4).
  - Die Einschränkung auf eine Spaltengruppe ist ein exakter Sechserkern (Einschränkungslemma). Weil ein Rang-eins-Term in mehreren Gruppen wirken kann, gibt das keinen Widerspruch.
  - Die SAT-Suche ist ohne strukturelle Aussage aussichtslos (§6).
- **Warnung:** Strassens Direktsummen-Vermutung ist allgemein falsch (Shitov). Rang ist auf direkten Summen also nicht immer additiv. Eine Lokalisierung kann nur aus der besonderen Struktur hier kommen (exakter Blockkern, Δ_A = 0, Konik-Bindung (KR)), nicht aus einem allgemeinen Prinzip.

## Ein Ziel

**Klären, ob ein Konik-Rahmen auf einer direkten Summe exakter Blockkerne o. B. d. A. entlang der Summanden lokalisiert werden kann.** Das heißt: Jedes Rahmenelement liegt in einem Summanden, bis auf einen Rest, dessen Dimension nur von den nicht zerfallenden Blöcken abhängt. Gesucht ist ein Beweis oder ein Gegenbeispiel.

Zwei Teilfragen:

1. **Allgemein:** Seien zwei exakte Blockkerne (m₁, ℓ₁) und (m₂, ℓ₂) über K mit |K| ≥ 4 gegeben, als direkte Summe in getrennten Spaltengruppen. Folgt aus (i) bis (iii) und (KR) für die Summe, dass jeder Summand für sich einen Rahmen trägt? Oder lässt sich ein Rahmen der Summe so umformen, dass seine Elemente lokal liegen, ohne die Länge zu ändern? Wo genau gehen (KR) und die Biorthogonalität ein, und wo könnte ein Term mit β-Träger in der einen und γ-Träger in der anderen Gruppe etwas sparen?
2. **Am Kern m = 24, ℓ = 25:** Nur wenn Teilfrage 1 schließt: Wende das Ergebnis an. Welche endliche Frage bleibt (etwa ein Sechserkern plus das Rang-2-Paar über F₄)? Schreibe sie so genau auf, dass eine Rechnung sie entscheiden kann.

**Abbruchregel:** Schließt Teilfrage 1 nicht, höre dort auf. Liefere dann eins von beiden: ein konkretes Gegenbeispiel (ein nicht lokalisierbarer Rahmen auf einer kleinen Blocksumme) oder den genau fehlenden Satz samt kleinstem Fall, an dem er scheitert. Keine Rechnung; ein endliches System nur aufschreiben. Keine neuen Kleinfall-Listen.

## Lies

- `CLAUDE.md`
- `versuche/V-C1-kompression-zusammenlegen.md` und `versuche/V-Z2-kappe-zwei-v.md` (gescheiterte Wege, nicht wiederholen)
- `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md` §0, §1, §3, §4
- `erkundung/steigung-fuenf/chatgpt-gegenlesung-fable-rang-zwei.md`
- `erkundung/steigung-fuenf/claudecode-kern-24-f4.md` §1, §2, §6
- bei Bedarf `erkundung/steigung-fuenf/claudecode-kern-24.md`

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Stellen markieren, die von der Charakteristik oder von |K| abhängen.
- Höchstens etwa 8 Seiten.
