Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H3a, deine Sätze A und B bei einem Budgetüberschuss von zwei

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- Deine Sätze A und B aus `erkundung/char2-allgemein/chatgpt-14-3-acht.md` hat Opus gegengelesen (`opus-gegenlesung-dot-143.md`): Sie tragen, mit einer Präzisierung zu (A0) und s_c = 0.
- Opus hat sie in `opus-14-3-normalen.md` auf die übrigen Zweige von 14.3 angewandt.
  - **Damit fallen:** H2 (b) in allen Aufteilungen, H3b in allen billigen Lagen und die Paketkollision vom Rang zwei.
  - **Offen bleiben:** H3a mit kollinearer oder voller Paketkollision (§6), H4 (§7), H5 (§8) und H6 (§9).
- Bei H3a fehlt nach §6 genau Voraussetzung (2):
  - Bekannt ist nur Σκ ≥ 2. Für die Direktheit nach Satz A bräuchte man Σκ = 4.
  - Die Schranken summieren sich zu Σu = 26 statt 24; es fehlen also zwei Dimensionen.
  - Bei voller Kollision ist zudem s_{c₀} ≥ 1.
  - Opus' drei Ansätze dort trugen nicht.

## Ziel

Ein Ziel: **Entscheide H3a (κ_out ≥ 10 oder ε = 1, kollinear und voll).** Opus' Aufstellung hält zwei Wege offen:
- **Verschärfung:** Zeige, dass die zwei fehlenden Dimensionen in D_c ∩ (A ⊗ K) außerhalb der Paketkollision liegen müssen. Dann ist Σκ = 4, und Satz A greift.
- **Ein Punktpreis mit Überschuss:** Satz B gilt mit einem Defekt bis zu zwei in der Direktheit. Folgt O ≤ 16 < 17 auch bei Σu = 26? Opus §2.2 gibt die Variante O ≤ 2 min_c(u_c + s_c).

Du kannst auch einen ganz anderen Weg wählen.

- Für jeden Fall (kollinear, voll) gibt es ein Ergebnis: ausgeschlossen oder offen, mit der genauen Stelle.
- Eingänge: (IH_14), die Berichte zu 14.3 (kappa, theta-zwei, h3, acht, normalen) und deine Sätze. R₂(14) ist kein Eingang.
- Bleibt Zeit, ordne ein, ob derselbe Weg bei H4 mit h = 4 trägt. Dort fehlt Σκ = 5.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-14-3-ueberschuss.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
