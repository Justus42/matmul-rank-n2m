Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Abgleich des Polynommodells gegen alle Eingänge

Repo: github.com/Justus42/matmul-rank-n2m. Lies `CLAUDE.md` (Regeln 2, 3, 5, 6, 7, 11, 15), dann `erkundung/fable-grundfragen.md` §3.6 und §6 (B8) sowie `erkundung/grundfragen-programme/LIESMICH.md`.

**Ziel:** Stimmt Fables Behauptung (B8), dass das abgeschnittene Polynommodell jeden Eingang der folgenden Texte erfüllt (außer der Lage der α_t über F_q)?

- `erkundung/n2n/chatgpt-n4-beweisfassung.md`
- `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md`
- `erkundung/n2n/chatgpt-moonshot-525.md` (von Fable nicht abgeglichen)
- `erkundung/n2n/chatgpt-produktvariante.md`

Liste die Eingänge (Lemmata, Ungleichungen, Identitäten) dieser Texte vollständig auf und prüfe jeden am Modell. Für n = 4 mit D = 2 und D = 3 auch rechnerisch, mit `erkundung/grundfragen-programme/rm_model.py` als Ausgangspunkt.

**Abbruchregel:** Beim ersten Eingang, den das Modell verletzt, aufhören und ihn genau beschreiben; das wäre die gesuchte fehlende Bedingung. Höchstens zwei Rechenblöcke zu je 30 Minuten. Kein Lean.

**Form:** `erkundung/n2n/opus-polynommodell-abgleich.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst, dann die Tabelle der Eingänge (Quelle, Aussage, Ergebnis am Modell, von Hand oder gerechnet). Geänderte oder neue Programme unter `erkundung/grundfragen-programme/` in denselben Pull Request. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
