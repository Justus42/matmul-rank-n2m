Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `codex-astra-a9-lean-bauplan.md` (PR #920)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: der Bericht ganz. Die zitierten Lean-Zeilen habe ich nicht einzeln nachgeschlagen. Kein Lean-Lauf.

## Inhalt

**übernommen (Quelle)** — GPT 6.2 Astra in Codex, Quelltextabgleich gegen `main` (Commit `6e5ec1c4ebeb`). Die Tabelle ordnet allen 31 Schritten der Wegdatei vorhandene Lean-Sätze zu oder entwirft neue Satzköpfe. Ziel ist `noCaseA_charTwo` und daraus, zusammen mit P7, P8 und P11, `rank_three_two_nine_eq_all : tensorRank K 3 2 9 = 45` über jedem Körper. Die Arbeit ist in fünfzehn Pakete A bis O gegliedert, mit Schätzungen von zusammen etwa 3.600 bis 6.300 Lean-Zeilen. Als offen benennt der Bericht selbst die Übergänge Nr. 19 und Nr. 24 und die Bézout-Schnittstelle in Paket N. Für Paket N schlägt er einen Rangvergleich im Grad zehn als Alternative vor.

## Anmerkungen des Begleitchats

**hergeleitet (Prosa)**

- **Q2 fehlt.** Der Bauplan führt u ≥ 7 über das Spektral- und das Brent-Budget (Nr. 13–14, Paket F, 280–460 Zeilen). Nach Q2 in `chatgpt-globale-operatorstarrheit.md` folgt 3u ≥ 20, also u ≥ 7, direkt aus der Quotientenbasis. Diese Basis baut Paket I ohnehin (Nr. 18, `QuotBasis bq`). Mit Nr. 12 (u + dim D = 8) gibt das u = 7 und dim D ≤ 1. Paket F könnte damit entfallen, wenn Nr. 16 sonst nichts aus Nr. 13–14 braucht. Der Bericht nennt als Nebenfolge von 13–14 nur Σδ = 11. Zu klären ist, ob Q2 vor Nr. 16 verfügbar ist, ob also die Quotientenbasis von Nr. 18 nicht selbst auf Nr. 16 aufbaut. Nr. 18 nennt als Eingänge 7–9 und 16. Davon wäre nur der Teil aus 7–9 nötig.
- **Dateiname der Wegdatei.** Auf `main` liegt die Wegdatei als `3578b6e8-chatgpt-a9-wegdatei-starrheit.md`. Der Bericht verlinkt richtig. LOG-Teil 353 und die Übergabe nennen den Namen ohne Präfix. Dort führt die Referenz ins Leere; der LOG wird nicht umgeschrieben.
- **Umfang.** Mehrere tausend Lean-Zeilen sind ein Stufenprojekt, keine Begleitarbeit. Ob es eine neue Stufe gibt, entscheidet Justus.
- **Schärfer.** Der letzte Punkt verkürzt den Vertrag von Paket L auf eN = 2 und ρk = 3. Er stützt sich auf die Fable-Gegenlesung, also auf ein Claude-Modell, und ist außerhalb der Claude-Familie nicht gegengelesen.

## Offen

**offen** — Ob die zitierten Lean-Zeilen und Satzköpfe stimmen, prüft erst ein Lean-Lauf. Ebenfalls offen: die Abhängigkeit Q2 vor Nr. 16, die Lücken an Nr. 19 und Nr. 24 und die Schnittstelle in Paket N.
