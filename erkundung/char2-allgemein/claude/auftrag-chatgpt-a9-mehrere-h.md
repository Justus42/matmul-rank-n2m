Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Mehrgruppenlage über mehrere Defektgeraden

Ergebnis als neue Datei `chatgpt-a9-mehrere-h.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Im Chat von `chatgpt-a9-loeschsatz.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Nimm dir volle Denkzeit.

## Lage

**übernommen (Quelle)** — LS1–LS3: Eine einzelne H erlaubt nur die Löschung einer T-Eigenwertgruppe. Offen ist die Lage, in der die Sternanteile am Zentrum X zu mindestens zwei Gruppen gehören. Alle vier H teilen dieselben Blockvektoren C(k_P), denselben Operator T und dieselbe Zerlegung. Nur die Skalare s_H/n_H(P) und die Rahmen (A_H, B_H) hängen von H ab.

## Ein Ziel

**Entscheide, ob die Bedingungen Z_H = A_H ⊗ ν_H und TZ_H = B_H ⊗ ν_H für alle vier H zusammen die Mehrgruppenlage in der kleinsten Klasse (ein Zweierblock X, drei Sternkanten mit Zielteilung 2+1 oder drei verschiedenen Zielen, zwei Einzelkanten) ausschließen.**

1. **Gruppenweise Zerlegung.** Zerlege Z_H nach T-Eigenwertgruppen. Jeder Gruppenanteil ist eine feste Vektorfamilie mit Gewichten 1/n_H(P). Welche Bedingungen an die n_H folgen daraus, dass alle Gruppenanteile in einer Ebene ker n_H ⊗ Fν_H liegen?
2. **Widerspruch.** Nur wenn Teilfrage 1 Bedingungen liefert: Verträgt sich das mit vier verschiedenen H, der kubischen Unisolvenz und höchstens vier Geraden durch einen Punkt?

**Abbruchregel:** Liefert Teilfrage 1 nur Bedingungen, die schon eine einzelne H erfüllt, nenne das und höre auf. Keine anderen Klassen, keine Rechnung, keine Profilarbeit.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-loeschsatz.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-541-rest.md` (SR3, SR4)
- `erkundung/char2-allgemein/claude/chatgpt-a9-eine-h-minimal.md` (EH1–EH4)

Nicht öffnen: `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben, `opus-gegenlesung-*.md`.

## Form

Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Marken **hergeleitet (Prosa)**, **übernommen (Quelle)**, **offen**. Nicht „bewiesen“, „gelöst“, „beweisen“. Tabelle am Anfang. Charakteristik 2 markieren. Höchstens etwa 3 Seiten.
