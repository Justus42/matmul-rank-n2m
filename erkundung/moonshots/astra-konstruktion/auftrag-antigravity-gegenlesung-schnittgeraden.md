Außerhalb der Stufen, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung der Schnittgeraden-Konstruktion

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Schreibe genau eine Datei, `erkundung/moonshots/astra-konstruktion/antigravity-gegenlesung-schnittgeraden.md`, selbst ins Repo und öffne dafür einen eigenen Pull Request an `main`. Titel ohne Zahlen und Urteile. Keine anderen Dateien ändern.

**Lies nur:**
- `erkundung/moonshots/astra-konstruktion/chatgpt-zweiter-term-schnittgeraden.md`, §1 und §2 (der Anhang darf ausgeführt werden),
- `erkundung/moonshots/astra-konstruktion/schnittgeraden-ergaenzung-k-gleich-q.md` (t-Fassung mit t = 0).

**Behauptung.** Für h = np − 1, m = C(k,h) und k verschiedene Parameter gilt R_K(⟨n,p,m⟩) ≤ (n+p)m + C(k, h−1). In der t-Fassung sind alle q Elemente von F_q erlaubt, also gilt über F_q für q ≥ h die Steigung ≤ n + p + h/(q−h+1).

**Prüfpunkte.**
1. **Identität (1):** Bilden J₀ und die B_i/d_{I∖i}(z_i) zusammen mit a_I und den d_{I∖i} wirklich ein Paar dualer Basen? Prüfe das in der z- und in der t-Fassung, auch für t = 0 und in Charakteristik 2.
2. **Blockidentität AB = (PD_A − D_AQ)b + Summe der Geradenprodukte:** Stimmt das Vorzeichen? Heben sich die Nebendiagonalblöcke genau auf? Ist jedes Geradenprodukt ein einziges bilineares Produkt? Sind P und Q unabhängig von A?
3. **Produktzählung:** pm + nm + C(k, h−1). Kommen die Terme PD_A b und D_AQb tatsächlich mit pm bzw. nm Produkten aus?
4. **Endlicher Körper:** Ergibt der Wiederholungsschluss (Blocksumme) mit k = q die angegebene Steigung?

Rechne, wo billig, einen eigenen kleinen Fall in Charakteristik 2 nach, etwa F₈ oder F₄ für (n,p) = (2,2). Programm als Anhang.

**Abbruch.** Bei der ersten Lücke (genau benennen) oder wenn alle vier Punkte beurteilt sind. Urteil je Punkt: trägt / trägt mit Reparatur / Lücke.

**Form.** Markdown auf Deutsch, Kurztabelle oben, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Autorzeile „Antigravity (Gemini 4 Helium)“. Keine Statuswörter.
