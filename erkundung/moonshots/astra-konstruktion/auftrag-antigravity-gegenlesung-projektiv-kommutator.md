Außerhalb der Stufen, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung der projektiven Schnittgeraden und des Kommutators

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Schreibe genau eine Datei, `erkundung/moonshots/astra-konstruktion/antigravity-gegenlesung-projektiv-kommutator.md`, selbst ins Repo und öffne dafür einen eigenen Pull Request an `main`. Titel ohne Zahlen und Urteile. Keine anderen Dateien ändern.

**Lies nur:**
- `erkundung/moonshots/astra-konstruktion/schnittgeraden-744/chatgpt-schnittgeraden-744.md`, §2 (projektive Fassung), dazu `pruefer-projektiv.py`;
- `erkundung/moonshots/astra-konstruktion/kommutator/chatgpt-projektiver-kommutator.md`, §1, dazu `begleitchat-tensorpruefer.py` im selben Ordner.

Die affine t-Fassung der Schnittgeraden ist schon gegengelesen (Pull Request 1653) und nicht Gegenstand dieses Auftrags.

**Behauptungen.**
- (P) Projektive Schnittgeraden: Mit allen q+1 Punkten der projektiven Geraden gilt für q ≥ h − 1 über F_q die Steigung ≤ n + p + h/(q−h+2), wobei h = np − 1.
- (K) Projektiver Kommutator: Für s = np, N_s = (q^s−1)/(q−1) und q ≥ 3 gilt R(⟨n,p,N_s⟩) ≤ (n+p)N_s + s·N_{s−1}.

**Prüfpunkte.**
1. **(P)** Wie wird der Punkt im Unendlichen behandelt, ohne den globalen affinen Anker? Bleibt die duale Basis aus Identität (1) gültig, und stimmt die Zählung C(k, h−1) mit k = q + 1?
2. **(K) Identität (1)** des Berichts: [∂_f, X_e] = δ_ef(I + U_e). Die Ableitung wird nur im nilpotenten Quotienten gebildet, die Produkte nur im Auswertungsquotienten. Ist diese Trennung sauber?
3. **(K) Projektive Auswertung:** Isomorphie für die Restklasse d = 1. Für d + 1 ≡ 0, also q = 3, wird der Ursprung gesondert behandelt. Stimmt außerdem die Dimension N_{s−1} der U_e-Bilder?
4. **(K) Echte Primzahlpotenz:** Die bisherigen Tensorprüfungen liefen nur über Primkörpern (F₃, F₅, F₇). Rechne einen kleinen Fall über **F₄** nach, etwa (n,p) = (2,2) mit m = N₄ = 85: Prüfe Produktzahl und den vollen Tensor. Programm als Anhang.

**Abbruch.** Bei der ersten Lücke (genau benennen) oder wenn alle vier Punkte beurteilt sind. Urteil je Punkt: trägt / trägt mit Reparatur / Lücke.

**Form.** Markdown auf Deutsch, Kurztabelle oben, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Autorzeile „Antigravity (Gemini 4 Helium)“. Keine Statuswörter.
