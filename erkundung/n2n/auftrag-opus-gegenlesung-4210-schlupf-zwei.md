Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung Schlupf zwei bei ⟨4,2,10⟩, Länge 62

Repo: github.com/Justus42/matmul-rank-n2m, Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/n2n/chatgpt-4210-schlupf-zwei.md`, die sechs Prüfpunkte aus §5 des Berichts:

1. §2: Reichweite von (FR-V)/(STR), die Dualklassifikation bei Δ = 1 unabhängig von υ, (PZ) auch bei G_z = 0;
2. §3.1: Wurzelargument auf dem konstanten Hüllenquotienten (RH), samt Striktheit;
3. §3.2: Transport der Hüllenkerne, (VAR) erst auf dem tatsächlichen Scheibenkern, Dimension 2(10 − q − ε) und Budget 4ε in (PZ+);
4. §§3.3–3.4: (BLOCK) mit dem linearen Kneser-Satz, (RP links), das Lemma zur statischen Restriktion;
5. §3.4: (ENV), Vollständigkeit des Scheibenbaus bei Budget zwei;
6. §§3.5–3.7: E ≤ 4, ρ_X⁺ ≤ ρ + E, (RH-X), der Ausschluss der zehn Profile, (C2), (SAT4).

Zu Punkt 4 bitte zusätzlich: Prüfe an der Quelle (Mirandola–Zémor, „Critical pairs for the Product Singleton Bound“, arXiv:1501.06419v2, Theorem 3.3), ob der Satz in der benutzten Form gilt, also für Unterräume von F^N mit komponentenweisem Produkt über einem beliebigen, auch unendlichen Körper, mit dem Stabilisator von UV. Wenn du die Quelle nicht abrufen kannst, sag das und lies den Rest relativ zu dieser Annahme.

## Eingänge

(KW), (DS), (SB), (ZS) nach `erkundung/n2n/opus-gegenlesung-ds.md`; Schlupf 0 und 1 nach `erkundung/n2n/opus-gegenlesung-4210-gesaettigt.md`, `erkundung/n2n/opus-gegenlesung-4210-schlupf-eins.md` und `erkundung/n2n/opus-gegenlesung-4210-rho7.md`. Den Zahlenfilter in §4 hat der Begleitchat nachgefahren (Ausgabe zeichengleich).

## Form

Datei `erkundung/n2n/opus-gegenlesung-4210-schlupf-zwei.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ein Gesamturteil (trägt / trägt mit Reparatur / trägt nicht) und je Prüfpunkt die erste Lücke mit Reparatur, falls nötig. Rechnen erlaubt, ein Block von höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
