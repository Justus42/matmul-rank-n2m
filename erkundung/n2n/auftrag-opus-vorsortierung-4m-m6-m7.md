Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Vorsortierung ⟨4,2,6⟩ und ⟨4,2,7⟩ für einen Astra-Angriff

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15).

## Ausgangslage

Deine Bestandsaufnahme `erkundung/n2n/opus-restlisten-4m-klein.md` (mit `opus-restlisten-4m-klein-programme/`) lässt nach den damaligen Zahlentests bei m = 6 und m = 7 noch 66 bzw. 56 Profile übrig. Längen sind 38 und 44. Gelänge der Ausschluss, wäre 6m + 3 = 39 bzw. 45 exakt. Laut §4.3 fehlen dort ein Ersatz für Lemma 2, ein Schluss ohne Sättigung und ein Ersatz für (P5), vor allem bei Schlupf 3 und 4 mit s ≤ 1.

Seither sind für m = 8 und m = 9 viele neue Werkzeuge entstanden und gegengelesen worden:
- Wurzel-Starrheit, Q20/Q10, Kommutationsschranke (A9-1, A8-1);
- HH/HH9, QZ, Q20-hull, Ankertransport, GL, KZ (A8-2, A9-2, `opus-rest-4m-m9.md`);
- (SPEC-t), SJ, PR, Eigenwerttechnik/WZ (`antigravity-rest-4m-m8*.md`, `opus-rest-4m-runde2.md`, `opus-rest-4m-runde3.md`);
- BR2, Teilkern mit (P7) (A8-4, A9-4);
- das Lemma zur bewegten Zusatzzeile (dim ker E ≤ 2) und das Zähllemma (`codex-astra-rest-4m.md` §§2, 4, mit den Gegenlesungen #1336 und #1337).

## Aufgabe

Die Aufgabe ist Vorsortierung, kein neuer Beweis.

1. **Werkzeugtabelle:** Gib jedes dieser Werkzeuge, das zu einem Zahlentest oder einer Fallreduktion führt, in m-allgemeiner Form an. Nenne die Voraussetzungen, etwa Δ, s, j, υ, Konstanz, q oder den Gleichheitsfall. Markiere für jedes Werkzeug, ob es nach den Gegenlesungen für m = 6 und m = 7 wörtlich gilt, nur mit einer Anpassung gilt, die du benennst, oder nicht gilt.
2. **Anwendung:** Wende alle wörtlich geltenden Tests auf die Profile bei m = 6 und m = 7 an, je Zustand (Δ-Zweig, bei Δ ≥ 1 auch q und γ, soweit die Zahlen das tragen). Erweitere dazu das Programm `restlisten.py` oder schreibe ein neues. Lege es unter `erkundung/n2n/opus-vorsortierung-4m-m6-m7/` ab, mit Aufruf und Ausgabe.
3. **Einordnung des Rests:** Ordne jeden übrigen Zustand einer von drei Klassen zu:
   - (a) Ein vorhandenes Argument überträgt sich vermutlich mit kleinen Änderungen; nenne es.
   - (b) Der Zustand gehört zur gemeinsamen Hürde von m = 8 und 9, und das Astra-Lemma greift vermutlich.
   - (c) Es fehlt wirklich ein Werkzeug, typischerweise bei Schlupf 3 und 4 oder bei s ≤ 1 ohne Sättigung. Beschreibe für jede Gruppe aus (c) knapp, was fehlt.
4. **Zuschnitt:** Schlage für Astra (Codex) höchstens zwei Pakete vor, mit ihrer Zustandsliste und dem jeweiligen Kern der Schwierigkeit.

Wo ein Ausschluss offensichtlich ist, darfst du ihn mitnehmen, gekennzeichnet als „hergeleitet“. Suche aber keine neuen Beweise; die sind Astras Aufgabe.

## Form

Bericht `erkundung/n2n/opus-vorsortierung-4m-m6-m7.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang die Zahlen: wie viele Zustände fallen durch Zahlentests, wie viele liegen in den Klassen (a), (b) und (c), je m. Danach Werkzeugtabelle, Restliste und Paketvorschlag. Rechnen erlaubt, je Block höchstens 30 Minuten. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien außer dem Programmordner.
