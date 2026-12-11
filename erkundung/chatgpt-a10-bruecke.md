Außerhalb der Stufen, ungeprüft, kein Status.

# ChatGPT: Charakteristikabhängigkeit der Brücke (38), A₁₀ bei 2 ≠ 0

**übernommen (Quelle)** — Antwort von ChatGPT im Abo auf `erkundung/auftrag-chatgpt-a10-bruecke.md` vom 11.12.2026. Justus hat sie in den Begleitchat kopiert; sie ist unverändert. Beim Kopieren sind Formelstellen verloren gegangen. Utm-Anhänge in Links wurden entfernt.

---

49s nachgedacht

### A₁₀ bei 2 ≠ 0 — Charakteristikabhängigkeit der Brücke (38)

Lesestand: [`bc51de250437715c87f46343ae77107e3b01579d`](https://github.com/Justus42/matmul-rank-n2m/commit/bc51de250437715c87f46343ae77107e3b01579d), Zweig `main`.

hergeleitet (Prosa) — Die Projektionsmethode hinter (38) ist charakteristikfrei, die für den gewünschten Abstieg entscheidende Schranke 44 dagegen nicht.

Die erste entscheidende Stelle liegt in §7.1 von `chatgpt-a-familie-9-11.md`: Dort wird die Dimension des H-Produktblocks eingesetzt. Bei gilt jedoch . Damit liefert dieselbe Brücke lediglich

R_F(\\langle3,2,9\\rangle)\\le 45+\\delta_H.

Die vorhandene Untergrenze 45 erzwingt somit nicht .

Dieser Unterschied wird in der Quelldatei unmittelbar nach (38), in Zeile 491, bereits ausdrücklich benannt.

### 1\. Zeilenweise Prüfung

Im Folgenden bezeichnet AF die Datei [`chatgpt-a-familie-9-11.md`](https://github.com/Justus42/matmul-rank-n2m/blob/bc51de250437715c87f46343ae77107e3b01579d/erkundung/char2-allgemein/chatgpt-a-familie-9-11.md).

hergeleitet (Prosa)

| Stelle                  | Verwendete Eigenschaft                                                 | Gilt bei 2 ≠ 0? | Ersatz                                      |
| ----------------------- | ---------------------------------------------------------------------- | --------------- | ------------------------------------------- |
| AF §3.1, (18)–(20)      | Existenz der gemeinsamen Operatoren                                    | Ja              | Unverändert, mit den angegebenen Vorzeichen |
| AF Z. 455               | Restriktion der rechten Eingabekoordinaten und Projektion der Ausgaben | Ja              | Unverändert                                 |
| AF (35)                 | Definition des Mischrangs als Rang auf dem Projektionskern             | Ja              | Unverändert                                 |
| AF (36)                 | Rangzerlegung der projizierten Störzeilen                              | Ja              | Unverändert                                 |
| AF (37)                 | Auswahl einer Basis aus Rang-eins-Produktzeilen                        | Ja              | Unverändert                                 |
| AF Z. 480, erster Satz  |                                                                        | Ja              | Unverändert                                 |
| AF Z. 480, zweiter Satz | , reine H-Quadrik                                                      | Nein            | ; der reine H-Kern verschwindet             |
| AF (38)                 | Rangobergrenze                                                         | Nein            | , wie in Z. 491 angegeben                   |

### 2\. Wo die Frobeniusrelation tatsächlich eingeht

übernommen (Quelle) — AF §0, Zeile 43, unterscheidet ausdrücklich:

* Bei ist .

* Bei ist stets .

Im ersten Zweig mit ist der reine quadratische H-Kern eindimensional und besitzt die Frobenius-Normalform

R_0=(X_0^2,X_1^2,X_2^2).

AF §2.2, Zeile 188, gewinnt daraus die Beziehung

h_\\omega=\\lambda_\\omega n_\\omega^{\[2\]}.

hergeleitet (Prosa) — Weder diese Beziehung noch das eintragsweise Quadrieren werden in der unmittelbaren Herleitung von (35)–(37) benötigt. Ihr Einfluss auf (38) ist vorgelagert: Die reine quadratische Relation stellt genau den Dimensionsverlust bereit, der das restringierte Verfahren unter die Ranggrenze 45 bringt.

Bei fehlt dieser Dimensionsverlust. Die beiden gemischten Relationen von A₁₀ ersetzen ihn nicht, da sie den Ergänzungskanal einbeziehen.

Dies wird unabhängig davon in [`chatgpt-a10-ungerade.md`, §1, Z. 36–46](https://github.com/Justus42/matmul-rank-n2m/blob/bc51de250437715c87f46343ae77107e3b01579d/erkundung/char2-allgemein/chatgpt-a10-ungerade.md#L36-L46) ausdrücklich festgehalten.

### 3\. Konsequenz für Fables Richtung 2

hergeleitet (Prosa) — Für A₁₀ bei bleibt der reine Ergänzungskern eindimensional. Die gewünschte positive Mischrangschranke folgt aus der Restriktion nicht.

Insbesondere ist die Annahme mit der bekannten Ranguntergrenze für vereinbar. Der in Fables Forschungsrichtung vorgeschlagene Hebel kann daher nicht als Eingang für Q11 verwendet werden.

offen — Ein anderweitiger struktureller Zwang zu .

### 4\. Abbruchregel

Die erste nicht übertragbare Stelle ist AF §7.1, Zeile 480: der Einsatz von .

Damit greift die Abbruchregel des Auftrags. Teilfrage 2 wird nicht begonnen. Keine Enumeration, keine Rechnung, kein Lean, keine Repo-Änderung. Die vorgelagerte Kernschranke wurde aus der vorgeschriebenen Lesebasis übernommen, nicht erneut bewiesen.
