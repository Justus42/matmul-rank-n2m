Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Bildraumtest mit zwei freien Richtungen am straffen Profil bei m = 20

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Schreibe deine Ergebnisdatei selbst ins Repo und öffne einen eigenen Pull Request gegen `main`. Ändere nur Dateien unter deinem Zielpfad.

## Lage

Opus' Landkarte `erkundung/char2-allgemein/opus-werkzeug-transfer.md` §3.1 (Pilot 1, nachgerechnet) gibt für ⟨3,2,20⟩ über F₂ folgenden Stand:
- Bei Rang 98 lässt die Profilarithmetik genau zwei Profile (g, d, e, h*, n) übrig: das straffe (0, 0, 0, 4, 6) und das Randprofil (0, 1, 0, 1, 7).
- Untere Schranke nach Formel (B) ist 98, obere 99.
- Fallen beide Profile, folgt R₂(20) ≥ 99.

Der Bildraumtest aus `chatgpt-m19-f2-kopplungspreis-abschluss.md` (gegengelesen von Opus, #1985) schließt bei m = 19 das straffe Profil, weil dort dim S = 6n gilt und genau eine Richtung τ frei ist. Bei m = 20 ist dim S = 38 = 6n + 2. Es gibt also zwei freie τ und |Ω| = 22, und der Test überträgt sich nicht wörtlich.

## Ziel

Ein Ziel: **Verallgemeinere den m19-Bildraumtest auf zwei freie Richtungen und entscheide damit das straffe Profil (0, 0, 0, 4, 6) bei m = 20.** Das Randprofil gehört nicht dazu.

- Lies zuerst den m19-Bericht und Opus' Gegenlesung dazu und benenne, wo genau „ein freies τ“ benutzt wird.
- Formuliere die Fassung mit zwei freien τ, leite sie her und rechne sie am straffen Profil vollständig.
- Gelingt der Ausschluss nicht, nenne die Bruchstelle mit einem kleinen Gegenmodell.

Eingänge: der m19-Bericht mit Gegenlesung, `chatgpt-f2-kopplungspreis-44-9.md` mit Gegenlesung, Opus' Landkarte §§2–3 und deren Prüfer `opus-werkzeug-transfer/profile.py`. R₂(20) ist kein Eingang.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf. Rechenblöcke höchstens 30 Minuten.

## Lieferung

- Bericht `erkundung/char2-allgemein/antigravity-m20-bildraum.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Ergebnistafel.
- Programme und Referenzen in `erkundung/char2-allgemein/antigravity-m20-bildraum/`:
  - POSIX-`run.sh`, Rückgabecode 0;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung und der m19-Fall als Positivtest.
- Pull Request gegen `main`. Der Titel beginnt mit `antigravity-m20-bildraum`. Titel und Commit-Betreff nennen keine Zählerstände, Statuswörter oder Urteile.
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
