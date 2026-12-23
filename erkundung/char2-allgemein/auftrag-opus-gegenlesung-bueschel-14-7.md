Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5, Effort high): Gegenlesung der beiden Büschelberichte zu 14.7

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen außer deiner Zieldatei. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

Zwei Berichte von Dot, mit Prüfern in den Ordnern daneben:
- `erkundung/char2-allgemein/chatgpt-bueschel-14-7.md` (im Folgenden B);
- `erkundung/char2-allgemein/chatgpt-bueschel-r2.md` (im Folgenden R).

Behauptet ist: Das Profil 14.7 von ⟨3,2,14⟩ über F₂ fällt ganz. R1a, R1b und R1c fallen nach B, R2 nach B (Rang zwei) und R (Rang drei). Eingänge sind die Restliste aus `chatgpt-14-7-ziel-b.md` mit deiner Gegenlesung `opus-gegenlesung-frobenius-ziel-b.md` (#1973) und die Architektur (#1994).

Die Prüfer hat der Begleitchat nachlaufen lassen; die Ausgaben sind gleich. Zu prüfen sind die Herleitungen.

## Prüfpunkte

1. **B §1.1–1.2:** der Spezialfarbensatz (an jeder nichtbinären inneren Farbe g_v = 0, n_v = 5, k_H = 14) und die Punktkapazitäten bei der Spezialisierung.
2. **B §2:** der rohe Relationslift (Satz B) mit der Normalendecodierung (2.2), die Folgerung für u = 1 und der Gradpreis für R2 (§2.3).
3. **B §3:** der Rang-zwei-Fall. Sind die Tensorprojektionen in den Produktraumtests zulässig, und ist die F₄-Spezialisierung in §3.2 sauber begründet (Rang bleibt bei Spezialisierung)?
4. **B §4:** der Rang-drei-Fall für u = 1, besonders der Endpunktpreis §4.2 und der Paarpreis ≤ 24 in §4.4.
5. **R §§1–2:** der alternierende Kern S_alt, die Schranke (1), der Schluss (2)–(3) auf Relationen vom Rang ≤ 2 und der Fall h = 6 mit dem Quotiententest.
6. **R §§3–5:** der Fall h = 7, besonders die erweiterte Normalendecodierung (9) und dim V_a ≤ 1.

Die Prüfer laufen lassen.

**Abbruchregel:** höchstens acht Rechenblöcke, je höchstens 30 Minuten. Trägt ein Schritt nicht, benenne die Lücke genau und sage, welche Restzeilen dann wieder offen sind.

## Lieferung

Ein Bericht `erkundung/char2-allgemein/opus-gegenlesung-bueschel-14-7.md` in zwei Teilen:
- **Teil 1, Urteil:** zuerst und vollständig, je Prüfpunkt trägt / trägt mit Korrektur / trägt nicht, dazu ein Gesamturteil zu 14.7. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- **Teil 2, „Was sich ergibt“:** höchstens drei vermutete Punkte. Nenne dort auch, ob sich die Werkzeuge (Relationslift, Spezialfarbe, alternierender Kern) für 14.3, 14.8 oder die C₁₂-Reste eignen.

Programme und Ausgaben in einen Ordner daneben, mit `run.sh`. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `opus-gegenlesung-bueschel-14-7`.
