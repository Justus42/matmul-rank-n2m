Außerhalb der Stufen, ungeprüft, kein Status.

# Schlussdurchsicht des Einreichungsstands (Stufe 17), Leser: GPT 6.2 Sol

Du bist ein kritischer, unabhängiger Leser. Du bekommst kein erwünschtes Ergebnis. Antworte auf Deutsch.

## Lage

Ein Eintrag für das Register Palomar ist vorbereitet. Er enthält fünf Lean-Aussagen über den Tensorrang rechteckiger Matrixmultiplikation. Drei Red-Team-Leser (Gemini 4 Neon, Claude Fable, GPT 6.3 Astra) haben einen früheren Stand gelesen. Die Funde wurden beantwortet und, wo nötig, korrigiert; die Antwort auf jeden Fund steht in `erkundung/stufe17/redteam/antworten.md`. Danach liefen Lean build, Comparator und Second run auf dem korrigierten Stand erneut; ihre Nummern stehen im Nachtrag am Ende von `lean/prosa/s17_06_schlusslauf.md`.

Lesestand: Zweig `schlussdurchsicht17-lesestand`. Er ist der Kopf von `stufe17` (Commit 5bb261c481397a5fd92e1bb641ac02229997cfce, der Einreichungsstand) plus Teil I des öffentlichen Eintragstexts (`eintragstext-oeffentlich.md`, Fassung 4) und die drei Red-Team-Lesungen samt Antworten, alle unverändert von `main` kopiert. Nach den Red-Team-Korrekturen wurden Titel und Abstract (in der YAML und im Eintragstext) sprachlich überarbeitet; siehe den Absatz LANGUAGE CHECK am Ende von `review.notes` der YAML.

## Fragen

1. **Erledigung:** Ist jeder Fund aus den drei Red-Team-Lesungen so erledigt, wie `antworten.md` sagt? Prüfe es an den Dateien selbst (YAML, OVERVIEW, Eintragstext, Lean), nicht nur an der Antwort. Nenne jeden Fund, der nicht oder nur teilweise erledigt ist.
2. **Neue Widersprüche:** Widersprechen sich YAML, `OVERVIEW.md`, der Eintragstext, der Schlusslauf-Bericht und die Lean-Aussagen irgendwo? Besonders: Wortlaut und Bereich der fünf Aussagen, Körperbedingungen, Laufnummern und Commits, Zuordnung der Beiträge zu Modellen.
3. **Übertreibung:** Behauptet ein Text mehr, als die Lean-Aussagen, die Läufe oder die Literaturwache tragen? Besonders die Neuheitsaussagen und die Aussage zur menschlichen Beteiligung.
4. **Einreichungsbedingung:** Die YAML sagt, der Einreichungsstand unterscheide sich von db7b16e nur in der YAML, `OVERVIEW.md` und Berichten unter `lean/prosa/`. Passt alles in den Texten zu einem Einreichungscommit auf diesem Kopf?

Prüfe keine Beweise neu. Der Lean-Kern und Palomars eigene Prüfung tragen die Beweise.

## Form

- Zuerst ein Urteil in einem Satz: „keine Einwände“ oder „Einwände“.
- Dann eine Tabelle: Nr., Fundstelle (Datei, Abschnitt), Art (unerledigt, Widerspruch, Übertreibung, Kleinigkeit), Befund, Vorschlag.
- Unterscheide blockierend (vor der Einreichung zu beheben) und nicht blockierend.
- Kein Statuswort (geprüft, bewiesen o. ä.) für eigene Urteile.
