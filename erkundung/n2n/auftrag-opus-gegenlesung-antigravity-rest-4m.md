Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung der Antigravity-Restberichte zu ⟨4,2,8⟩

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

Drei Berichte von Antigravity (Gemini 4 Neon, Reasoning mittel) liegen unter `erkundung/n2n/`:
- `antigravity-rest-4m-m8.md`
- `antigravity-rest-4m-m8-konstant.md`
- `antigravity-rest-4m-m8-rho6.md`

Sie schließen in Prosa aus:
- (5,7,12,1,1) und (5,5,10,0,3) ganz;
- (7,9,15,0,1) ganz;
- bei (6,8,13,0,2), (6,9,14,0,2) und (6,10,15,0,2) den Zweig γ = 1;
- bei allen fünf Profilen mit ρ = 6 den Zweig q = 6, bei (6,10,15,0,2) zusätzlich q = 4;
- bei (6,10,15,1,0) den Fall e = 1, bei (6,8,13,0,2) den Fall e = 1.

(SPEC-t) und den Ausschluss von (7,9,15,0,1) hast du schon geprüft, in `opus-rest-4m-runde2.md` §2 und in `opus-rest-4m-runde3.md` §2. Verweise dafür nur auf diese Stellen. Neu zu prüfen sind:

1. `antigravity-rest-4m-m8.md` §1: Lemma 2 (TR8 und Q20-hull bei m = 8), insbesondere die Rangvoraussetzung rk F_x^v = ρ. Außerdem Lemma 3 (Q-Komm-2).
2. Ebenda §3: Nr. 3 (b_* = 1 über (SPEC-t), dann Konstanz) und Nr. 4 (Transport, dim R⁺ = 15 < 20).
3. Ebenda §4: die Ausschlüsse von q = 6 und γ = 1 bei Nr. 5 bis 9, von q = 4 bei Nr. 7 und die Restlagen.
4. `antigravity-rest-4m-m8-rho6.md` §2: das Hilfslemma HROOT, WS, SV, STR auf H = J^⊥. Ebenda §3.1 und §3.4: die Ausschlüsse e = 1, die Folgerung ρ⁺ = 8 und die Koszul-Bilanz auf Y₀.
5. Die Arithmetik aller Tabellen und die Restlisten.

Die Eingänge, die dort als übernommen und gegengelesen gekennzeichnet sind, gehören nicht zum Gegenstand.

## Form

Datei `erkundung/n2n/opus-gegenlesung-antigravity-rest-4m.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“

Inhalt:
- ein Gesamturteil;
- je Prüfpunkt ein Urteil und die erste Lücke, mit Reparatur, falls nötig;
- am Ende eine Tabelle der Zustände bei m = 8, die nach deiner Lesung offen bleiben. Beziehe dabei deine eigenen Restberichte ein.

Rechnen ist erlaubt, je Block höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
