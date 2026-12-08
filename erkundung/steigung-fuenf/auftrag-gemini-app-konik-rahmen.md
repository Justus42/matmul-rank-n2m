Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an die Gemini-App: Konik-Rahmen, in Teilschritten

Für den normalen Gemini-Chat, ohne Zugang zum Repo. Justus hängt `begleitdatei-konik-rahmen.md` als Datei an oder fügt sie ein. Jeder Schritt endet mit der Bitte um ein OK; erst dann folgt der nächste. Das Ergebnis legt der Begleitchat als `erkundung/steigung-fuenf/gemini-app-konik-rahmen.md` ab. Kostenlos im Abo.

## Schritt 1 (mit der Begleitdatei senden)

```
Im Anhang ist eine in sich geschlossene Begleitdatei zu einem offenen Problem der algebraischen Komplexitätstheorie: untere Schranken für den Tensorrang von ⟨3,2,m⟩, insbesondere der Fall Δ_A = 0 mit „exaktem Blockkern plus Konik-Rahmen“. Alles darin ist ungeprüfte Prosa.

Wir arbeiten in vier Schritten. Nach jedem Schritt hörst du auf und wartest auf mein OK.

Schritt 1: Fasse in höchstens 15 Zeilen zusammen, was ein Konik-Rahmen ist und was die Bedingungen (i), (ii), (iii) und (KR) bedeuten. Prüfe an einem einfachen Beispiel deiner Wahl, ob die Definitionen in §3 und §4 zusammenpassen; zum Beispiel ℓ = 0, wo W_y = 0 und X = K^{3×m} ist. Nenne jede Stelle, die dir unklar oder widersprüchlich erscheint. Noch keine Lösungsversuche.
```

## Schritt 2

```
OK. Schritt 2: Die Frage ist, welche Information in (iii) bzw. (KR) steckt, die keine Funktion der Summenräume ist, und wie sie zu einer mit m skalierenden Ungleichung wird. Ziel ist K₀ (ℓ ≤ m bei Δ_A = 0) oder schwächer ℓ ≤ (1+δ)m mit δ < 1/24.

Nenne bis zu drei Kandidaten für einen Mechanismus, je in fünf bis zehn Zeilen. Jeder soll
- eine Größe nennen, die (KR) über alle benutzten y-Punkte zusammen kontrolliert;
- sagen, warum er mit Hopcroft–Kerr-Verfahren (ℓ = m) verträglich ist;
- sagen, was er am Kern m = 24, ℓ = 25 aus §5 der Begleitdatei aussagt.
Wiederhole keinen Weg aus §5. Dann warte.
```

## Schritt 3

```
OK. Schritt 3: Arbeite den stärksten deiner Kandidaten aus, so weit es geht. Markiere jeden Schritt als „hergeleitet“, „übernommen“ oder „offen“. Hängt ein Schritt von der Charakteristik 2 oder von der Körpergröße |K| ab, sag es. Schließt der Weg nicht, nenne den genau fehlenden Satz und hör dort auf. Keine numerische Suche. Dann warte.
```

## Schritt 4

```
OK. Schritt 4: Schreibe das Ergebnis als eine Markdown-Datei.
- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Dann ein Urteil in drei Sätzen.
- Dann die Kandidaten aus Schritt 2, kurz.
- Dann die Ausarbeitung aus Schritt 3 mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“.
- Am Ende der genau fehlende Satz.
Verwende die Wörter „bewiesen“ und „gelöst“ nicht. Höchstens etwa sechs Seiten.
```
