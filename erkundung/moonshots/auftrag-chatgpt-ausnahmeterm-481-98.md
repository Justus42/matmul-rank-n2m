Außerhalb der Stufen, kein Status.

# Auftrag an ChatGPT (Dot): ein Kernterm neuen Typs für 481 Produkte auf 98 Spalten

**Repo:** github.com/Justus42/matmul-rank-n2m (öffentlich), Stand `main`. Liefere das Ergebnis als **.md-Bericht (Datei)** mit Programmen im Anhang. Keine Repo-Änderung.

**Lies:** `erkundung/moonshots/openrouter/astra-32m-dichte-netze.md` (Astra, vor allem §§1–5 und §8), deine Berichte `erkundung/moonshots/chatgpt-486er-produktraum.md` und `erkundung/moonshots/chatgpt-486er-aussenraum.md` sowie `lean/YangBounds/KernsatzEnd.lean` (F108).

**Hintergrund.** Astra zeigt: Kerne aus Dreiecksatomen mit gewöhnlichen Umleitungen (zwei alte Sterne und ein zusätzlicher Stern pro Term) erfüllen 11r ≥ 54m. Der 486er ist der Gleichheitsfall. Für (m, r) = (98, 481), also Steigung 4,908 < 54/11, fehlt nach §8.3–8.4 genau ein Kernterm Kapazität. Die Zielwerte bei σ = h = b = 0 sind: T = 18, n = 107, j = 187, d = 26, 54 reine Terme und 53 übrige Terme, darunter mindestens einer eines neuen Inzidenztyps (B ≥ 1). Die Gegenlesung von Astras Schranke läuft parallel bei Opus. Du prüfst sie nicht.

**Ein Ziel.** Entscheide für die naheliegenden Ausnahme-Typen, ob **ein** solcher Term die fehlende Kapazität liefern kann:
- (a) ein Term mit einem alten und zwei zusätzlichen Sternen;
- (b) ein Term mit drei zusätzlichen Sternen;
- (c) was dir beim Rechnen als natürlicher dritter Typ auffällt.

Konkret: Lässt sich ausgehend vom F108-Gerüst (18 Atome, Neun-Punkte-Netz) ein Kern mit diesen Zielwerten bauen, der die Spannbedingung (3) erfüllt und dessen Normalenoperator vollen Rang 2n hat? Liefere entweder einen Kandidaten mit expliziten Daten und den Rangtests aus Astras §3 und §5, im besten Fall vervollständigt und mit Brent-Prüfung, oder einen Grund, warum jeder der Typen (a) bis (c) die Kapazität nicht liefern kann, ohne lokale Relationen (b) oder Überschuss (σ, h) zu kosten.

**Abbruch.** Wenn ein Kandidat alle linearen Tests besteht: sofort melden, mit Daten. Oder wenn (a) und (b) mit Begründung ausgeschlossen sind. Höchstens etwa zwei Stunden Rechenzeit. Rechne nicht nach, was Opus gegenliest.

**Form.** Kurztabelle oben (Aussage, Belegart, fehlender Schritt), Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Keine Statuswörter.
