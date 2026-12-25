Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): 14.3, H6 bei θ ≥ 2, die ungesättigten binären Reste

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md`.

## Lage

Dein Bericht `erkundung/char2-allgemein/opus-14-3-h6-theta-zwei.md` (nicht gegengelesen) schließt im binären Teil von H6 bei θ ≥ 2 einen der neun Labeltypen aus. Bei den übrigen acht bleiben 9 bis 108 Zeilen, zusammen 321 im Register `opus-14-3-h6-theta-zwei/ref/register.txt`. Sie zerfallen in drei Klassen:
- (R0): ohne reine Relation, nur bei θ = 3;
- (R1): volle reine Relation in einer Farbe mit dim D_c ≤ 12;
- (R1′): volle reine Relation in einer Farbe mit dim D_c ∈ {13, 14}.

Gemeinsame Hängestelle (§4.2): Alle Zeugen sind **ungesättigt** (Σκ_c < 3 + θ). Die Farbhüllen sind deshalb nicht direkt, und B′ sowie die Skalarzyklen (Satz F aus `chatgpt-14-3-h6-sechzehn.md`) greifen nicht. Gebraucht wird ein **Punktpreis für nicht direkte Farbhüllen**.

Dazu gibt es inzwischen:
- Dot, `chatgpt-14-3-h4-nichtbinaer.md` (nicht gegengelesen): gemeinsamer Verdrehungsschnitt (D1)/(D2) und Aktiv-/Inaktiv-Lift mit Normalenrang und K4. Prüfe, was davon im binären H6-Rest ohne Sättigung trägt.
- Dot, `chatgpt-14-3-theta-zwei-binaer.md` (gegengelesen): Satz L und der affine Preis L1. L1 gibt den Preis voller Relationen über die affinen Punktzeilen, auch für gemischte Labels.
- Deine Vermutung zu (R1′): Eine volle reine Relation schließt auch bei dim D_c = 13, 14 Labelvergleiche aus oder kostet κ_c ≥ 2 (H6 §2). Die Abbildung auf die K-Graphen von Satz L fehlte noch.
- Deine gescheiterte Schranke 15 + γ für (R1) (§4.3, `versuche/V-OH6TZ-h6-theta-zwei.md`).

## Ziel

Ein Ziel: **Entscheide die binären Reste von H6 bei θ ≥ 2.** Am wertvollsten ist ein Punktpreis für nicht direkte Farbhüllen, der allgemein formuliert ist. Er träfe vermutlich auch andere ungesättigte Lagen, etwa die H4-Reste. Ergebnis je Klasse und Labeltyp: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Der nichtbinäre Teil ist nicht Gegenstand. Hochrisiko-Routen sind erlaubt.

Eingänge: (IH_14) und die Berichte zu 14.3. R₂(14) ist kein Eingang.

**Abbruchregel:** Nach drei Ansätzen ohne Fortschritt bei einer Klasse benennst du die Hängestelle, legst den Ansatz unter `versuche/` ab und gehst zur nächsten.

## Lieferung

- `erkundung/char2-allgemein/opus-14-3-h6-ungesaettigt.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne jede Aussage als hergeleitet, übernommen, nachgerechnet oder vermutet.
- Falls gerechnet wird, `erkundung/char2-allgemein/opus-14-3-h6-ungesaettigt/` mit POSIX-`run.sh`: Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen, pip ohne geerbtes PIP_TARGET, eine absichtlich verfälschte Gegenprobe.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `opus-14-3-h6-ungesaettigt` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
