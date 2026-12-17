Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): Mehrschnitt bei Δ ≥ 1 für die Restprofile von L1 und L3

**Ein Ziel.** Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, Stand `main`).

**Frage:** Lässt sich dein Mehrschnitt (MS4) auf Profile mit Δ ≥ 1 übertragen, also auf den Fall, in dem der Ausgabedualraum nicht konstant ist? Ziel ist der Ausschluss der unten genannten Restprofile der Lücken L1 und L3 für alle m ≥ m₀.

**Lage:**
- (MS4) ist gegengelesen: `erkundung/format-npm/opus-gegenlesung-l4-ms4.md` (alle Punkte tragen) und `erkundung/format-npm/antigravity-gegenlesung-ms4.md` (Kern trägt). Opus bestätigt dort in §8: Bei a = 2 gilt (MS4) unverändert als a·m − j ≤ a·B_*, für Profile mit Δ = 0.
- Wegen 0 ≤ Δ ≤ σ_w fallen damit in L1 und L3 alle Profile mit σ_w = 0 für große m, und von den übrigen der Teilfall Δ = 0. Nach der Nachzählung des Begleitchats fallen die σ_w = 0-Profile in L3 ab m = 14, in L1 ab m = 13.
- Übrig sind Profile mit σ_w ≥ 1, im Teilfall Δ ≥ 1. Das ist der Gegenstand dieses Auftrags.

**Die Restprofile** (u, δ, q, l, k, h, w; σ_w, B_*), Länge (n+p)m + d, Schreibweise von S1/S2. Quelle: `erkundung/format-npm/opus-ch-luecken.md`, Anhang B, Zeilen mit „rest“, gefiltert auf σ_w ≥ 1 und Bereich bis „end“.

L3 (n = 5, p = 3, d = 4, a = 2), alle ab m = 5:
- (0, 1, 3, 7, 7, 16, 1; 1, 5)
- (0, 1, 4, 8, 7, 17, 2; 1, 4)
- (0, 2, 2, 6, k, 16, 1; 1, 4) mit k ∈ {8, 9, 10}

L1 (n = 4, p = 3, d = 3, a = 2), ab m = 5, außer wo anders vermerkt:
- (0, 1, 1, 4, 5, 8, 0; 1, 4)
- (0, 1, 2, 5, 5, 8, 0; 1, 5)
- (0, 1, 2, 5, 5, 8, 1; 2, 3)
- (0, 1, 2, 5, 5, 9, 1; 1, 3)
- (0, 2, 2, 5, k, 9, 1; 1, 3) mit k ∈ {5, 6, 7}
- (0, 2, 4, 7, k, 10, 2; 1, 3) mit k ∈ {5, 6, 7}
- (0, 2, 6, 9, k, 11, 3; 1, 3) mit k ∈ {6, 7}, ab m = 6
- (1, 1, 2, 6, k, 10, 2; 1, 2) mit k ∈ {5, 6}
- (1, 1, 4, 8, 6, 11, 3; 1, 2)
- (1, 1, 6, 10, 6, 12, 4; 1, 2), ab m = 7

**Ausgangslage:**
- `erkundung/format-npm/chatgpt-l2-restprofile.md` (dein (MS4));
- die zwei Gegenlesungen oben;
- `erkundung/format-npm/opus-ch-luecken.md` §§1, 4, 5, 8;
- S1 = `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`, S2 = `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md`;
- `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1 ((KD), (K-DG));
- `erkundung/format-npm/fable-delta-positiv.md` ((KZ), (KS), (CH)). Dort steht ein Werkzeug für Δ > 0 bei ⟨3,3,m⟩;
- deine Dateien zu Δ = 1 bei ⟨3,3,m⟩: `erkundung/format-npm/chatgpt-333-delta-eins-ausschluss.md` (konstante Hülle S₀, die größer als der echte Dualraum sein darf).

**Erfolg ist eines davon:**
- ein Mehrschnitt für Δ ≥ 1 (etwa über eine konstante Hülle) mit Ausschluss aller genannten Profile für m ≥ m₀, explizitem m₀ und Prosabeweis;
- der Ausschluss eines Teils der Profile, mit Liste;
- ein klar benanntes Hindernis: an welchem Schritt von (MS4) es bei Δ ≥ 1 bricht und warum.

Den Weg wählst du.

**Nicht verfolgen:**
- kleine m unterhalb deines m₀ und die Profile mit σ_w = 0;
- ⟨3,3,m⟩ und die Schwelle 148;
- Lean;
- eine neue Vollauflistung.

**Abbruchregel:** Steht nach einem ersten Durchgang (Übertragung von (MS4) auf eine Hülle, Anwendung auf die Liste) kein Ausschluss, hörst du auf und benennst, woran es hängt.

**Form:** Liefere das Ergebnis als Markdown-Datei (Bericht).
- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Nenne den Lesestand (Commit von `main`) und dich als Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).
