Außerhalb der Stufen, kein Status.

# Auftrag an Fable (Bridge-Batch, Denkstufe high): Wie groß ist der zweite Term?

Du hast keinen Repo-Zugriff. Die Dateien, auf die dieser Auftrag verweist, sind unten angehängt.

## Die Lage

R_K(⟨n,p,m⟩) ist der Tensorrang der Multiplikation einer n×p- mit einer p×m-Matrix, n und p fest, m wächst. Über jedem unendlichen Körper gilt lim R/m = n + p für min(n,p) ≥ 2, max(n,p) ≥ 4 und für (3,3). Offen ist der zweite Term e(m) = R − (n+p)m.

- **Oben:** Astras Konstruktion (Anhang `astra-steigung-n2m.md` §§1–2, gegengelesen): Polynome vom Grad d in np Variablen, Produktregel (AB)_i = D_i(af) − a·D_i(f), Auswertung und Interpolation. Ergebnis e = O(m^{1−1/(np−1)}), für ⟨4,2,m⟩ also m^{6/7}.
- **Unten:** e ≥ n − 1 bzw. eine Konstante (B-044, jeder Körper). In Charakteristik ℓ > 0 ist der Grenzrang (n+p)m + O(1) (Anhang `chatgpt-literaturwache-konstruktion.md` §3.2). Ein bloßer Grenzrang-Schluss kann dort also kein Wachstum zeigen. Ein allgemeiner Übergang vom Grenzrang zum Rang mit o(m) ist falsch (ebenda §3.3).
- **Hindernisse für Konstruktionen** (alle nicht gegengelesen):
  - Dot (Anhang `chatgpt-zweiter-term-unten.md`): Bei ⟨4,2,m⟩ mit e ≤ C brauchen die linken Faktoren Ω(m/C) treffende Richtungen. Über ℚ heißt das Koeffizientenhöhe Ω(m^{1/4}).
  - Astra (Anhang `astra-zweiter-term-oben.md`): Im Funktionenkörpermodell ist der Exponent optimal (Loomis–Whitney). Ein Kommutator-Lemma erzwingt Ω(√m) für diagonalisierbare Multiplikation mit zwei approximativen Ableitungen. Für zeilenweise Eingabe- und Ausgabegruppen mit Nichtkonzentration folgt ebenfalls Ω(√m). Eine Konstruktion mit kleinerem Zuschlag müsste Matrixzeilen in den rechten und den Ausgabefaktoren mischen.
  - Dot (Anhang `chatgpt-koerperabstand-oben-viererkreis.md` §§3–4): Barriere Ω(m/q) im Sechsgruppenmodell über F_q.

## Die Frage

Wie wächst e(m) für ein festes Paar, am liebsten ⟨4,2,m⟩ oder ⟨3,3,m⟩, über ℂ oder einem anderen unendlichen Körper? Jede der folgenden Antworten wäre ein Fortschritt:
- eine exakte Konstruktion mit e = o(m^{6/7}) für ⟨4,2,m⟩, im besten Fall O(√m) oder O(1), etwa mit zeilenmischenden Faktoren;
- eine Untergrenze e(m) → ∞ für den uneingeschränkten Rang, auch nur unter einer schwachen, klar benannten Annahme;
- ein Satz, der eine der beiden Richtungen für eine natürliche, große Klasse von Zerlegungen entscheidet, die über Astras Modelle hinausgeht.

Du hast freie Hand beim Weg. Prüfe die angehängten Hindernisse kritisch, wenn sie dir im Weg stehen; ein Fehler darin wäre ebenfalls ein Ergebnis.

## Form

Markdown-Bericht auf Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis oben als Tabelle (Aussage, Belegart, fehlender Schritt). Absätze als „hergeleitet“, „übernommen (Quelle)“, „gerechnet“ oder „offen“. Jede Konstruktion mit expliziter Termzählung. Keine Statuswörter wie „bewiesen“ oder „gelöst“. Kein Lean.
