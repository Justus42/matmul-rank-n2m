Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): die zwei Restprofile der Lücke L2, ⟨4,4,m⟩

**Ein Ziel.** Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, Stand `main`). Start erst, wenn Pull Request 1492 auf `main` liegt.

**Frage:** Lassen sich die zwei Restprofile der Lücke L2 (n = p = 4) ausschließen, für alle m ≥ m₀? Dann gälte R_K(⟨4,4,m⟩) ≥ 8m + 4 = (n+p)m + n für diese m über jedem Körper, relativ zu den Eingängen.

**Die zwei Profile** (Länge 8m + 3, d = a = 3, Schreibweise von S1/S2), aus `erkundung/format-npm/opus-ch-luecken.md` §6 und §8:

(u, δ, q, l, k, h, w) = (0, 2, 6, 9, k, 11, 2) mit k ∈ {6, 7}. Dabei ist ρ = 3, t = 3, σ_w = 0 (also Δ = 0), B_* = 3, l = 9 = ad, j = m + 2, s = 3m − k.

Beide sind für jedes m ≥ 6 nach allen dort genannten Filtern zulässig. Der Begleitchat hat die Abzählung nachgerechnet. Sie liegen im Gleichheitsfall von (KZ): ι = 6, jeder der drei Kanäle hat ρ_i = 3 und l^i = 5.

**Ausgangslage:**
- `erkundung/format-npm/opus-ch-luecken.md`: §1 (Werkzeuge, (CH*)), §6 (Herleitung der zwei Profile), §8 (was fehlt).
- `erkundung/format-npm/fable-delta-positiv.md`: (KZ), (KS), (CH). Gegengelesen in `erkundung/format-npm/opus-gegenlesung-kanalzerlegung.md`.
- `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1: (KD). Bei Δ = 0 zerfällt R in j = m + 2 Funktionale vom Rang eins.
- S1 = `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`, S2 = `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md`.
- `versuche/V-NPM-kneser-rest-gross-j.md`, Punkt 1: das Gegenmodell mit w = d − 1. Darauf liegen beide Profile. Die Dualseite allein schließt sie nicht aus.
- Deine eigene Probe `erkundung/format-npm/chatgpt-333-plus-zwei-machbarkeit.md`: Bei ⟨3,3,m⟩ fiel Δ = 0 ab m ≥ 34 über einen konstanten Dualraum und mehrere Schnitte. Die Lage hier ist ähnlich (Δ = 0), das Format aber ein anderes.

**Erfolg ist eines davon:**
- Ausschluss beider Profile für alle m ≥ m₀, mit explizitem m₀ und Prosabeweis relativ zu den Eingängen;
- Ausschluss eines der beiden Profile;
- ein klar benanntes Hindernis: welche Struktur übrig bleibt und warum die Werkzeuge dort nicht greifen.

Den Weg wählst du. Opus nennt in §8 als fehlendes Bindeglied eine Aussage, die die Überlappung der Kanäle (Dimension 6) mit der Rang-eins-Zerlegung von R aus (KD) verbindet. Das ist ein Hinweis, keine Vorgabe.

**Nicht verfolgen:**
- die Lücken L1 und L3;
- ⟨3,3,m⟩;
- Sonderfallrunden für kleine m unterhalb deines m₀;
- Lean;
- eine neue Vollauflistung von Profilen.

**Abbruchregel:** Steht nach einem ersten Durchgang durch (KD), den Gleichheitsfall von (KZ) und einen Mehrschnitt wie in deiner Machbarkeitsprobe kein Ausschluss, hörst du auf und benennst, woran es hängt.

**Form:** Liefere das Ergebnis als Markdown-Datei (Bericht).
- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Nenne den Lesestand (Commit von `main`) und dich als Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).
