Außerhalb der Stufen, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Frobenius-Schritt

**Repo:** github.com/Justus42/matmul-rank-n2m. Schreibe deine Ergebnisdatei selbst ins Repo: `erkundung/moonshots/astra-konstruktion/antigravity-gegenlesung-frobenius.md`, auf einem eigenen Zweig von `main`, und öffne einen eigenen Pull Request an `main`. Titel ohne Zahlen und Urteile. Ändere keine andere Datei.

**Gegenstand, eng.** Nur Schritt 2 („Der Frobenius-Schnitt beschränkt den ganzen Raum zugleich“) in `erkundung/moonshots/astra-konstruktion/chatgpt-333-koerperabstand-frobenius.md`. Den Rahmen (J, b, u, a(x), p = (1, z₁, z₂)) findest du in `erkundung/fable-333-plus-eins.md` §1.

**Präzisierung von Dot (vor dem Lesen beachten).** Frobenius wird nur auf die linken Termwerte angewandt, nicht auf die rechte Eingabe. Aus f^q w ∈ J folgt b(η′) = f^q b(η). Weil die linken Koeffizienten in F_q liegen, ist a_p(x)^q = a_{p^{[q]}}(x^{[q]}). Damit darf man Brent zweimal mit demselben neuen Schnitt p^{[q]} anwenden, aber weiterhin mit den ursprünglichen rechten Eingaben η, η′. Beide müssen nicht im Kern des neuen Schnitts liegen. Erst das erzwingt die Gleichheit der Ausgaben bei zwei unabhängigen linken Richtungen. Prüfe genau diese Lesart.

**Eine Frage.** Trägt der Frobenius-Schritt? Genauer: Gilt koordinatenweise a_{p′}(x₀^{[q]}) · b(η′) = a_{p′}(x₁^{[q]}) · b(η) mit p′ = p^{[q]}, nur weil die linken Faktoren über F_q definiert sind? Folgt aus der vollen Brent-Identität p′η = 0? Bleibt η wegen pη = p′η = 0 auf m Dimensionen beschränkt?

**Form.** Markdown auf Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Urteil oben: trägt / trägt mit Reparatur / Lücke, mit Begründung und der ersten Lücke. Belegarten hergeleitet / übernommen (Quelle) / offen. Autorzeile „Antigravity (Gemini 4 Helium)“. Abbruch nach dieser einen Frage.
