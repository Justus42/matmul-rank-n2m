Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Röntgenbild der Pappus-Verfahren und Abstiegstest nach m = 12

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15). Regel 1 gilt wie die Ausnahme für Prüfer: Lies nur `CLAUDE.md` und die unten genannten Dateien, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`.

## Hintergrund

Für ⟨3,2,m⟩ gibt es echte Verfahren mit 5m − 1 Produkten:
- m = 13 bis 15 über Körpern mit mindestens drei Elementen;
- m = 16 über jedem Körper.

Sie liegen als Daten unter `erkundung/steigung-fuenf/pappus/`, zum Beispiel `3x2x13-r64-gf3-new.json`, `3x2x14-r69-gf3-m7.json`, `3x2x15-r74-gf3.json`, `3x2x16-r79-gf2.json` und `3x2x16-r79-gf3.json`. Offen ist, ob 5m schon bei m = 10, 11 oder 12 unterboten wird. Dieser Auftrag ist eine **Rechnung an vorhandenen Verfahren**, kein Beweis.

Werkzeug ist Lemma 1 aus `erkundung/char2-allgemein/chatgpt-m10-12-quotientenangriff.md` §1. Es ist nur Prosa und nicht gegengelesen.
- Ein Produktterm hat den Koeffizientenvektor w = (a⊗p, a⊗q, b⊗p, b⊗q) ∈ E⁴ mit E = A ⊗ U, A = F³ und U = F^m.
- Es gilt ν(w) = (a⊗q, b⊗q − a⊗p, −b⊗p), M = span{w_t} und B = ν(M).
- Für einen Unterraum G ⊆ U der Dimension j sei d_G = dim(B ∩ (A⊗G)³).
- Dann haben die auf U/G projizierten Produktzeilen den Rang r − 3j − d_G. Daraus folgt R(⟨3,2,m−j⟩) ≤ r − 3j − d_G.

## Ziel

1. **Lemma 1 nachprüfen.** Stimmt die Aussage für die Kodierung der Daten? Prüfe die Konventionen für Zeilen, Spalten und Transposition anhand der JSON-Dateien und ihrer Prüfer, und schreibe kurz auf, wie die Kodierung auf w abgebildet wird.
2. **Positivkontrolle.** Rechne d_G für alle Linien G in U an den Verfahren für m = 14, 15 und 16 über GF(3), denn dort sind die Zielwerte 64, 69 und 74 bekannt. Ergibt eine Linie d_G ≥ 2, dann **baue das projizierte Verfahren aus**, mit Basiswahl und neuen Ausgabeformen, und prüfe die Brent-Gleichungen exakt. Gelingt das nie, ist das kein Widerspruch zu Lemma 1, muss aber berichtet werden.
3. **Abstiegstest nach m = 12.** Gefragt ist, ob eine Linie oder ein kleiner Unterraum genügend Störverlust hat:
   - beim 64er-Verfahren (m = 13) eine Linie G mit d_G ≥ 2, das gäbe 59 bei m = 12;
   - beim 69er-Verfahren (m = 14) ein G mit j = 2 und d_G ≥ 4;
   - beim 74er-Verfahren (m = 15) ein G mit j = 3 und d_G ≥ 6.
   
   Rechne vollständig über GF(3) bei Linien und, wenn machbar, über GF(4) und für die GF(2)-Datei bei m = 16. Für j = 2 und 3 zähle nicht stumpf ab, sondern grenze die Kandidaten mit den Notwendigkeiten aus §3 des Sol-Berichts ein (Formel (F)). Wird ein Verfahren mit 59 Produkten für m = 12 gefunden, **prüfe es exakt** (Brent-Gleichungen, eigenes Programm) und lege es als JSON im Format der vorhandenen Dateien ab. Das wäre das wichtigste Ergebnis.
4. **Röntgenbild**, soweit die Definitionen es hergeben (`erkundung/char2-allgemein/chatgpt-restprofile-9-11.md`, `erkundung/chatgpt-m12-defektreduktion.md`). Für das 64er-Verfahren bei m = 13 sind gesucht:
   - die Größen dim B, dim V₁ und g = dim V_vert aus Sol §2;
   - k = dim HP₁ und L = dim HP₂, soweit sie aus den Daten folgen;
   - die Verteilung von d_G über alle Linien.
   
   Kurz: Sieht das Verfahren wie ein A-Profil aus (g = 0, n_H = 3) oder hat es positiven Defekt? Nimm nur Größen auf, die sich eindeutig aus den Definitionen berechnen lassen. Unklare Größen nennst du, statt sie zu raten.

Reicht die Zeit nicht, liefere in der Reihenfolge 1, 2, 3, 4.

## Regeln

- Rechnungen exakt, in C oder Python. Für Schleifen über viele Unterräume C, jeder Rechenblock höchstens 30 Minuten.
- Keine eigene Suche nach neuen Verfahren außer dem Abstieg aus Lemma 1.
- Keine Fremdmodelle, keine Subagenten.
- Gescheiterte Ansätze kommen nach `versuche/`.

## Form

Bericht `erkundung/char2-allgemein/opus-roentgen-pappus.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Skripte und gefundene Verfahren unter `erkundung/char2-allgemein/opus-roentgen-pappus/`. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Ziffern und ohne Urteil.

## Nachtrag 17.12.2026 (optional, nach Ziel 4): Ziel 5

Wenn Zeit bleibt, gib für das 64er-Verfahren bei m = 13 zusätzlich aus:
- die gemeinsame Rangverteilung (rk α_t, rk β_t, rk γ_t) über alle Terme;
- die Dimensionen dim(J P_k) für k = 0 bis 3, soweit J und P_k aus `chatgpt-restprofile-9-11.md` eindeutig berechenbar sind.

Anregung: `erkundung/char2-allgemein/gemini-m10-12-nebenanalyse.md`, Teil 3. Was nicht eindeutig definiert ist, nenne, statt es zu raten.
