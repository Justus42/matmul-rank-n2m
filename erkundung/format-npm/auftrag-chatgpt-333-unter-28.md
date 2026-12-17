Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): ⟨3,3,m⟩ ≥ 6m + 3 unter m = 28

**Ein Ziel.** Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, Stand `main`).

**Frage:** Lässt sich die Schwelle 28 für R_K(⟨3,3,m⟩) ≥ 6m + 3 weiter senken, am besten bis m = 18? Unter 18 liegt Δ = 0, das gehört nicht zu diesem Auftrag.

**Lage:**
- **Dein Bericht** `erkundung/format-npm/chatgpt-333-schwelle.md`. Die Fälle fallen ab diesen Schwellen: dünne Rückkehr g ≤ 2 ab 7, Δ = 0 ab 18, Δ = 2 ab 24 (über (KS)), Δ = 1 ab 28. Bei Δ = 1 hängt die 28 allein am Fenster (3,0,3), also t = 3. Bei t = 2 liegt die Schwelle bei 19, bei t ≤ 1 bei 12.
- **Gegenlesung** `erkundung/format-npm/opus-gegenlesung-333-schwelle.md`: trägt. Die Zwischenschwelle 19 braucht den Paritätsterm aus (4) und die ganzzahlige Rundung, das steht nicht in deinem Text. Bei m = 27 bleibt mit (1), (2) und (4) ein zulässiger Fall übrig, etwa j = 40, b = 8, u = 8 (Punkt 7, Kontrolltabelle).
- **Eingänge:** `erkundung/format-npm/fable-delta-positiv.md` (§6.1 (KS) für Δ = 2, §6.2 Lemma B in Hüllenfassung), `erkundung/format-npm/chatgpt-333-delta-eins-ausschluss.md`, `erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md` ((MM), (M)), `erkundung/format-npm/chatgpt-l2-restprofile.md` ((MS4)).
- **Literaturhinweis** (Gemini Deep Research, `erkundung/literatur/gemini-dr-methodenherkunft-notiz.md`): Der Blockbaustein ist im Kern die lineare Kneser-Theorie. Bachoc–Serra–Zémor (Combinatorica 2018, arXiv:1510.01354) haben eine charakteristikfreie Fassung mit Sättigung X** und H(X) = H(X*). Ob das bei (3) oder bei dim(H + zH) mehr gibt als das jetzige Argument, ist ungeprüft. Nur ein Hinweis, kein Muss.

**Erfolg ist eines davon:**
- 6m + 3 für alle m ≥ m₀ mit m₀ < 28, relativ zu den Eingängen. Dazu müssen das Fenster (3,0,3) bei Δ = 1 und Δ = 2 unter die neue Schwelle;
- das Fenster (3,0,3) allein unter 24, oder Δ = 2 allein unter 24;
- ein klar benanntes Hindernis, zum Beispiel ein zulässiges Zahlenprofil bei m = 27, das keine der vorhandenen Schranken ausschließt, mit dem Grund dafür.

Den Weg wählst du. Schreibe bei jeder Schwelle die ganzzahlige Rechnung aus, mit Parität und Rundung.

**Nicht verfolgen:**
- Δ = 0 unter 18 und Sonderfallrunden für einzelne kleine m;
- Lean;
- eine Steigung über 6;
- andere Formate.

**Abbruchregel:** Senkt ein erster Durchgang durch (3,0,3) und Δ = 2 keine der beiden Schwellen, hörst du auf und benennst, woran es hängt.

**Form:** Liefere das Ergebnis als Markdown-Datei (Bericht).
- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Nenne den Lesestand (Commit von `main`) und dich als Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).
