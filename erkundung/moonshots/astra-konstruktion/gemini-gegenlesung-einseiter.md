Außerhalb der Stufen, kein Status.

# Gegenlesung des Einseiters durch Gemini (App)

Von Justus weitergegeben am 18.12.2026. Gemini kannte nur den Text des Einseiters, nicht die verlinkten Beweise.

---

Der Palomar-Einseiter ist ungewöhnlich straff, nüchtern und sauber geschnitten: Er trennt klar zwischen Hauptstory, separatem Eingang (B-044) und offener Abgrenzung und vermeidet jede überzogene Prioritäts- oder Praxisbehauptung. Auf die verlinkten Einzeldateien im Commit ca59059 konnte ich hier nicht direkt zugreifen; die folgende Prüfung stützt sich daher allein auf den Text des Einseiters selbst.
1. Nachgerechnete Kernpunkte (alle stimmig)
 * Astras Rate und endliche Interpolationsschwelle: Aus N_d = \binom{d+np-1}{np-1} folgt exakt \frac{N_{d+1}}{N_d} = \frac{d+np}{d+1} = 1 + \frac{np-1}{d+1}, also
   
   
   Für d \to \infty über unendlichen Körpern ergibt das über Fekete sofort L_K(n,p) \le n + p, und für d = q - 1 (bei Schwelle d + 1 \le q) exakt L_{\mathbb{F}_q}(n,p) \le n + p + \frac{p(np-1)}{q} – selbst noch am Rand q = 2 (d = 1).
 * \Theta_{n,p}(1/q)-Skalierung und Beispiel: Im Dreierbereich steht \frac{1}{8q-3} gegen \frac{p(np-1)}{q} (für q = 2 exakt 6 + 1/13), im Zweier-Vierer-Bereich \frac{4}{27q-1} gegen \frac{p(np-1)}{q}. Beide Seiten skalieren bei festen n, p sauber wie \Theta_{n,p}(1/q).
 * Substitutionstransfer und Gültigkeit für alle m \ge 1: Durch sukzessives Eliminieren von (n-3) bzw. (p-3) (oder (n-4)) Zeilen/Spalten überträgt sich der Zusatzterm ohne Verlust auf alle größeren (n,p). Auch das scharfe m \ge 1 in den Zeilen 2 und 3 erzeugt an den Kleinstformaten keinen Widerspruch: Selbst bei m = 1, 2, 3, 4 liefert 6m + 1 nur 7, 13, 19, 25, was überall unter den bekannten Werten liegt (R(\langle 3,3,1 \rangle) = 9, R(\langle 3,3,2 \rangle) = 15, R(\langle 3,3,3 \rangle) \ge 19, R(\langle 3,3,4 \rangle) \ge 25 aus B-044 + Subadditivität; analog bei \langle 4,2,m \rangle).
2. Fünf konkrete Schärfungen vor der Einreichung
 * Symmetrie in Zeile 4 und in der Abgrenzung: Während Zeilen 1–3 komplett symmetrisch in n und p formuliert sind, ist die Obergrenze n + p + p(np-1)/q asymmetrisch, und die Abgrenzung nennt nur (1,p) und (2,3) ohne (p,1) und (3,2). Per S_3-Symmetrie des Tensorrangs erhält man gratis die symmetrische (und bei p > n halbierte) Schranke
   
   
   und in der Abgrenzung schließt $\min(n,p) = 1$ mit $L = \max(n,p)$ sowie $\{\min(n,p),\max(n,p)\} = \{2,3\}$ (bzw. $(2,3)$ und $(3,2)$) die letzte formale Lücke.
 * „of order 1/q“ im Abstract eindeutig machen: Im englischen Abstract kann „is positive and of order 1/q as q grows“ von einem strengen Leser als bloßes O(1/q) missverstanden werden. Ein präzises „of exact order \Theta(1/q)“ (oder „bounded both above and below by positive multiples of 1/q“) macht sofort klar, dass ihr beide Richtungen der 1/q-Skalierung beweist.
 * Existenz des Grenzwerts kurz im Abstract absichern: Der erste Satz im Abstract spricht von „the limit of the ordinary tensor rank ... divided by m“, während Fekete erst unterhalb der Überschrift „Satztabelle“ erwähnt wird. Ein kurzer Einschub („which exists by subadditivity“) macht das Abstract in sich geschlossen.
 * Terminologie-Check zu „polynomial product rule“: Im englischen Abstract steht „combining the polynomial product rule with interpolation“. Im englischen Sprachgebrauch bezeichnet product rule fast immer die Leibniz-Regel (fg)' = f'g + fg. Falls Astras Konstruktion tatsächlich die Ableitungs-Produktregel nutzt, passt der Begriff exakt; falls es dagegen um Polynommultiplikation (oder die Bilinearität von Polynomprodukten) geht, sollte man den Ausdruck ersetzen, damit niemand auf eine falsche Fährte geschickt wird.
 * Schlanker Schnitt für den späteren Lean-Plan: Zwei kleine Architekturtipps für Claudes Abgleich:
   * Zeile 1 (oben) und Zeile 4 sind ein einziger Satz: Eine einzige endliche Aussage (∀ d, (Infinite K ∨ Fintype.card K ≥ d + 1) → R_K(n,p,N_d) ≤ n * N_d + p * N_{d+1}) deckt sowohl den unendlichen Grenzwert als auch die \mathbb{F}_q-Obergrenze gleichzeitig ab.
   * m ≥ 1 per Fekete statt Fallarbeit: Falls die Frobenius-Beweise in chatgpt-333-koerperabstand-frobenius.md und chatgpt-42m-koerperabstand-frobenius.md eigentlich nur für hinreichend große m formuliert sind, zieht Subadditivität (R_K(n,p,km) \le k R_K(n,p,m)) jede asymptotische Steigungsschranke L_{\mathbb{F}_q} \ge n + p + c in drei Zeilen ohne Kleinfälle auf ganz m \ge 1 hinunter.
Wenn du mir opus-gegenlesung-astra-konstruktion.md oder einen der beiden Frobenius-Beweise hier einfügst, prüfe ich gerne noch gezielt die Grenzfälle (d = q - 1 bei q = 2 sowie die kleinen m) direkt am Beweistext.
