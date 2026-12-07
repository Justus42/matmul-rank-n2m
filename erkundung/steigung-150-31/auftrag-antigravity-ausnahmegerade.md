Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Suche nach Verfahren mit langer Ausnahmegerade

Modell: Gemini 4 Neon, Reasoning hoch. Bis zu sechs Rechenblöcke zu je höchstens 30 Minuten. Keine Fremdmodelle.

Ergebnisdatei `erkundung/steigung-150-31/quadratisch/antigravity-ausnahmegerade.md` mit Skripten im selben Ordner, Pull Request an `main`. Titel ohne Ziffern, Zahlwörter und Urteil.

## Lage

**übernommen (Quelle)** — Der kleinste Fall der projizierten Rangschranke (9) lautet: Bei d = d_Ω = 1 und g = d_Y = 0 gilt t_λ = 0. Er ist offen (`quadratisch/chatgpt-atomtest-rangschranke.md`). ChatGPT leitet charakteristikfrei eine notwendige Bedingung für ein Gegenverfahren her (AT7, AT9):
- Ist t_λ > 0, dann trägt die Ausnahmegerade aus FP4 mindestens sieben Fasern, auf denen 1, x, x², x³, c_λ, xc_λ, b₀c_λ linear unabhängig sind (x = ℓ = a₁ + Ta₂).
- Im FP5-Grad 1 sind dafür mindestens sechs Ω-Fasern im Ausnahmeblock nötig.
- Im Grad 0 mit genau drei Ω-Fasern braucht es mindestens vier Y-Fasern auf derselben Geraden.

**übernommen (Quelle)** — Deine Kurzverfahren-Suche (`quadratisch/antigravity-kurzverfahren-tlambda.md`) fand in diesem Profil nur Charakteristik-2-Verfahren mit t_λ = 0. Keine Wanderung bei ungerader Charakteristik verließ die Startlänge. Solche langen Geraden hat bisher keine Suche gezielt erzeugt.

## Ziel

1. **Gezielte Konstruktion:**
   - Baue Verfahren in genau diesem Profil (d = d_Ω = 1, g = d_Y = 0) mit einer Ausnahmegerade, die viele Fasern trägt.
   - Zuerst Grad 0 mit drei Ω-Fasern und vier oder mehr Y-Fasern auf der Geraden. Dann Grad 1 mit sechs oder mehr Ω-Fasern im Ausnahmeblock.
   - Länge zunächst egal; als Ziel r möglichst nahe an 5m.
   - Ansätze: Blöcke mit vielen kollinearen a-Punkten von Hand setzen, dann mit Flips oder lokaler Suche zu einem vollständigen Verfahren ergänzen. Oder bestehende Verfahren so umbauen, dass Y-Fasern auf die Gerade wandern.
2. **Prüfung jedes Kandidaten:**
   - Brent-Gleichungen, SC und FE wie in deinen Kurzverfahren-Skripten.
   - Die Werte g, d_Ω, d_Y, t_λ, dim H_λ.
   - Die Zahl der Fasern auf der Ausnahmegeraden und der Rang der Siebenzeilen-Matrix (AT) auf ihnen.
3. **Körper:** F₅, F₇ und ein großer Primkörper. Charakteristik 2 als Kontrolle mitlaufen lassen.
4. **Auswertung:**
   - Ein Verfahren mit t_λ ≥ 1 in diesem Profil widerlegt den kleinsten Fall von (9). Dann in zwei Körpern prüfen und alle Daten offenlegen.
   - Ein Verfahren mit Rang 7 in (AT), aber t_λ = 0, ist ein wichtiger Befund: Dann reicht der Sieben-Faser-Test allein nicht. Gib an, welche Bedingung dort t_λ = 0 erzwingt.
   - Findest du nichts, ist das eine Nullmessung, kein Beweis. Sag, welche Teilräume du abgedeckt hast.

## Lies

- `CLAUDE.md`, `versuche/README.md`, `versuche/V-R9-relativer-rangverlust.md`
- `erkundung/steigung-150-31/quadratisch/chatgpt-atomtest-rangschranke.md` §0, §2, §3, §4, §6
- `erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-tlambda.md` mit den Skripten `antigravity-kurzverfahren-*.py` und `antigravity-empirie-*.py`
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` B.4, B.4.1 (FP3 bis FP5)
- `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md` §3, §5

Nicht öffnen: Dateien `pruefung-*.md`, `opus-gegenlesung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Tabelle der Kandidaten: Körper, m, r, Normalform, Fasern auf der Geraden (Ω/Y), Rang (AT), dim H_λ, t_λ, Brent geprüft.
- Skripte im Ordner, Rohausgaben im Bericht, Reproduktionskennung je Verfahren.
