Außerhalb der Stufen, ungeprüft, kein Status.

# Vorschlag von Dot: Satz B2 für ⟨4,2,5⟩ ohne Tangentialräume (15.12.2026)

Weitergegeben von Justus im Begleitchat. Bezug: `erkundung/chatgpt-425-geschlossene-beweisfassung.md` §7.2, Schritt B2 (Transversalität und Gradargument über dem algebraischen Abschluss). B2 ist der Engpass für eine Lean-Fassung von R(⟨4,2,5⟩) ≥ 32 (Landkarte, Strang 6).

**übernommen (Dot):** B1 liefert auf der generischen Geraden nicht nur genau einen Rangabfallpunkt, sondern eine einfache Nullstelle. Die feste Zweiebene gibt 29 Pivots. Von den zwei danach übrigen Spalten verschwindet eine identisch; die andere ist ein fester Vektor mal einem linearen Polynom. Damit erzeugen die 30er-Minoren auf der Geraden genau dieses lineare Polynom, auch in Charakteristik 2. Der homogene ggT der Minoren behält auf der generischen Geraden seinen Grad und ist deshalb linear. Das liefert die gesuchte Ebene ohne Tangentialräume oder Transversalität.

**Zu prüfen (Dot):** (1) Erzeugt der Zeilenwechsel auf jedem Koordinatenchart dasselbe Minorenideal? (2) Bleibt der ggT bei der generischen Substitution bis auf Einheiten erhalten? Tragen beide, ist B2 ein isolierter algebraischer Lean-Auftrag.

**Einordnung des Begleitchats:** Nicht nachgerechnet. Der Vorschlag ersetzt den Teil von B2, der algebraische Geometrie über dem algebraischen Abschluss braucht (glatte Punkte, Tangentialebenen, Schnittmultiplizität), durch Polynomalgebra (Minoren, ggT, Grad). Das passt zu Lean deutlich besser. Auftrag zur Gegenlesung: `erkundung/auftrag-opus-gegenlesung-425-b2-minoren.md`.
