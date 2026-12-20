Außerhalb der Stufen, ungeprüft, kein Status.

# Fester Fano-Zweig: Normalzeilen per Quotient statt Weglassen

OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [main, 2e52270](https://github.com/Justus42/matmul-rank-n2m/tree/2e52270f7abd1e366f8b49c5d040d103fd9d31e1/erkundung/moonshots/3213-fanokern). Grundlage: Opus-Punkt 6, Rand-25 §§1–3 und die reparierte 28er-Tabelle. Keine Repo-Änderung.

| Ergebnis | Belegart | Reichweite |
|---|---|---|
| Bei festen Außenprodukten und festem U* haben alle zulässigen Änderungen der Ausgaben einen gemeinsamen Scheibenraum D der Dimension δ−2 dim U*. | hergeleitet | Exakte Außenspaltung g=δ; alle Ausgaben, auch die Normalzeilen |
| **28/36: Die Außenausgaben sind eindeutig**, sobald die Außenprodukte und U bekannt sind. | hergeleitet | δ=g=10, dim U*=dim U=5 |
| Der Resttest modulo D schließt **alle Ausgabewahlen** an den drei alten Außenmodellen aus. | hergeleitet, nachgerechnet | Feste Außenprodukte und vorgegebenes U* der Modelle 37/4, 38/3, 38/4 |
| Eine Außengruppe mit festen Teilwerten und fester Normalüberlappung lässt sich mit 16 Kernberechnungen entscheiden. | hergeleitet; Kontrollläufe nachgerechnet | Partielle Brent-Daten auf U*; nicht der innere Ergänzungstest |
| Der 64er ist damit **nicht** ausgeschlossen. | Geltungsbereich | Die sieben Zahlenfälle werden nicht allein durch den Modelltest leer |

## 1. Der gemeinsame Raum aller Ausgabereparaturen (hergeleitet)

Sei P der lineare Spann der 26+δ äußeren Links-rechts-Produkte. In einem minimalen 64er sind sie unabhängig. Sei L_N der Raum der linken Eingaben mit ausschließlich Normalzeile und L_H der Raum mit ausschließlich den ersten beiden Zeilen. Setze B_* = F₂²⊗U*. Die zu erhaltenden Brent-Werte sind die Restriktionen auf

1. L_N × dem ganzen rechten Raum B;
2. L_H × B_*.

Auf beiden Schnitten verschwinden die inneren Produkte. Die normalen *Ausgaben* werden auf beiden Schnitten mitgeprüft, einschließlich der Tilgung zwischen Gruppen.

Die β der Außenterme spannen den 26-dimensionalen rechten Dualraum: Beide Basiseingaben in L_N lesen zusammen sämtliche rechten Koordinaten. Über F₂(T) ist die Auswertung einer generischen Normalzeile auf allen drei Außenfarben ungleich null. Daher hat die erste Restriktion von P Rang mindestens 26 (Rang bleibt bei Körpererweiterung gleich). Die inneren **Ausgabescheiben der Außenterme** verschwinden dort und spannen einen δ-dimensionalen Unterraum, denn g=δ. Somit ist dieser Scheibenraum genau der Kern D₀ der ersten Restriktion. Auf der zweiten Restriktion stimmen seine Erzeuger mit den beiden inneren Ausgabezeilen des echten Produkts auf U* überein. Diese haben zusammen Rang 2 dim U*: Jede der beiden Ausgabezeilen kann bei der Multiplikation unabhängig jede Richtung aus U* ausgeben. Also

`D = ker(P → Teilwerte 1 und 2),  dim D = δ − 2 dim U*.`

Jede Ausgabescheibe kann getrennt aus dem partiellen Brent-Tensor linear rekonstruiert werden. Ist sie lösbar, unterscheidet sie sich von jeder anderen Wahl um einen Vektor aus D. Für 28/36 ist D=0: Die Rekonstruktion hat entweder überhaupt keine Lösung oder eine einzige, einschließlich der 13 Normalzeilen. Keine Suche über Ausgabeparameter ist dort nötig.

Für die übernommenen sieben Zeilen ist der größte mögliche Freiheitsgrad pro Ausgabescheibe:

| δ | t | oberes Budget dim D |
|---:|---:|---:|
| 10 | 5 | 0 |
| 11 | 4 | 3 |
| 11 | 5 | 1 |
| 12 | 3 | 6 |
| 12 | 4 | 4 |
| 12 | 5 | 6 |
| 12 | 6 | 4 |

## 2. Der innere Ergänzungstest, gleichzeitig für alle Ausgabewahlen (hergeleitet)

Ein beliebiges äußeres Partialresultat liefert den Rest der vollen Brent-Identität. Restriktiere diesen Rest auf L_H und ein Komplement zu B_*. Die Scheiben des Rests sind nun im Quotienten des Links-rechts-Raums modulo D unabhängig von der Wahl des äußeren Partialresultats. Nenne ihren Spann S. Die genaue Frage für feste P und U* lautet: Kann S von höchstens r projizierten binären Rang-eins-Produkten überdeckt werden?

Das ist nicht bloß eine notwendige Bedingung, wenn man alle Ausgabekoeffizienten zu den festen Außenprodukten freigibt: Eine solche Überdeckung lässt sich zu echten inneren Produkten anheben. Wähle die inneren Rechtsfaktoren null auf B_* und die Linksfaktoren null auf L_N. Pro Ausgabe lässt sich der Quotientenrest aus den gewählten Produkten zusammensetzen. Die Differenz liegt in D und kann daher auf die Außenausgaben umgebucht werden. Die Teilwerte und die volle Brent-Identität bleiben dabei richtig. Ein positiver Test müsste dennoch mit der vollständigen Zerlegung ausgewiesen werden; ein negativer Test ist bereits endgültig für diese festen Außenprodukte und dieses U*.

**Scharfe Randzählung.** Wenn dim S=r, müssen projizierte Produkte *in* S bereits S erzeugen. Wenn dim S=r−1, der interne Rang-eins-Spann aber nur Dimension p<dim S hat, muss jeder erfolgreiche Versuch eine Nichtnull-Nebenklasse außerhalb S benutzen. Der gesamte Spann hat dann Dimension **r**, nicht r−1. Alle äußeren Produkte liegen in derselben Nichtnull-Nebenklasse; pro linker Maske geben sie höchstens eine zusätzliche Dimension, weil ihre Differenzen wieder projizierte Rang-eins-Produkte in S sind. Also braucht die gemeinsame Nebenklasse mindestens **r−p** verschiedene linke Masken. Der Prüfer schneidet deren lineare Nebenklassenbilder exakt.

**Nachgerechnet:**

| Modell (Außen, t) | r | dim D | dim S | dim interner Produktspann | Ausschluss |
|---|---:|---:|---:|---:|---|
| (37,4) | 27 | 3 | 26 | 18 | Keine gemeinsame Nichtnull-Nebenklasse für 9 Masken |
| (38,3) | 26 | 6 | 25 | 13 | Keine gemeinsame Nichtnull-Nebenklasse für 13 Masken |
| (38,4) | 26 | 4 | 26 | 18 | Der interne Produktspann ist zu klein |

Das ist stärker als der bisherige Ausschluss einer Ergänzung für die *konkreten* Ausgabekoeffizienten dieser Modelle. Es schließt weder andere Außenprodukte noch ein anderes U* aus.

## 3. Was man im 28/36-Zweig noch wirklich suchen muss (hergeleitet)

Schreibe Y=R₁⊕R₂⊕R₃, K_i=ker(p_i|_U). Die K_i summieren direkt. Fixiert man ihre Dimensionen k_i und die Dimensionen r_i der R_i, ist die Lage von U bis zu blockweisen Basiswechseln bestimmt: Schreibe U=K₁⊕K₂⊕K₃⊕L und identifiziere p_i(U) durch p_i mit U/K_i. Jede dieser Identifikationen erweitert sich zu einer Basiswahl in R_i. Damit kann die Suche mit den kanonischen drei Quotientenabbildungen starten, nicht mit beliebigen binären 5-Räumen in 13 Koordinaten.

Ferner G=H⊗U, und G_i enthält H⊗K_i. Nach Abzug von H⊗(⊕K_i) bleibt höchstens ein **sechsdimensionaler** Raum (Σk_i≥2). Seine drei Teilräume sind direkt. Die Rückhebungen in die H⊗K_j der anderen Farben bleiben als Graphparameter erhalten; sie dürfen nicht stillschweigend null gesetzt werden. Der ganzzahlige Vorfilter liefert 48 Breiten-/Kernprofile und 220 Breiten-/Kern-/Ausgabeprofile bis auf Farbpermutation; das sind keine 220 fertig realisierten Fälle.

### Exakter Gruppenfilter, sobald die Normalteilwerte feststehen

Für eine Farbe i sei E_i hier der von den getesteten Eingaben tatsächlich erreichte **Eingaberaum in Y_i** (nicht der Reparaturraum D oben). Die Ausgaben dieser Gruppe spannen im Gleichheitsfall einen Raum W_i der Dimension d_i+g_i; er enthält die reine Normalebene Y_i, und seine Projektion auf die inneren Zeilen ist G_i. Betrachte die bekannte partielle Gruppenevaluation auf E_i, mit vier inneren linken Koeffizienten und einer normalisierten Normalvariablen. Sei Q_i ihr outputdualer Scheibenraum.

Dann ist die Gruppe in genau d_i+g_i Produkten mit der vorgegebenen Normalfarbe realisierbar **genau dann**, wenn Q_i von Rang-eins-Scheiben mit Normalanteil 1 im Linksfaktor aufgespannt wird (vorausgesetzt E_i≠0). Notwendig ist dies, weil die Ausgabevektoren der Gruppe eine Basis sind. Für die Rückrichtung wähle eine solche Basis von Q_i und hebe sie nach W_i^* an. Die Rechtsform in der vollen Gruppe ist jeweils die Einschränkung auf die reine Normalebene Y_i. Auf E_i stimmt sie wegen der normalisierten Normalvariablen automatisch. Ergänze die angehobene Basis durch Kernvektoren der Restriktion. Zu jedem Kernvektor darf man denselben angehobenen Nichtnull-Basisvektor addieren: Dadurch wird er zu einem weiteren zulässigen Faktor, ohne den Spann oder die Unabhängigkeit zu ändern. Dualisieren liefert die Ausgabevektoren. Es gibt nur 16 normalisierte linke Binärmasken; für jede genügt ein Kernschnitt.

Der Filter setzt die **gekoppelten Normalteilwerte** voraus. Ihre Summe muss für alle getesteten A und rechten Eingaben die volle richtige Normalzeile liefern. Er ersetzt diese Kopplung nicht. Im alten vollständigen Dreispalten-Gegenmodell erhält man für Gruppe 1 den vollen Produktspann 3/3; setzt man nur deren Normalbeiträge für linke H-Eingaben künstlich auf null, ergibt sich 2/3. Das ist eine explizite Kontrolle, dass der Filter den Fehler der Rand-25-Fassung nicht wiederholt.

## 4. Grenze und nächster sinnvoller Schritt

Weiter offen ist insbesondere, **welche Außenprodukträume P** den kanonischen 28/36-Typ tatsächlich realisieren. Man kann nun zuerst die drei Gruppen und ihre gekoppelten Teilwerte erzeugen, die Normalzeilen mittels des linearen Systems entscheiden und jeden überlebenden Produktraum sofort mit dem inneren Test modulo D prüfen. Das braucht bei δ=10 keine zusätzliche Suche über die Außenausgaben.

Als eng begrenzter Konstruktionstest wurden fünf dreispaltige Außenbausteine zusammengelegt und in je einem R_i Schnitte mit Normalen- und Komplementmasken vom Gewicht höchstens zwei ausprobiert. Selbst bei anschließender beliebiger Neubasierung jeder festen projizierten Gruppe bestand unter 32.670 ersten Schnitten keiner den Gleichheitstest bereits bei Breite 14. Das ist **kein** Ausschluss des 28/36-Zweigs und auch kein Ausschluss dichterer Schnitte.

Der ZIP-Anhang enthält den unveränderten Eingangsprüfer, die neuen Programme, Ausgaben und Reproduktionsbefehle.
