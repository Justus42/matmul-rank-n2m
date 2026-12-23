Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Profil 14.7 über F₂ ausschließen oder auf einen benannten Rest bringen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Bei m = 14 bleiben für einen binären 69er die Profile 14.3 (θ ≥ 1), 14.7 und 14.8. Der straffe Zweig (14.1, 14.2, θ = 0 von 14.3) fällt nach Opus' Gegenlesung ohne E₁₁ und ohne die 55, 60 und 65 (`erkundung/char2-allgemein/opus-gegenlesung-typ-3000-4001.md`). Für 14.7 (n = 5, h* = 0, d = 1) liegen vor:
- Opus' Lage `erkundung/char2-allgemein/opus-m14-f2-lage.md`: f₁ ≤ 1 ohne die 65, Satz P′, f₂ ≤ 3;
- deine Gegenlesung `erkundung/char2-allgemein/chatgpt-gegenlesung-m14-lage.md`, insbesondere K1–K5;
- dein Bericht `erkundung/char2-allgemein/chatgpt-zweiter-rahmen-frobenius.md`: i′ ≤ max(0, b_Ω − 3), bedingte Kopplung bei farbunabhängigem H, Ziel B in §6;
- die Rangabschälung `erkundung/char2-allgemein/chatgpt-rangabschaelung-e11.md`.

Alle diese Texte sind ungeprüft, außer dort, wo `erkundung/stand.yml` eine Gegenlesung nennt.

## Ziel

Ein Ziel: Profil 14.7 ausschließen oder auf einen genau benannten Rest bringen. Den Weg wählst du. Naheliegende Ansätze:
- Ziel B (rank(B_t : t ∈ Ω) ≥ 12 + u + d_Ω + q) je Hilfstupel herleiten oder widerlegen;
- die Konstanz des ersten Transporterraums in diesem Zweig herleiten, damit §4 deines Frobenius-Berichts unbedingt greift;
- die Rangabschälung am gemeinsamen Fehlerkanal (n = 5, d = 1).

14.8 und 14.3 nur am Rand: Sag, ob dein Weg dort trägt, ohne ihn auszuführen.

**Abbruchregel:** Wenn nach drei Ansätzen kein Ausschluss steht, brich ab. Liefere dann den kleinsten Rest, den du sauber benennen kannst, und den nächsten Schritt.

## Lieferung

- Einen Bericht `chatgpt-14-7-ziel-b.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich) am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen. Übernommene Aussagen mit Datei und Abschnitt angeben.
- Ein ZIP mit allen Programmen und einem `run.sh`, das auch bei gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet und die Ausgaben gegen eine Referenzdatei vergleicht.
- Keine Statuswörter außer vermutet, behauptet, geprüft, widerlegt, aufgegeben. Nicht „bewiesen“ oder „gelöst“.
