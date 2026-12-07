Außerhalb der Stufen, ungeprüft, kein Status.

# Erkundungsauftrag an ChatGPT: ein Kompressionssatz für ⟨3,2,m⟩

Ergebnis als neue Datei `chatgpt-kompression.md`; Justus legt sie unter `erkundung/` ab. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Du darfst im Netz nach Literatur suchen. Nenne jede Quelle mit Fundstelle und trenne Gelesenes von Erinnertem.

## Lage

**übernommen (Quelle)** — Ziel des Projekts ist R(⟨3,2,m⟩) = 5m. Das ist die Hopcroft–Kerr-Aussage, und Steigung 5 ist ihr gleichwertig (Wegekarte `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §4.2). Stand der unteren Schranken im Projekt:
- **über jedem Körper:** 402/83 als Lean-Satz, 1647/340 in Arbeit;
- **LP-Grenze der jetzigen Substitutionszeilen:** 591/122 über jedem Körper, 606/125 bei 2 ≠ 0.
Alle laufenden Linien bewegen die Steigung nur in der dritten oder vierten Nachkommastelle. Die Wegekarte nennt nur zwei Wege mit theoretischer Reichweite bis 5. Einer davon ist ein Kompressions- oder Induktionssatz (§6.4, §6.6 Weg 4). Er ist bisher nicht ernsthaft verfolgt worden.

**übernommen (Quelle)** — Ziel nach Wegekarte §6.4: Zu jedem hypothetischen minimalen Gegenverfahren der Breite m ≥ m₀ gibt es
- ein k mit 1 ≤ k ≤ m − 3,
- eine Basisänderung im gemeinsamen Spaltenraum,
- und eine Einschränkung auf m − k Spalten, bei der mindestens 5k Summanden verschwinden.
Dann folgt r ≥ 5k + R(m − k), ein Widerspruch zur Minimalität. Bekannte Hindernisse:
- Die 9→8-Substitution in der A₉-Normalform ist redundant (§6.4). Eine beliebige Spalte zu löschen genügt nicht.
- B-036 und B-037 liefern nur feste additive Gewinne, keine Rate.
- Die Grenzrang-Barriere (§3): R̲(⟨3,2,m⟩) ≤ 14m/3 + O(1). Ein Argument, das nur Abflachungen oder Grenzrang sieht, kommt nicht über 14/3. Ein Kompressionssatz muss die Exaktheit der Zerlegung benutzen.

## Ziel

1. **Analogie ⟨2,2,m⟩:** Für ⟨2,2,m⟩ ist der Rang nach der Literatur exakt bekannt (⌈7m/2⌉, Hopcroft–Kerr bzw. Alekseyev; bitte prüfen: welche Körper, welche Quelle). Finde heraus, wie dort die untere Schranke mit der exakten Rate 7/2 je Spalte gelingt.
   - Ist es ein Eliminations- bzw. Induktionsargument?
   - Welche Eigenschaft des Formats trägt es?
   - An welcher Stelle bricht die Übertragung auf ⟨3,2,m⟩?
   Dasselbe für weitere Formate mit exakt bekanntem Rang über unendlich viele m, falls es solche gibt.
2. **Raten statt 5:** Formuliere den Eliminationsschritt mit einer Rate c: Aus jedem Verfahren der Breite m lassen sich k Spalten so entfernen, dass mindestens ck − o(m) Summanden verschwinden. Leite her, welche Steigung daraus folgt. Insbesondere: Jede uniforme Rate c > 1647/340 wäre ein neuer Satz. Welche Rate liefert die bisherige Substitutionsmethode (Yang: 24/5)? Wo genau verliert sie gegenüber 5?
3. **Mechanismus:** Suche eine Struktur, die eine Rate über 24/5 erzwingt. Kandidaten:
   - die Paarraum- und Defektbuchhaltung der Pakete: Sie liefert schon 24/5 plus Defektterme. Lassen sich die Defekte als eliminierte Summanden eines Folgeschritts verbuchen statt als Verlust?
   - die Y-Biorthogonalität und die Defektgeraden der A-Familie;
   - Wu–Pengs Doppelzählung zweier Substitutionen (Radar);
   - eine Wahl von k > 1, bei der sich Verluste mehrerer Schritte ausgleichen.
   Jeder eliminierte Summand zählt nur einmal. Basisänderungen müssen exakt sein, nicht nur generisch im Grenzrang-Sinn.
4. **Gegenprobe an echten Verfahren:** An den Hopcroft–Kerr-Verfahren in `verfahren/` (m = 5, 6, 7, 8, Länge 5m) rechnen:
   - Gibt es für k = 1 eine Basisänderung, nach der eine Spaltenrestriktion mindestens fünf Summanden tötet?
   - Wenn nicht für k = 1: für welches kleinste k?
   Eine negative Antwort widerlegt den Satz nicht, denn er handelt von Gegenverfahren. Sie zeigt aber, welche Form des Schritts unrealistisch ist. Code und Rohausgabe in den Anhang.
5. **Abbruch:** Kein weiterer Kleinfall und kein neuer LP-Lauf zählen als Ergebnis. Ein Ergebnis ist:
   - (a) ein hergeleiteter Eliminationsschritt mit Rate c > 24/5 für eine klar umrissene Klasse von Verfahren; oder
   - (b) eine genaue Begründung, warum Eliminationsargumente dieser Art über 24/5 nicht hinauskommen, etwa ein Beispiel, das jede Spaltenrestriktion billig macht; oder
   - (c) eine präzise Formulierung des fehlenden Schritts mit einem ersten überprüfbaren Teilziel.

## Lies

- `CLAUDE.md`, `versuche/README.md`, `versuche/V-R9-relativer-rangverlust.md`, `versuche/V-K1-koszul-kette-untere-schranke.md`
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.6, §3, §4, §6.4, §6.6, §7
- `erkundung/s7-einschaetzung.md`, `erkundung/s10-einschaetzung.md`
- `erkundung/radar/radar-2026-12-06.md`, `erkundung/radar/methodentransfer-antigravity.md`
- `erkundung/literatur/gemini-deep-research-barrieren.pdf`
- `verfahren/README.md` und die Dateien `verfahren/3x2x*-hk71.json`
- `ergebnisse/schranke-familie.md`, `ergebnisse/schranke-familie-3.md`

Nicht öffnen: Dateien `pruefung-*.md`, `opus-gegenlesung-*.md`, `*-notiz.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil: (a), (b) oder (c), mit einem Satz zur Reichweite.
- Literatur mit Fundstellen: Was du gelesen hast, getrennt von dem, was du aus Erinnerung nennst.
- Rechnungen mit Code und Rohausgabe im Anhang.
