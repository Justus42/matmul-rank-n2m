Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung ⟨3,3,m⟩ ≥ 6m + 3 ab m = 28

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit im Bericht.

Du bist Leser, nicht Autor. Du bekommst kein erwünschtes Ergebnis. Ein zweiter Leser eines anderen Anbieters folgt später, gebündelt mit anderen Gegenständen.

## Gegenstand

`erkundung/format-npm/chatgpt-333-schwelle.md` (ChatGPT), ganz. Die Eingänge, die dort genannt werden, gelten als gegeben, und du liest sie nur nach Bedarf:
- `erkundung/fable-333-plus-eins.md`;
- `erkundung/format-npm/fable-delta-positiv.md` (§§5–6, §6.2 Hüllenfassung von Lemma B);
- `erkundung/format-npm/chatgpt-333-delta-eins-ausschluss.md`;
- `erkundung/format-npm/chatgpt-l2-restprofile.md` ((MS4));
- `erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md` ((MM)).

## Urteile getrennt je Punkt

1. **Übertragung auf n = p = 3, §§1–2:** Passen Zeilenrauminklusion, Restbudget t und die zwei Schnitte zu Fables Bilanz g + 2ε₁ + 2Δ + t = 8? Stimmt j ≤ (3m + 2 − t)/2?
2. **Δ = 0, §2:** 2m ≤ j + 2t, also m ≤ 2 + 3t ≤ 17.
3. **Δ = 1, Schranke (1), §2:** b ≥ 2m − j − 2t, wobei die zwei Kopien des Ausnahmeblocks je höchstens b kosten.
4. **Schranke (2), §3:** u ≥ 3m − j − 8t − ⌊m/3⌋ aus der Hüllenfassung von Lemma B.
5. **Schranke (3), §3:** Annulliert auch zH den Raum J_I? Folgt u + dim J_I ≤ m + 1?
6. **Neue Inklusion, §3, der Kern des Berichts:**
   - V_K*⊗U* liegt im Spann der rechten Faktoren β_i, i ∈ I, mit den rohen Faktoren;
   - h_I ≤ 2k über den konstanten linken Annullator;
   - nach Einschränkung auf T⊗Y gilt dim J_I ≥ 2⌈h_I/2⌉;
   - daraus folgt (4).
7. **Schwellen, §4:** die Rechnung bis (11/6)m ≤ 4 + (33/2)t und die ganzzahligen Fälle t ≤ 1 (ab 12), t = 2 (ab 19) und t = 3 (ab 28). Gibt es außer den drei Fenstern noch Belegungen mit Δ = 1? Ist die Zusammensetzung mit Δ = 0, Δ = 2 und der dünnen Rückkehr vollständig?

**Abbruchregel:** Ein Fehler in einem Punkt beendet nur diesen Punkt. Keine Reparatur. Kleine Kontrollrechnungen sind erlaubt, höchstens ein Rechenblock von 30 Minuten.

## Form

- Ergebnisdatei `erkundung/format-npm/opus-gegenlesung-333-schwelle.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Urteil zuerst, als Tabelle je Punkt: trägt / trägt mit Lücke (welche) / trägt nicht (warum).
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien. Keine Fremdmodelle, keine Subagenten.
