Außerhalb der Stufen, kein Status.

# Auftrag an ChatGPT (Dot): Spaltenschnitte des 486ers über allgemeinen Körpern und bei m = 97, 96

**Repo:** github.com/Justus42/matmul-rank-n2m (öffentlich), Stand `main`. Liefere das Ergebnis als **.md-Bericht (Datei)**, mit Programmen im Anhang und Zertifikaten als JSON. Keine Repo-Änderung.

**Lies:** deinen Bericht `erkundung/moonshots/chatgpt-486er-schnitt-482-98.md` (mit Nachrechnung des Begleitchats), `erkundung/moonshots/chatgpt-486er-produktraum.md` (Funktion `assemble`) und `lean/YangBounds/KernsatzEnd.lean` (F108).

**Hintergrund.** Dein 482er für ⟨3,2,98⟩ ist über F₃ nachgerechnet. Registriert ist bei m = 98 die Schranke 483 (B-043, über jedem Körper mit einem Element außer 0 und 1). Der 486er selbst gilt über all diesen Körpern.

**Ein Ziel.**
1. **Allgemeiner Körper:** Funktioniert der Schnitt (eine Spalte streichen, zwei Produktrelationen zusammenlegen) mit allgemeinen Parametern (b, t) des 486ers? Teste über mehreren Primkörpern (etwa 5, 7, 1009, 65521) mit generischen (b, t). Liegen die beiden Relationen dort auch vor, und welche Bedingungen an (b, t) brauchen sie? Ziel ist ein 482er über jedem Körper mit mindestens drei Elementen oder eine klare Liste der Ausnahmen. Ein Zertifikat über einem Funktionenkörper oder in Abhängigkeit von (b, t) wäre ideal.
2. **Nur wenn 1 klappt:** Mehrspaltige Schnitte für m = 97 und 96. Der bisher beste Wert aus registrierten Bausteinen ist 478 bei m = 97 (13 + 25 + 25 + 25 + neunmal 1) und 5m − ⌊2m/25⌋ = 474 bei m = 96. Kommt ein Schnitt darunter? Vollständige Suche nicht nötig, die besten Kandidaten reichen.

**Abbruch.** Nach Teil 1, wenn der Schnitt nur über F₃ funktioniert. Dann genügt die Begründung. Höchstens etwa zwei Stunden Rechenzeit.

**Form.** Kurztabelle oben (Aussage, Belegart, fehlender Schritt), Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Jede Zerlegung mit vollständiger Brent-Prüfung. Keine Statuswörter.
