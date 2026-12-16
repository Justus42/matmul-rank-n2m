Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): ⟨4,2,6⟩ und ⟨4,2,7⟩, gesättigte Muster (Gruppe SAT2)

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15).

## Aufgabe

Deine Vorsortierung `erkundung/n2n/opus-vorsortierung-4m-m6-m7.md` §4.2 ordnet die Gruppe **SAT2** der Klasse (a) zu: 14 Zustände bei m = 6 und 20 bei m = 7, alle mit Δ = υ = 2. Für sie sollen sich die alten Sättigungsmuster übertragen: die Kette mit K7, KL mit κ = 0 und P5, die SL-Ebene und die Bildebene.

Führe diese Übertragung aus. Je Zustand gehören dazu:
- das Muster,
- alle Zahlen (d_M, PW, Kettendimensionen, Endwiderspruch),
- die Quelle des Arguments, also der Abschnitt in den Paketen A8, A9 oder 4210–4215.

Schreibe Beweise nicht neu, wo das Argument wörtlich trägt. Benenne genau, wo es bei m = 6 oder 7 nicht trägt, zum Beispiel bei einer Kettenlänge, für die K7 nicht greift. Solche Zustände verschiebst du in die Gruppe SAT2-open.

Andere Gruppen gehören nicht zu diesem Auftrag. Pakete A und B gehen an Astra.

## Form

Bericht `erkundung/n2n/opus-4m-m6-m7-sat2.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Darin eine Tabelle je Zustand: Muster, Zahlen, Ergebnis. Am Ende eine Liste der Zustände, die offen bleiben.

Rechnen ist erlaubt, je Block höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
