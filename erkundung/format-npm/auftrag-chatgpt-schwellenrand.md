Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): der Schwellenrand von „plus zwei überall“

**Ein Ziel.** Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, Stand `main`).

**Frage:** Lässt sich das Restprofil des Schwellenrands ausschließen, wenigstens bei p = 3 (Lücke L5)? Dann gälte R_K(⟨n,p,m⟩) ≥ (n+p)m + n auch dort.

**Lage:**
- B+ ist nach heute für die kleinen Lücken bei großem m zu:
  - L4: ⟨6,3,m⟩ ≥ 9m + 6 ab m = 6;
  - L2: ⟨4,4,m⟩ ≥ 8m + 4 ab m = 5;
  - L1: ⟨4,3,m⟩ ≥ 7m + 4 ab m = 13;
  - L3: ⟨5,3,m⟩ ≥ 8m + 5 ab m = 14.

  Alles ist gegengelesen, zum Teil mit deinen Mehrschnitten (MS4) und (MM).
- Offen ist der Schwellenrand L5/L6, also n ≥ 7, 3 ≤ p ≤ ⌊(n−1)/2⌋ + 1, n ≤ m < m₀(n,p). Für p = 3 ist m₀ = 9, 10, 15, 17, 24, … für n = 7, 8, 9, 10, 11, … .
- Beschrieben ist er in `erkundung/format-npm/opus-plus-zwei-ueberall.md` §§1, 3 und 4. Das Restprofil ist (u, q, l, s) = (0, 0, d, 0), ρ = d, k = am, ⌈(am − d)/(d − 1)⌉ ≤ δ ≤ δ_max, σ_w ≥ d − d/a. Kleinste Beispiele sind ⟨7,3,7⟩ und ⟨7,3,8⟩ mit (ρ, δ, q, k, h, w, σ_w) = (6, 2, 0, 14 bzw. 16, 32, −1, 3).
- **Warum die vorhandenen Werkzeuge enden** (§3 dort):
  - Der Rückkehrkern ist leer (D_R = 0, s = 0), daher greifen (Q-out), (Q-inner), (HK+) und (10) nicht.
  - B·𝒜 ist ein kritisches Paar im Sinn von Mirandola–Zémor, deren Vosper-Analogon setzt aber MDS-Codes voraus.
  - Der Versuch über einen Teilkern ist gescheitert (§4).
- **Hinweis des Begleitchats:** Deine Mehrschnitte geben für Δ = 0 eine Schranke der Form (a−1)m ≤ w + a·B_*. Am Rand ist m klein (m < m₀), deshalb reicht das dort nicht. Es braucht etwas Strukturelles bei kleinem m.

**Ausgangslage:**
- `erkundung/format-npm/opus-plus-zwei-ueberall.md`;
- S1 = `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`, S2 = `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md`;
- `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1 ((KD), (BLOCK), (K-DG), (K-P+));
- `erkundung/format-npm/fable-delta-positiv.md` ((KZ), (CH));
- deine Mehrschnitte: `erkundung/format-npm/chatgpt-l2-restprofile.md` und `erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md`;
- die Ideensammlung (`erkundung/ideensammlung.md`, Abschnitt „Methodentransfer“) schlägt shrunk subspaces und nicht-kommutativen Rang vor. Die Frage dort lautet: Erzwingt (0, 0, d, 0) einen shrunk subspace, und widerspricht der (SN)?

**Erfolg ist eines davon:**
- Ausschluss des Restprofils für p = 3 und alle n ≥ 7 (ganz L5), mit Prosabeweis relativ zu den Eingängen;
- Ausschluss für die kleinsten Fälle ⟨7,3,7⟩ und ⟨7,3,8⟩ mit einem Argument, das erkennbar weiter reicht;
- ein klar benanntes Hindernis: welche Struktur übrig bleibt und warum.

Den Weg wählst du. Ob kritisches Paar, shrunk subspace, Mehrschnitt oder etwas Neues, ist offen.

**Nicht verfolgen:**
- L6 (p ≥ 4), außer ein Argument für p = 3 überträgt sich ohne Mehraufwand;
- die kleinen m der Lücken L1 und L3;
- Lean;
- eine neue Vollauflistung.

**Abbruchregel:** Steht nach einem ersten Durchgang an ⟨7,3,7⟩ kein Ausschluss, hörst du auf und benennst, woran es hängt.

**Form:** Liefere das Ergebnis als Markdown-Datei (Bericht).
- Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Ergebnis zuerst, als Tabelle: Aussage, Belegart, fehlender Schritt.
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Nenne den Lesestand (Commit von `main`) und dich als Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert).
