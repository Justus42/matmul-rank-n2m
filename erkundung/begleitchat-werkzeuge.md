Außerhalb der Stufen, ungeprüft, kein Status.

# Werkzeuge des Begleitchats

- **Gemini-Bridge:**
  - `ask_openrouter` mit Modell `openai/gpt-6.2-astra`, `batch: true` und Dateien aus dem Repo.
  - `ask_gemini` mit `gemini-4-neon` im Batch, `max_output` ≤ 32768. Synchrone Aufrufe brachen mit HTTP 524 ab.
  - `ask_claude` (seit 06.12.2026) mit `claude-fable-5-2` oder `claude-opus-5-5`, `batch: true`, Dateien aus dem Repo; bezahlt über das Console-Guthaben.
  - Abholen mit `batch_job`: `id`, `repo`, `ref`, `save_to` (Ordner `openrouter`, `gemini` oder `claude`).
- **Claude Console (Fable):** Justus fügt den Auftrag von Hand ins Playground ein.
  - Einstellungen: Modell `claude-fable-5-2`, max tokens 128000, Aufwand „Hoch“. Das Aufgabenbudget (Beta) ist zu empfehlen.
  - Ohne Aufgabenbudget hat ein Lauf alles mit Nachdenken verbraucht und keine Antwort geliefert. Ein Folgeauftrag im selben Verlauf hat dann funktioniert.
  - Keine Folgeaufträge, die nach dem Denken oder einem Zwischenstand fragen; das widerspricht den Nutzungsbedingungen. Läuft ein Lauf ohne Text aus, neu anfangen, mit Aufgabenbudget.
  - Über die Bridge: Fortsetzung mit `continue_from` und der Bitte, jetzt die Antwort auf den Auftrag zu schreiben (Vorgabe von Justus). `ref` muss die volle Commit-ID sein.
- **Weitere Modelle über die Bridge:** `openai/gpt-6.2-sol` (ein Viertel des Astra-Preises), Kimi, DeepSeek. Astra-Läufe kosteten zuletzt rund 0,50 US-$.
- **Gemini-App:** Prompts kurz halten, sonst bricht die Antwort ab; Formeln als Text verlangen. Die Begleitdatei anhängen.
