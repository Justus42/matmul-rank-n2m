Außerhalb der Stufen, ungeprüft, kein Status.

# Gegenlesung (Opus): Lemma-Vorschläge aus Fables Methodenradar für m = 6, 7

Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-fable-schur.md`. Gegenstand: `erkundung/radar/fable-schur-stabilitaet.md` §6 und §7.1, dazu kurz §7.3 und §7.4.

Markierungen: **hergeleitet** (von mir, ungeprüft), **übernommen** (mit Quelle), **vermutet**, **offen**. „Trägt“ heißt: Ich habe in der Herleitung keine Lücke gefunden, relativ zu den genannten Eingängen. Das ist keine Prüfung nach Abschnitt 5 des Protokolls.

## 0. Kurzfassung

1. **K∞ trägt.** Es braucht eine kleine Präzisierung: Kneser wird im Raum auf dem Träger von T angewandt, nicht in ganz F^r (§3).
2. **MAC-K (Lemma A) trägt**, für beide Anwendungen [7,4,2] (m = 6) und [8,4,2] (m = 7). Schritt 2 ist richtig. Die Verschärfung bei h₂ = 8 ist elementar und richtig. Die Verschärfung bei h₂ = 7 hängt an Gotzmann, das habe ich nicht an einer Quelle nachgelesen. Keine Anwendung braucht sie. Die Folgerung „insgesamt l ≤ 3m − 13“ gilt nur für h₂ ≤ 44, also sicher für m ≤ 43. Für m = 6, 7 ist das ohne Belang (§4).
3. **VOS-W (Lemma B) trägt**, ebenso die Anwendung auf [8,5,3] (m = 7) einschließlich des Falls N_τ ≤ 8. In Schritt 3 liegt a₁ in A_S und ist ungleich null, wenn man τ₁ als einen tatsächlich angenommenen Wert wählt (§5).
4. **Die Voraussetzungen liegen an allen 15 Zustandszeilen vor:** dim E₀/B = 1, R3 scharf, KL bzw. SL-Gerade, κ = 2 und die Sättigung Δ = υ = 2. Das zeigen die Programmfunktionen `chain`, `kl_pattern` und `sl_pattern` (§2, Anhang). Fables Tabelle in §5.1 stimmt mit dem Programm überein.
5. **(4,7,11,1,1) bei m = 6:** Fable hat recht. Das Profil hat κ = 1. Sein Zweig c′ = 1 fällt schon nach KQ und W2. Offen ist nur c′ = 2, und zwar weil P5 bei s = 1 fehlt, nicht wegen eines Kettenendes. Die Prosa der Vorsortierung (Zeile 256) hat es falsch eingeordnet (§6).
6. **Neue Zahlen:** Es fallen 9 Zustände ganz, 3 bei m = 6 und 6 bei m = 7. Aus 66 − 1 (Astra s0, #1366) = 65 werden **62** offene Zustände bei m = 6, aus 31 werden **25** bei m = 7 (§7).
7. **Nebenbefund außerhalb des Gegenstands (hergeleitet, prüfbedürftig):** Im SL-Fall ersetzt die Eigenvektorform aus Rest6 §3.2 bzw. 4212 §4.4 die Schranke P5. Sie braucht nur s ≥ 1, nicht s ≥ 2. Gilt das, fallen bei m = 6 zusätzlich (4,7,11,1,1) und (4,8,12,1,1) ganz (6 Zustände), dazu der Zweig c′ = 3 von (4,6,10,1,1) (m = 6) und von (5,9,13,1,1) (m = 7). Dann wären bei m = 6 noch 56 Zustände offen (§8).
8. **W⁺ und V-B4 (Frage 3):** W⁺ folgt unmittelbar aus Astras Rechtecklemma mit p = 4 und ist sonst nichts Neues. V-B4 ordnet ein, schließt aber selbst nichts. Bei m = 6, 7 schließt keiner von beiden einen weiteren Zustand (§9).

Kein Lemma ist gescheitert. Deshalb gibt es keine Datei unter `versuche/`.

## 1. Lesestand und Rahmen

**übernommen (Git).** Die Auftragsdatei wurde in `85ea29581e8faac6f8f76b480835a43cb64539cb` angelegt. Erster Commit auf der ersten Elternlinie von `main`, der sie enthält, ist `055002d9fd771b790a2c4777b0d676444c10bfd7` (Merge #1378). Der Arbeitszweig geht von diesem Commit ab.

**übernommen (gelesen).** `CLAUDE.md`. Von `PROTOKOLL.md`, `STATUS.md` und `LOG.md` nur den Kopf; der Auftrag liegt außerhalb der Stufen. Ganz gelesen habe ich `erkundung/radar/fable-schur-stabilitaet.md`, `erkundung/radar/begleitchat-lesenotiz-schur-stabilitaet.md`, `erkundung/n2n/chatgpt-4212-rest.md` und `erkundung/n2n/opus-vorsortierung-4m-m6-m7.md`. Weiter gelesen:

- `opus-vorsortierung-4m-m6-m7/ausgabe.txt` an den betroffenen Profilen und in der Gruppenliste;
- `opus-restlisten-4m-klein-programme/restlisten.py`, die Funktionen `chain`, `kl_pattern`, `sl_pattern` und `classify`;
- `opus-gegenlesung-4m-m6-m7.md` §§6–7, dort die Tabelle der 66 bzw. 31 offenen Zustände;
- `codex-astra-werkzeug-s0.md` §§0–2 und §4, `antigravity-gegenlesung-astra-s0.md` an den Stellen zu m = 6;
- `chatgpt-4210-rest6-kopplung.md` §3.1–3.2 (SL und Eigenvektorform);
- `opus-4m-m6-m7-sat2.md` §2.4 und die Tabellen zu SL;
- `versuche/V-R4M-m6-m7-rest.md`; dazu eine Suche nach Eigenvektor-, Macaulay- und Vosper-Ansätzen in `versuche/` (kein einschlägiger Treffer).

Alle Pfade ohne Präfix liegen unter `erkundung/n2n/`.

**übernommen (Eingänge, nicht neu gelesen).** K7 (4212 §4.3, gegengelesen von Opus und Codex-Astra), W und W2, KQ, KL, SL, R3, DM, PW, UP sowie SAT (4212 §§1, 4.1–4.3, gegengelesen in `opus-gegenlesung-4212.md`). Ebenso den linearen Kneser-Satz von Mirandola–Zémor (arXiv:1501.06419, Thm 3.3) in der Form, in der K7 ihn benutzt. Macaulays Satz (h(d+1) ≤ h(d)^⟨d⟩ für jede standard-graduierte Algebra über jedem Körper) übernehme ich als Lehrbuchsatz. An einer Quelle habe ich ihn nicht nachgelesen.

**Bezeichnungen** wie bei Fable und in 4212: A = q_X ∋ 1, dim A = 4, B = b(Y), dim B = m, P = AB, dim P = m + l, E₀ = (P : A), E_{i+1} = (E_i : A), SN auf B.

## 2. Liegen die Voraussetzungen an den betroffenen Zuständen vor?

**hergeleitet (Programm, Anhang).** Ich habe `chain`, `kl_pattern` und `sl_pattern` aus `restlisten.py` unverändert auf die Profile angewandt, mit den drei Zuständen Δ = 2, (γ, ε) ∈ {(0,2), (1,1), (2,0)}.

| m | Profil | j | Muster | κ = 3ρ − h | R3 [unten, oben] | n = m + 2 − ρ | Kette | m + l |
|---|---|---|---|---|---|---|---|---|
| 6 | (4,6,10,1,0) | 2 | KL | 2 | [1, 1] scharf | 4 | [7,4,2] | 12 |
| 6 | (4,6,10,1,1) | 1 | SL, c′ ∈ {1,2,3} | 2 | [1, 1] scharf | 4 | c′ = 1: [7,4,2] | 12 |
| 7 | (4,6,10,1,1) | 2 | KL | 2 | [1, 1] scharf | 5 | [8,5,3] | 13 |
| 7 | (5,9,13,1,0) | 2 | KL | 2 | [2, 2] scharf | 4 | [8,4,2] | 16 |
| 7 | (5,9,13,1,1) | 1 | SL, c′ ∈ {1,2,3} | 2 | [2, 2] scharf | 4 | c′ = 1: [8,4,2] | 16 |
| 6 | (4,7,11,1,1) | 1 | SL, c′ ∈ {1,2} | **1** | [2, 2] scharf | 4 | c′ = 1: KQ gegen W2 | 13 |

**hergeleitet (Lesung der Eingänge).** Die einzelnen Voraussetzungen:

- **Sättigung.** In allen drei Zuständen ist Δ = υ = 2. Nach (SB) ist dann η₁ = η₂ = 0, also gilt SAT. Der Wert von γ spielt keine Rolle. In 4212 war γ = 0 erzwungen, die SAT-Isomorphismen brauchen aber nur η₁ = η₂ = 0.
- **dim E₀/B = 1.** Bei scharfem R3 ist d_pair = l − 2ρ + 3, also d_M = 2m + ρ − 3. PW gibt d_M + z_M ≥ 3m − 4 + 3c, UP gibt z_M ≤ m − ρ + 2c. Zusammen folgt c ≤ 1. Die Bildgerade C gibt c ≥ 1. Also c = 1, dim E₀ = m + 1 und dim E₁ = n. Das ist die m-Form aus 4212 §4.2. Im SL-Geradenfall c′ = 1 gilt sie nach 4212 §4.4 ebenso.
- **κ = 2.** KQ gibt dim E₁ − dim E₂ ≤ dim 𝒮₁ = κ = 2, also dim E₂ ≥ n − 2. Mehr brauchen MAC-K und VOS-W von der Kette nicht. Die Gleichheit aus W2 wird nicht benutzt.
- **Nur Zweig c′ = 1.** Bei SL mit c′ ≥ 2 gibt es keine Bildgerade. Dort fehlen c = 1 und die Kette. Fables Einschränkung „nur Zweig c′ = 1“ ist richtig.

Damit stimmt Fables Tabelle in §5.1: Profil, Kette, l, Zeilenzahl und Reichweite.

## 3. K∞ (Fable §7.1): trägt

**Aussage.** Sei 0 ≠ B′ ⊆ B mit A^jB′ ⊆ E₀ und dim E₀/B = 1. Dann gilt dim A^jB′ ≥ 3j + dim B′.

**hergeleitet (Nachvollzug).** Wegen 1 ∈ A gilt A^{j−1}B′ ⊆ A^jB′ ⊆ E₀. Es genügt also der Schritt dim T ≥ dim T′ + 3 mit T = A^jB′ und T′ = A^{j−1}B′.

- **Präzisierung.** Man rechnet im Raum F^Σ mit Σ = supp T. In F^r enthält der Stabilisator alle Funktionen außerhalb des Trägers, und Kneser würde dann zu wenig liefern. Genauso verfährt K7 in 4212. In F^Σ ist St(T) eine Unteralgebra mit 1. Sie wird von Indikatoren 1_I einer Zerlegung von Σ aufgespannt (S1a). Es gilt T = ⊕ T_I mit T_I = 1_I T = A_I·T′_I.
- Jedes T_I hat in F^I trivialen Stabilisator. Ist x ∈ F^I mit x T_I ⊆ T_I, so stabilisiert x ⊕ 1 auf den übrigen Blöcken ganz T. Also ist x auf I konstant. Kneser in F^I gibt dim T_I ≥ dim A_I + dim T′_I − 1.
- **Blöcke mit dim A_I ≤ 3.** Ein solcher Block hat dim T_I = 1. Sonst trifft T_I ⊆ T ⊆ E₀ den Raum B in einem b″ ≠ 0 mit Träger in I. Ein a ≠ 0 in A verschwindet auf I, und ab″ = 0 widerspricht SN. Aus Kneser folgt dann dim A_I ≤ 1. Zwei solche Blöcke führen genauso zum Widerspruch, über T_I ⊕ T_I′ und dim A_{I∪I′} ≤ 2.
- **Ergebnis.** Summiert man, so gilt dim T ≥ Σ_I (dim A_I − 1) + Σ_I dim T′_I ≥ Σ_I (dim A_I − 1) + dim T′. Alle Blöcke haben dim A_I ∈ {1, 4}, und höchstens einer hat dim A_I = 1. Gäbe es keinen Block mit dim A_I = 4, so wäre dim T ≤ 1. Das widerspricht dim Ab = 4 für 0 ≠ b ∈ B′ (SN). Also ist die Summe mindestens 3.

**hergeleitet (Einordnung).** Fables Tabelle (Abstand 0, 0, 1 bei [7,4,2], [8,5,3], [8,4,2]) stimmt. RS-Codes erreichen Gleichheit. Das zeigt die Rechnung im Anhang: dim A^jB₂ = min(3j + 2, N_τ).

**Urteil: trägt.** Die Formulierung „genau die Kneser-scharfen Ketten“ ist etwas zu eng: [8,4,2] hat Abstand eins.

## 4. MAC-K, Lemma A (Fable §6.1): trägt

### 4.1 Hilbertfunktion

**hergeleitet.** Sei 0 ≠ b ∈ B mit Träger S und Γ_b = {(a₀(i), …, a₃(i)) : i ∈ S} für eine Basis von A mit a₀ = 1. Jeder Punkt hat erste Koordinate 1, also ist Γ_b eine endliche Menge affiner, verschiedener Punkte in ℙ³(F). Gleiche Spalten ergeben denselben Punkt. Es gilt dim A^jb = dim A^j|_S. Das ist der Rang der Auswertung der Formen vom Grad j auf Γ_b, also h_{R/I(Γ_b)}(j). Dabei ist R/I(Γ_b) standard-graduiert, und Macaulay gilt über jedem Körper. Wegen SN ist h(1) = 4.

### 4.2 Schritt 2 (Fables §8, Punkt 3)

**hergeleitet.** Sei b ∈ B mit A²b ⊆ E₀ und h₂ = dim A²b.

- Es gilt B ⊆ E₀, denn AB = P. Beide Räume B und A²b liegen in E₀, dim E₀ = m + 1. Also dim(B ∩ A²b) ≥ m + h₂ − (m + 1) = h₂ − 1. Damit hat B′ = B ∩ A²b in B Kodimension höchstens m + 1 − h₂. Das ist Fables Zählung.
- Wähle ein Komplement Q mit B = B′ ⊕ Q. Dann P = AB = AB′ + AQ ⊆ A³b + AQ, und dim P ≤ h_b(3) + 4(m + 1 − h₂).
- Macaulay gibt h_b(3) ≤ h₂^⟨2⟩.

Die Zahlen nach dem Skript im Anhang: 7^⟨2⟩ = 11, 8^⟨2⟩ = 13, 9^⟨2⟩ = 16, 10^⟨2⟩ = 20.

### 4.3 Anwendungen

**hergeleitet.**

- **[7,4,2], m = 6, l = 6.** Es ist dim E₂ ≥ 2 nach KQ. Wegen dim E₀/B = 1 ist E₂ ∩ B ≠ 0. Für b darin gilt A²b ⊆ AE₁ ⊆ E₀ und, nach K7, 7 ≤ h₂ ≤ 7. Also A²b = E₀ ⊇ B und P ⊆ A³b. Dann 12 = m + l ≤ 11. Widerspruch.
- **[8,4,2], m = 7, l = 9.** Wie eben ist E₂ ∩ B ≠ 0 und h₂ ∈ {7, 8}. Bei h₂ = 7 gilt m + l ≤ 11 + 4 = 15, bei h₂ = 8 gilt m + l ≤ 13. Es ist aber m + l = 16. Widerspruch.

Beide Anwendungen brauchen von der Kette nur dim E₀ = m + 1 und dim E₂ ≥ 2. Die Verschärfungen brauchen sie nicht.

### 4.4 Randbemerkungen

**hergeleitet.**

- **„Insgesamt l ≤ 3m − 13“.** Das Maximum von h₂^⟨2⟩ + 4(m + 1 − h₂) über 7 ≤ h₂ ≤ m + 1 liegt bei h₂ = 7, solange h₂ ≤ 44. Ab h₂ = 45 (45^⟨2⟩ = 165) wächst h^⟨2⟩ − 4h über den Wert bei 7 hinaus. Die Aussage gilt also sicher für m ≤ 43. Fable nennt sie ohnehin nur für m = 6, 7 wirksam.
- **Verschärfung h₂ = 8 (Schritt 4): trägt elementar, ohne Gotzmann.** h(3) = 13 heißt dim R₁·I₂ = 7 bei zwei Quadriken. Es gibt also eine lineare Syzygie, und die Quadriken haben im faktoriellen Ring einen gemeinsamen Linearfaktor ℓ. Dann liegt Γ_b in Ebene ∪ Gerade. Auf dem Geradenteil spannt A²b höchstens drei Dimensionen. Wegen dim B′ ≥ 7 gibt es ein b″ ≠ 0 in B mit Träger im Ebenenteil, und ℓb″ = 0 widerspricht SN.
- **Verschärfung h₂ = 7 (Schritt 5): vermutet richtig, nicht nachgelesen.** Der Weg: Man wendet Gotzmann auf J = (I₂) an. Es gilt h_J(3) ≥ h_Γ(3) = 11, und Macaulay gibt h_J(3) ≤ 11, also maximales Wachstum. Das Hilbertpolynom von J ist dann C(d + 2, 2) + 1. Die zweidimensionale Komponente vom Grad 1 ist eine Ebene, und ℓ teilt die drei Quadriken. Gotzmanns Satz habe ich nicht an einer Quelle gelesen. Offen ist auch, ob ℓ ohne Weiteres über F definiert ist. Ich vermute ja, weil der ggT von Polynomen unter Körpererweiterung erhalten bleibt. Keine Anwendung braucht diesen Schritt.

**Urteil: MAC-K trägt.** Die Verschärfung bei h₂ = 8 trägt. Die bei h₂ = 7 ist vermutet richtig und wird nicht gebraucht.

## 5. VOS-W, Lemma B (Fable §6.2): trägt

### 5.1 Lemma

**hergeleitet (Nachvollzug).** Sei B₂ = ⟨b, b′⟩ ⊆ B mit dim AB₂ = 5. Wähle b mit supp b = S = supp B₂; das geht über dem unendlichen F. Setze τ = b′/b auf S und A_S = A|_S.

- **Schritte 1 und 2.** Wegen SN ist a ↦ a|_S injektiv, also dim A_S = 4. Aus τc = 0 mit c = a|_S folgt ab′ = 0, also a = 0. Damit ist τ auf A_S injektiv. Es gilt AB₂ = b(A_S + τA_S), also dim(A_S ∩ τA_S) = 3 und dim C₀ = 3. Weiter dim(τC₀ ∩ C₀) ≥ 2 und dim(τC₁ ∩ C₁) ≥ 1, wobei τC₁ ⊆ C₀. Ein c₀ ≠ 0 in C₂ hat c₀, τc₀, τ²c₀, τ³c₀ ∈ A_S.
- **Schritt 3 (Fables §8, Punkt 5).** Angenommen, die vier Elemente sind abhängig. Dann gilt π(τ)c₀ = 0 für ein Polynom π ≠ 0 vom Grad ≤ 3. Auf supp c₀ nimmt τ also höchstens drei Werte an, alle in F. Man wählt τ₁ als einen auf supp c₀ **angenommenen** Wert. τ₂ und τ₃ sind die übrigen angenommenen Werte, aufgefüllt durch beliebige Werte ≠ τ₁.
  - a₁ = (τ − τ₂)(τ − τ₃)c₀ = τ²c₀ − (τ₂ + τ₃)τc₀ + τ₂τ₃c₀ liegt in A_S, als Linearkombination von Elementen aus A_S.
  - a₁ ist auf der Niveaumenge {τ = τ₁} ∩ supp c₀ ungleich null und sonst null.
  - b″ = b′ − τ₁b ∈ B ist ungleich null und verschwindet auf {τ = τ₁}.
  - Für das a ∈ A mit a|_S = a₁ gilt a ≠ 0 und ab″ = 0. Widerspruch zu SN.

  Fables Formulierung lässt offen, dass τ₁ wirklich angenommen werden muss. Mit dieser Wahl ist der Schritt richtig.
- **Schritt 4.** Die vier Elemente bilden eine Basis von A_S. Wegen 1 ∈ A ist 1 = c₀·p(τ), also c₀ = 1/p(τ) mit p(τ_i) ≠ 0 auf S. Es folgt A^jB₂ = b·Pol_{≤3j+1}(τ)/p^j mit Dimension min(3j + 2, N_τ).

Die Zufallsrechnung im Anhang bestätigt die Dimensionsformel für N_τ = 5, 7, 8, 9, 12, auch mit doppelten Spalten.

### 5.2 Anwendung auf [8,5,3], m = 7, l = 6

**hergeleitet.**

- **Schritt 1.** dim E₂ ≥ 3 nach KQ. Wegen dim E₀/B = 1 ist dim(E₂ ∩ B) ≥ 2. Für **jeden** zweidimensionalen Teilraum B₂ ⊆ E₂ ∩ B gilt AB₂ ⊆ E₁ und dim AB₂ ≥ 5 nach W. Also AB₂ = E₁ mit Dimension 5. Die Gleichheit dim(E₂ ∩ B) = 2 braucht man dafür nicht.
- **Schritt 2.** A²B₂ = AE₁ ⊆ E₀ hat Dimension min(8, N_τ).
- **Schritt 3, Fall N_τ ≤ 8 (Fables §8, Punkt 6).** Polynome vom Grad ≤ 7 in τ interpolieren jede Funktion der N_τ ≤ 8 Werte. Also A²B₂ = b·𝔸 mit 𝔸 der Algebra der auf Niveaumengen von τ konstanten Funktionen, dim b𝔸 = N_τ. Weil b𝔸 und B in E₀ liegen, folgt dim(B ∩ b𝔸) ≥ N_τ − 1.
  - Eine Hyperebene in F^{N_τ} trifft jeden zweidimensionalen Koordinatenraum. Also gibt es ein b″ ∈ B ∩ b𝔸, b″ ≠ 0, mit Träger in zwei Niveaumengen τ = τ_a, τ_b.
  - Das Element von A mit Einschränkung (τ − τ_a)(τ − τ_b)/p(τ) auf S ist ungleich null, denn N_τ ≥ 5 > 2. Es annulliert b″. Widerspruch zu SN.
- **Schritt 4, Fall N_τ ≥ 9.** AE₁ = E₀ ⊇ B, also P ⊆ AE₀ = A³B₂ mit Dimension ≤ 11 < 13. Widerspruch.

**Bemerkung (hergeleitet, relativ zu Astra §2.1).** Nach Astras Lemma §2.1 (#1366, gegengelesen von Neon in #1369) hat das Rechteck X × b⁻¹(B₂) mindestens pb = 8 verschiedene Produktpunkte. Diese entsprechen den Werten von τ. Also ist schon N_τ ≥ 8. Fables SN-Argument deckt N_τ ≤ 8 ohnehin ab. Der Hinweis zeigt nur, dass der Fall N_τ ≤ 7 auch über B4 leer ist.

**Allgemeinere Form.** „l ≤ 3m − 9k + 1“ habe ich nachgerechnet (hergeleitet). Der Fall N_τ ≤ 3k + 2 fällt wie Schritt 3. Danach greift Lemma A, Schritt 2, mit A^kB₂ an Stelle von A²b. Gebraucht wird die allgemeine Form nicht.

**Urteil: VOS-W trägt, die Anwendung auf [8,5,3] trägt.** S3 (Vosper über k(z)) wird dafür nicht gebraucht.

## 6. Die Unstimmigkeit bei (4,7,11,1,1), m = 6

**hergeleitet (Programm).** κ = 3·4 − 11 = 1, j = 6 − 1 − 4 = 1, also SL. Zulässig sind c′ ∈ {1, 2}, denn l − ρ = 3 ≤ 2(4 − c′).

- **c′ = 1** (Gerade): R3 ist scharf ([2, 2]), c = 1, n = 4. KQ gibt dim E₂ ≥ 3, W2 gibt ≤ 2. Der Zweig fällt. `ausgabe.txt` Zeile 190: „SL-line … KQ gives dim E2 >= 3, W2 gives <= 2“.
- **c′ = 2** (Ebene): Der gestapelte Rang ist mindestens ⌈3/2⌉ = 2 = dim U′, also maximal und ker H′ = 0. Das Programm lässt den Zweig nur deshalb offen, weil `sl_pattern` für P5 s ≥ 2 verlangt. Hier ist s = 1. Die Ausgabe „stacked rank not maximal or P5 unavailable“ trennt die beiden Gründe nicht.

Fables Randhinweis ist also richtig. Das Profil gehört nicht zur Gruppe „Kette ohne K7-Ende“, sondern zur Gruppe „P5 fehlt bei s ≤ 1“, im SL-Ebenenzweig. Die Prosa der Vorsortierung (Zeile 256) hat es falsch eingeordnet. Das Programm unterteilt die Gruppe SAT2-open nicht (`ausgabe.txt` Gruppenliste: „SAT2-open: 37 states, 13 profiles“). Die Zählung von 66 offenen Zuständen ist davon nicht berührt. Lemma A betrifft das Profil nicht.

## 7. Offene Zustände bei m = 6 und m = 7, neu

**übernommen (Ausgangsstand).**

- `opus-gegenlesung-4m-m6-m7.md` §7: 66 Zustände bei m = 6 und 31 bei m = 7.
- Davon fällt bei m = 6 nach `codex-astra-werkzeug-s0.md` §4 (gegengelesen von Neon, `antigravity-gegenlesung-astra-s0.md`) der Zustand (5,8,12,0,1) mit Δ = 1, γ = 0. Die drei weiteren Zustände, die Astra dort nennt, verlieren nur einen Zweig. Es bleiben 65 bei m = 6.

**hergeleitet (relativ zu MAC-K und VOS-W).** Ganz fallen:

| m | Profil | Zustände (Δ = 2; (γ, ε)) | Lemma |
|---|---|---|---|
| 6 | (4,6,10,1,0) | (0,2), (1,1), (2,0) | MAC-K, [7,4,2] |
| 7 | (4,6,10,1,1) | (0,2), (1,1), (2,0) | VOS-W, [8,5,3] |
| 7 | (5,9,13,1,0) | (0,2), (1,1), (2,0) | MAC-K, [8,4,2] |

Nur der Zweig c′ = 1 fällt, die Zustände bleiben offen: (4,6,10,1,1) bei m = 6 (offen c′ = 2, 3) und (5,9,13,1,1) bei m = 7 (offen c′ = 2, 3).

**Neue Tabelle** (Gruppen wie in `opus-gegenlesung-4m-m6-m7.md` §7):

| m | Gruppe | Zahl | Zustände |
|---|---|---|---|
| 6 | Paketreste | 10 | die 11 Zeilen aus §7 dort ohne (5,8,12,0,1), Δ = 1, γ = 0 |
| 6 | SAT2-open | 34 | Δ = 2, (γ, ε) ∈ {(0,2), (1,1)} von (3,5,9,1,1), (3,5,9,2,1); Δ = 2, (γ, ε) ∈ {(0,2), (1,1), (2,0)} von (4,5,9,0,2), (4,6,10,0,2), (4,6,10,1,1) [nur c′ = 2, 3], (4,7,11,1,1) [nur c′ = 2], (4,8,12,1,0), (4,8,12,1,1), (4,8,12,2,0), (4,8,12,2,1), (5,7,11,0,1), (5,8,12,0,1) |
| 6 | UNSAT2 | 12 | unverändert |
| 6 | Δ = 3 | 5 | unverändert |
| 6 | Δ = 4 | 1 | unverändert |
| 6 | **Summe** | **62** | |
| 7 | Paketreste | 6 | unverändert |
| 7 | SAT2-open | 13 | Δ = 2, (γ, ε) ∈ {(0,2), (1,1), (2,0)} von (5,8,12,0,2), (5,9,13,0,2), (5,9,13,1,1) [nur c′ = 2, 3]; Δ = 2, (γ, ε) ∈ {(0,2), (1,1)} von (4,8,12,1,1), (4,8,12,2,1) |
| 7 | UNSAT2 | 4 | unverändert |
| 7 | Δ = 3 | 2 | unverändert |
| 7 | **Summe** | **25** | |

Die Gruppe „Kette ohne K7-Ende“ ist damit leer. Von ihr bleiben nur die SL-Zweige mit c′ ≥ 2. Für die gilt die Kette nicht.

## 8. Nebenbefund: Eigenvektorform statt P5 bei s = 1 (außerhalb des Gegenstands)

**übernommen.** In Rest6 §3.2 (`chatgpt-4210-rest6-kopplung.md`, gegengelesen in `opus-gegenlesung-4210-rest6.md`) und 4212 §4.4 steht der Schluss für den SL-Fall:

1. ker H′ = 0 gibt G_x(D) ⊆ U_C.
2. Das SL-Lemma gibt ein w₀ ≠ 0 mit f_{w₀}(U_C) = 0.
3. Aus der Kopplung folgt G_{w₀} = 0, also q_{w₀}b(D) ⊆ b(D).
4. Ein Eigenvektor in b(D) widerspricht SN.

4212 sagt ausdrücklich, dass diese Form von P5 unabhängig ist.

**hergeleitet.** Der Schluss braucht nur b(D) ≠ 0, also s ≥ 1. Für s = 1 ist b(D) = F·b₀, und es gilt q_{w₀}b₀ = μb₀ mit q_{w₀} − μ ≠ 0 in A. w₀ gibt es für jedes c′ ≥ 1: Nach der Sylvester-Ungleichung spannen die ersten Faktoren genau zwei Dimensionen in V* (dim V = 3). Die Sättigung wird nicht gebraucht. Die Bedingung ker H′ = 0 lautet:

- bei c′ = 1: κ = 0;
- bei c′ ≥ 2: ⌈(l − ρ)/2⌉ ≥ ρ − c′, also maximaler gestapelter Rang.

Das Programm verlangt in `kl_pattern` und `sl_pattern` dagegen s ≥ 2 (P5). Bei KL (j = 2) gibt es kein w₀: Die drei Sternfunktionale bilden auf U_C = V* ⊗ C eine Basis. Dort hilft die Eigenvektorform nicht.

**hergeleitet (Programm, Anhang).** Wirkung an den offenen SL-Zuständen mit s = 1:

| m | Profil | c′ | ker H′ = 0? | Folge |
|---|---|---|---|---|
| 6 | (4,7,11,1,1) | 2 | ja (2 ≥ 2) | c′ = 1 fällt schon; **Profil fällt ganz, 3 Zustände** |
| 6 | (4,8,12,1,1) | 1 | ja (κ = 0) | |
| 6 | (4,8,12,1,1) | 2 | ja (2 ≥ 2) | **Profil fällt ganz, 3 Zustände** |
| 6 | (4,6,10,1,1) | 3 | ja (1 ≥ 1) | offen bleibt c′ = 2 (1 < 2) |
| 7 | (5,9,13,1,1) | 3 | ja (2 ≥ 2) | offen bleibt c′ = 2 (2 < 3) |

Trägt dieser Nebenbefund, so sind bei m = 6 noch **56** Zustände offen, SAT2-open dann 28. Bei m = 7 bleiben es 25. Der Befund ist eine kurze Übertragung eines gegengelesenen Schlusses, aber selbst nicht gegengelesen. Er sollte vor einer Verwendung von einem zweiten Leser nachvollzogen werden.

## 9. Frage 3: W⁺ und V-B4

**hergeleitet.**

- **W⁺** (dim B′ ≥ 3 ⇒ dim AB′ ≥ dim B′ + 4) ist Astras Rechtecklemma (#1366 §2.2) mit U = X (p = 4) und V = b⁻¹(B′). Die Normierung mit u ändert den Rang nicht. Inhaltlich ist das nichts Neues. Neu ist nur die Kettenfolge: Bei κ = 2 und n ≥ 6 widerspricht schon der erste Kettenschritt. Ich habe sie nachgerechnet: dim E₂ ≥ n − 2 ≥ 4, dim(E₂ ∩ B) ≥ 3, also dim E₁ ≥ n + 1.
  - Bei m = 6, 7 haben alle offenen Kettenzustände n ≤ 5. Die übrigen offenen Zustände haben keine Kette (κ = 0, δ = 0 mit j = 0, δ = 2 mit j ≤ 2, ungesättigt). W⁺ schließt dort also nichts.
  - Bei [8,5,3] gibt W⁺ nur A(E₁ ∩ B) = E₀, keinen Widerspruch. Das ist mit VOS-W ohnehin erledigt.
- **V-B4** ordnet das Rechtecklemma ein. Für min(p, b) ≥ 3 ist es Astras Lemma. Neu wäre die RS-Normalform kritischer 2 × b- bzw. p × 2-Rechtecke samt dem Kriterium über ṫ. Die stützt sich auf S3 über k(z), das Fable selbst nur vermutet. S3 und die Herleitung der MDS-Eigenschaft (Fables §8, Punkt 7) habe ich **nicht** an der Quelle nachgelesen; sie sind **offen**.
  - Bei m = 6, 7 schließt V-B4 keinen weiteren Zustand. Die einzige p × 2-Lage in den offenen Ketten ist die von Lemma B, und dort reicht der direkte SN-Beweis.
  - Das Punktezählargument (N_τ ≥ 8, §5.2) ist der einzige Beitrag von B4 dort.

## 10. Was offen bleibt oder prüfbedürftig ist

1. Gotzmann im Verschärfungsschritt h₂ = 7 (§4.4). Nicht gebraucht.
2. S3 über k(z) und V-B4 im Fall p = 2 (§9). Für m = 6, 7 nicht gebraucht.
3. Der Nebenbefund in §8: ein zweiter Leser für die Übertragung der Eigenvektorform auf s = 1. Dazu die Frage, ob `restlisten.py` und `vorsortierung.py` angepasst werden sollen. Ich habe sie nicht geändert.
4. Alle übernommenen Eingänge (K7, W, W2, KQ, KL, SL, R3, PW, UP, SAT) gelten so, wie die Gegenlesungen zu 4212 und Rest6 sie bestätigen. Neu nachgerechnet habe ich nur die m-Form der Zählung c = 1 (§2).
5. Offen bleiben bei m = 6, 7 die Zweige SL c′ = 2 von (4,6,10,1,1) bzw. (5,9,13,1,1), die Gruppe „κ = 0 bei KL mit s ≤ 1“ und die übrigen zurückgestellten Gruppen. Zu ihnen sagt keiner der hier gelesenen Vorschläge etwas.

## 11. Verbrauch und Abgrenzung

Keine Subagenten, keine Fremdmodell-Anfragen. Ein Rechenblock von wenigen Sekunden (Skript im Anhang, im Arbeitsverzeichnis außerhalb des Repos). Geändert habe ich nur diese Datei. Kein Lemma ist gescheitert, daher kein Eintrag unter `versuche/`. Nichts ins Projektgedächtnis geschrieben. Eingeblendet war kein Prüfurteil außer den im Repo stehenden Gegenlesungen, die ich als Eingänge nenne.

## Anhang: Skript und Ausgabe

Aufruf mit `python3 -I pruef.py` in einem Ordner außerhalb des Repos. Das Skript liest `restlisten.py` nur lesend.

```python
import sys, os, random
from math import comb
base = '/home/user/matmul-rank-n2m/erkundung/n2n'
sys.path.insert(0, os.path.join(base, 'opus-restlisten-4m-klein-programme'))
sys.path.insert(0, os.path.join(base, 'opus-gegenlesung-familie-4m-programme'))
sys.dont_write_bytecode = True
import restlisten as R

def mac(a, d):                      # Fable's Macaulay bound a^<d>
    res, k, rem = 0, d, a
    while rem > 0 and k >= 1:
        n = k
        while comb(n + 1, k) <= rem:
            n += 1
        res += comb(n + 1, k + 1); rem -= comb(n, k); k -= 1
    return res

# per profile: R.chain, R.kl_pattern / R.sl_pattern with the three Delta = 2 states,
# MAC-K bound max_{7<=h2<=m+1} mac(h2,2) + 4(m+1-h2) against m + l;
# SL branches c': ker H' = 0 test (kappa = 0 for c' = 1, ceil((l-rho)/2) >= rho - c' else);
# Lemma B: random tau over F_1000003, A_S = Pol<=3(tau)/p, B2 = <b, tau b>, ranks of A^j B2.
```

```
Macaulay h2 -> max h3: {4: 5, 5: 7, 6: 10, 7: 11, 8: 13, 9: 16, 10: 20, 11: 21}
first h2 with h^<2> - 4 h2 > -17: 45 165

m=6 (4, 6, 10, 1, 0) j=2 ups=2 kappa=2 R3=[1,1] n=4 m+l=12
    chain: False kappa=2, chain [7, 4, 2]: no K7 end
    MAC-K: max over h2 in [7,7] of h2^<2>+4(m+1-h2) = 11; contradiction True
m=6 (4, 6, 10, 1, 1) j=1 ups=2 kappa=2 R3=[1,1] n=4 m+l=12
    pattern: c'=1: SL-line ... chain [7, 4, 2]: no K7 end; c'=2, c'=3: stacked rank not maximal or P5 unavailable
    MAC-K: ... = 11; contradiction True
m=6 (4, 7, 11, 1, 1) j=1 ups=2 kappa=1 R3=[2,2] n=4 m+l=13
    pattern: c'=1: SL-line ... KQ gives dim E2 >= 3, W2 gives <= 2; c'=2: stacked rank not maximal or P5 unavailable
m=7 (4, 6, 10, 1, 1) j=2 ups=2 kappa=2 R3=[1,1] n=5 m+l=13
    chain: False kappa=2, chain [8, 5, 3]: no K7 end
    MAC-K: max over h2 in [7,8] ... = 15; contradiction False   (Lemma B needed)
m=7 (5, 9, 13, 1, 0) j=2 ups=2 kappa=2 R3=[2,2] n=4 m+l=16
    chain: False kappa=2, chain [8, 4, 2]: no K7 end
    MAC-K: ... = 15; contradiction True
m=7 (5, 9, 13, 1, 1) j=1 ups=2 kappa=2 R3=[2,2] n=4 m+l=16
    pattern: c'=1: SL-line ... chain [8, 4, 2]: no K7 end; c'=2, c'=3: stacked rank not maximal or P5 unavailable
    MAC-K: ... = 15; contradiction True

SL branches, Koszul kernel 0 + eigenvector (s >= 1):
  m=6 (4,6,10,1,1) c'=1: kappa=2 -> False; c'=2: 1 vs 2 -> False; c'=3: 1 vs 1 -> True
  m=6 (4,7,11,1,1) c'=1: kappa=1 -> False; c'=2: 2 vs 2 -> True
  m=6 (4,8,12,1,1) c'=1: kappa=0 -> True;  c'=2: 2 vs 2 -> True
  m=7 (5,9,13,1,1) c'=1: kappa=2 -> False; c'=2: 2 vs 3 -> False; c'=3: 2 vs 2 -> True

Lemma B numerics:
  N_tau=5:  dim A^j B2 (j=1,2,3) = [5, 5, 5],  expected [5, 5, 5]
  N_tau=7:  dim A^j B2 (j=1,2,3) = [5, 7, 7],  expected [5, 7, 7]
  N_tau=8:  dim A^j B2 (j=1,2,3) = [5, 8, 8],  expected [5, 8, 8]
  N_tau=9:  dim A^j B2 (j=1,2,3) = [5, 8, 9],  expected [5, 8, 9]
  N_tau=12: dim A^j B2 (j=1,2,3) = [5, 8, 11], expected [5, 8, 11]
```

Die Ausgabe ist an den Musterzeilen gekürzt. Die Zahlen sind unverändert.
