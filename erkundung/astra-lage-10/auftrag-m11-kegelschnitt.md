Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Rechnerkontrollen zu rk ρ bei m = 11

Modell: Opus, Aufwand hoch. Einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Rückfragen an Justus. Keine Subagenten, keine Fremdmodelle, keine neuen Beweise.

## Lies

- `CLAUDE.md`
- `erkundung/astra-lage-10/openrouter/astra-m11-rho.md` (Kegelschnitt-Schranke, Abbildung J_{c,d}, Relation (1))
- `erkundung/fable-m11/fable-m11-rho-antwort.md` (Instanz mit (u, dim D_inv, rk ρ) = (3, 12, 3), kleinste offene Teilaussage)
- `erkundung/fable-m11/pruefung-instanz.py`
- `erkundung/steigung-150-31/quadratisch/claudecode-m11-dinv.py` und `claudecode-m11-dinv.md` (Funktionen für D_inv, ρ, zulässige Lagen)

## Kontrollen

1. **Kegelschnitt bei Fables Instanz.** Liegen die zwölf projektiven Normalen der Instanz auf einem glatten Kegelschnitt? Falls ja, ist Astras Schranke dort scharf. Falls nein, ist die Instanz ein Beispiel außerhalb der Kegelschnittlage mit rk ρ = 3.
2. **Positivkontrolle.** Baue eine zulässige Lage mit Normalen auf einem glatten Kegelschnitt (Astras Beispiel x₀ + aₓ x₁ + aₓ² x₂ = 0) und bestätige dim D_inv ≥ 12 mit den vorhandenen Funktionen. Scheitert das, nicht weiter rechnen, sondern berichten.
3. **Rang von J_{c,d} außerhalb der Kegelschnittlage.** J_{c,d} : U³ → E, (a, b, h) ↦ n_d² a − n_c n_d b + n_c² h. Für zufällige zulässige Lagen mit u = 3 (Normalen auf keinem Kegelschnitt): Rang von J_{c,d} für zufällige und für alle Paare (c, d) aus einem endlichen Raster; dazu rk ρ zum Vergleich. Gesucht sind Lagen, in denen J_{c,d} Rang ≤ 8 hat (Kandidaten für rk ρ ≤ 2).
4. **Kleinste offene Teilaussage.** Wiederhole 3 für die Fassung mit sechs Stellen, dim V = 4 und u = 1 aus Fables Antwort, falls die vorhandenen Funktionen sie abdecken. Sonst: kurz beschreiben, was fehlt.

Rechne über ℚ (exakt) und über GF(p) für ein mittleres p sowie über GF(2^k), damit Charakteristik 2 mit abgedeckt ist. Ränge exakt, nicht in Gleitkomma.

## Grenzen

Höchstens zwei Blöcke zu je 30 Minuten. Abbruch nach fehlgeschlagener Positivkontrolle. Findet sich eine Lage mit rk ρ ≤ 2: stoppen, Daten ablegen, mit einem zweiten, unabhängig geschriebenen Rangprogramm nachrechnen.

## Lieferung

- Bericht `erkundung/astra-lage-10/m11-kontrollen.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Absätze mit den Marken „hergeleitet (Prosa)“, „übernommen (Quelle)“ oder „offen“): Ergebnis je Kontrolle, Zahl der Lagen je Körper, Häufigkeit der Ränge von J_{c,d} und ρ, Laufzeit.
- Skript unter `erkundung/astra-lage-10/m11-kontrollen.py` (Englisch).
- Ein Zweig, ein Pull Request an `main`. Titel gleich Commit-Betreff, ohne Ziffern, Zahlwörter und Urteil. Nicht ändern: `PROTOKOLL.md`, `CLAUDE.md`, `LOG.md`, `STATUS.md`, `README.md`, `lean/`, `ergebnisse/`, `lit/`.
