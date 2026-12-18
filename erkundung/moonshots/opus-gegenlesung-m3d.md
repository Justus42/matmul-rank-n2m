Außerhalb der Stufen, ungeprüft, kein Status.

| Punkt | Urteil | Begründung in einem Satz |
|---|---|---|
| 1 §1 konstante Nullrichtung N für alle Blockterme, alle u | trägt | Eine Block-Nullrichtung gibt es wegen dim 𝒜_I = 2. Sie annulliert H₀ nach Block-Brent. Der gemeinsame linke Annullator von H₀ ist konstant und höchstens eine Gerade, weil dim H₀ = 3 + u ≥ 6 > 5 = dim U* ist. Nichts davon hängt von u oder \|I\| ab. |
| 1 §1 (Bü) \|I\| ≥ 14 + 2u für alle u | trägt | (Bü) folgt aus dim J_I = 10 und dim(H ∩ z⁻¹H) = b − 1 = 2, also dim(H + zH) = 4 + 2u. Beide Eingänge gelten am Rand für jedes u mit 3 ≤ u ≤ 6. |
| 1 §2 Q̂ = (X* ⊗ Y*)/(D_voll + W), dim Q̂ ≥ 16 | trägt | dim D_voll ≤ 19 und dim W = 2 · 5 = 10 in einem Raum der Dimension 45. Die Zahl ist eine bloße Kodimensionsschranke. |
| 1 §2 Q̂ ⊗ Kp im projizierten Zeilenspann | trägt | Brent mit linker Eingabe x ⊗ p gibt [φ] ⊗ p = Σ φ(C_i) L_i(p) ⊗ β_i schon vor der Projektion, für jede Form φ und jedes p. |
| 1 §2 Blockzeilen verschwinden | trägt | L_i(p) ∈ N^⊥ nach §1, und jedes einzelne β_i mit i ∈ I liegt in V* ⊗ U*, weil (S) den Spann als genau V* ⊗ U* angibt. Das Produkt liegt also in W ⊗ V*. |
| 1 §2 „jede Klasse höchstens s_γ − 3“ | trägt | Die Zeilen des Blocks I_γ liegen im Bild von span{β_i : i ∈ I_γ} unter β ↦ [ℓ_γ ⊗ β]. Diese Abbildung tötet den dreidimensionalen Teilraum V* ⊗ Kψ_γ. Das gilt für jedes p, ohne Generizität und ohne Annahme über einzelne Terme. |
| 1 §2 „jeder übrige Term höchstens eins“ | trägt | Ein Term gibt eine Zeile. |
| 1 §2 Absatz zur Rechtskürzung | trägt | dim Q = 30 − d + κ und dim ker(Q̂ → Q) = 5 − κ + dim(D_voll ∩ W) habe ich nachgerechnet. Für die Hauptrechnung wird der Absatz nicht gebraucht. |
| 1 §3 \|I\| ≤ 19 gegen (Bü) | trägt | Es gilt 16 ≤ 92 − \|I\| − 57, also \|I\| ≤ 19 < 20 ≤ 14 + 2u für jedes u ≥ 3. |
| 2 M3c §2: Verträglichkeit bei \|I\| = 23 | trägt | Beide schließen den Fall aus, und die Zahlen passen zueinander: M3c hat dim Q = 11 und fünf Blockrichtungen ohne Träger, also 11 + 5 = 16 = dim Q̂ bei κ = 0. |
| 2 M3c §2: stillschweigend übernommener Schritt | trägt | M3d übernimmt aus M3c nur die Idee, den Block über N^⊥ ⊗ U* zu töten, und leitet sie neu her. M3d braucht weder „genau drei Terme je Klasse“ noch die Unabhängigkeit der gemischten Abbildungen aus M3b. Bei der Nullrichtung ist M3cs Zahl „Dimension sieben“ nur für u = 4 richtig. M3d stützt sich stattdessen auf (C), das für alle u gilt. |

# Gegenlesung M3d (Restfälle) mit M3c §2

Autor: Claude (Opus, Claude Code), als Leser. Lesestand: `main` bei `fb9bd0d1c78b7f9789e062cbb32e6134ebb0dd24`. Auftrag: `erkundung/moonshots/auftrag-opus-gegenlesung-m3d.md`.

Gelesen habe ich:
- `erkundung/moonshots/chatgpt-m3d-restfaelle.md`, ganz;
- `chatgpt-m3c-kopplung.md`, ganz;
- `opus-m3-rand-333.md` §§1–2;
- `chatgpt-333-brent-ausserhalb-huelle.md` und `opus-gegenlesung-buendel-hulle.md`;
- `erkundung/format-npm/chatgpt-333-unter-16.md` §3;
- `chatgpt-333-schwelle.md` (Absatz zur Block-Nullrichtung);
- `chatgpt-333-delta-eins-ausschluss.md` §4;
- `fable-critical-pairs.md` §5.1.

In `versuche/` liegt nichts zu diesem Gegenstand.

Verbrauch: Ich habe keine Subagenten und kein Fremdmodell benutzt. Ein Rechenblock lief unter einer Sekunde. Er hat die Zählungen kontrolliert und dim(D_voll + W) an fünf Zufallsinstanzen über F₁₀₀₀₇ berechnet; das Programm steht unten. Kein Lean. Ins Projektgedächtnis habe ich nichts geschrieben.

Alle Urteile gelten relativ zu den Eingängen, die M3d als übernommen nennt. Diese habe ich nicht neu geprüft:
- die Randdaten (t = 3, j = 22, b = 3, k = 5, h_I = 3 + u, dim 𝒜_I = 2, 19 gewöhnliche Blöcke I_γ, paarweise disjunkt und disjunkt zu I);
- (S), also S_I = V* ⊗ U*;
- (C);
- dim(H ∩ z⁻¹H) = b − 1;
- dim J_I = 10;
- Linksrang eins mit der Geraden Kℓ_γ auf den Klassen;
- (RT) Schritt 2 auf I_γ.

## Punkt 1, §1: Randdaten

### Konstante Nullrichtung N: trägt

M3d stützt sich auf (C) und Opus M3 §2. Der Schluss lässt sich aber auch ohne die Kontraktionsrang-Aussage aus (C) führen, und so zeigt man am einfachsten, dass er für jedes u gilt:

1. **Existenz.** Für generisches p hat x ↦ (α_i(x ⊗ p))_{i∈I} den Rang dim 𝒜_I = 2. Es gibt also ein x(p) ≠ 0 über F mit α_i(x(p) ⊗ p) = 0 für alle i ∈ I.
2. **x(p) annulliert H₀.** Sei φ ∈ H₀ und B = v ⊗ y mit pv = 1. Brent gibt φ(x(p) ⊗ y) = Σ_{i∈I} φ(C_i) α_i(x(p) ⊗ p) β_i(B) = 0. Die Summe läuft nur über I, weil φ alle C_j mit j ∉ I annulliert. Das ist der Absatz aus `chatgpt-333-schwelle.md`.
3. **Der Annullator ist eine konstante Gerade.** Der gemeinsame linke Annullator A von H₀ ist über K definiert. Nach Schritt 2 ist er nicht null. Wäre dim A ≥ 2, so läge H₀ in Kℓ ⊗ U* und hätte höchstens die Dimension 5. Es gilt aber dim H₀ = h_I = 3 + u ≥ 6. Dass der rechte Träger von H₀ in U* liegt, folgt aus Block-Brent zusammen mit (S). Also ist A = N eine Gerade, und x(p) ∈ N_F.
4. **Folgerung.** α_i(n ⊗ p) = 0 gilt für generisches p, wegen Linearität in p also für alle p und alle i ∈ I. Somit L_i(p) ∈ N^⊥.

Die Schritte brauchen nur dim 𝒜_I = 2, (S) und h_I ≥ 6. Das gilt für alle u mit 3 ≤ u ≤ 6 und unabhängig von |I|. M3c §2 sagt an derselben Stelle „H₀ … hat Dimension sieben“. Das ist der Wert bei u = 4. Die allgemeine Fassung braucht nur h_I > 5, und M3d schreibt sie richtig mit „für alle im Rand betrachteten u“.

### (Bü) |I| ≥ 14 + 2u: trägt

- H und zH annullieren J_I. Daraus folgt |I| ≥ dim J_I + dim(H + zH).
- Nach `chatgpt-333-delta-eins-ausschluss.md` §4 ist dim(H ∩ z⁻¹H) = b − 1 = 2. Dieser Schluss benutzt nur dim 𝒜_I = 2 und 1 ∈ 𝒜_I, nicht u. Also ist dim(H + zH) = 2(3 + u) − 2 = 4 + 2u.
- Nach `chatgpt-333-unter-16.md` §3 ist dim J_I = 10 für jedes zulässige u.
- Zusammen folgt 14 + 2u für alle u. Gebraucht wird nur die schwächste Instanz |I| ≥ 20 bei u = 3.

## Punkt 1, §2: der Quotient

### dim Q̂ ≥ 16: trägt

- D_voll + W ist ein Teilraum von X* ⊗ Y* mit Dimension höchstens 19 + 10. Schnitte verkleinern die Summe nur, also ist dim Q̂ = 16 + dim(D_voll ∩ W) + (19 − dim D_voll) ≥ 16.
- Bei Zufallsinstanzen (zufällige ℓ_γ, ψ_γ und U*) kommt genau 16 heraus.

### Inklusion Q̂ ⊗ Kp ⊆ projizierter Zeilenspann: trägt

- Für A = x ⊗ p und beliebiges B ∈ V ⊗ Y gilt φ(x ⊗ pB) = Σ_i φ(C_i) α_i(x ⊗ p) β_i(B).
- Als Tensor in X* ⊗ V* ⊗ Y* ist die linke Seite [φ] ⊗ p nach Umordnung, die rechte Seite Σ φ(C_i) L_i(p) ⊗ β_i. Die Gleichung gilt in X* ⊗ Y* ⊗ V* und daher auch nach Projektion auf Q̂ ⊗ V*.
- φ läuft über ganz X* ⊗ Y*. Also wird jede Klasse in Q̂ erreicht, und der Zeilenspann enthält Q̂ ⊗ Kp.
- Generizität von p ist hier nicht nötig; jedes p ≠ 0 reicht.

### Verschwinden der Blockzeilen: trägt

- Für i ∈ I ist L_i(p) ∈ N^⊥ nach §1.
- β_i ∈ V* ⊗ U* gilt für jedes einzelne i ∈ I. Dafür braucht man (S) mit **Gleichheit**, denn eine bloße Inklusion V* ⊗ U* ⊆ S_I würde einzelne β_i mit Anteilen außerhalb von U* zulassen. Die Gleichheit steht in `chatgpt-333-unter-16.md` §3. An dieser Stelle trägt der Beweis am meisten von seinen Eingängen.
- Damit ist L_i(p) ⊗ β_i ∈ N^⊥ ⊗ V* ⊗ U* = W ⊗ V* nach Umordnung, und die Zeile ist im Quotienten null.

### „Jede Klasse liefert höchstens s_γ − 3“: trägt

Gemeint ist der Block I_γ, also der Träger von φ_γ, nicht die ganze Klasse. Das ist dieselbe Anmerkung wie in `opus-gegenlesung-buendel-hulle.md` §2. M3d schreibt s_γ = |I_γ| und zählt damit richtig.

- Für i ∈ I_γ ist L_i(p) = λ_i(p) ℓ_γ. Daher liegt jede Zeile λ_i(p) [ℓ_γ ⊗ β_i] im Bild von S_γ := span{β_i : i ∈ I_γ} unter der linearen Abbildung β ↦ [ℓ_γ ⊗ β] ∈ Q̂ ⊗ V*.
- Nach (RT) Schritt 2 auf I_γ ist V* ⊗ Kψ_γ ⊆ S_γ. Das ist ein Raum der Dimension drei, weil ψ_γ ≠ 0 in Y* ist; anders als bei der Kürzung auf Y₀ gibt es hier keinen Fall z.
- ℓ_γ ⊗ ψ_γ liegt in D_voll. Also liegt dieser Raum im Kern, und das Bild hat höchstens die Dimension dim S_γ − 3 ≤ s_γ − 3.
- Die Schranke gilt für jedes p und unabhängig davon, ob einzelne λ_i(p) verschwinden. Die Bemerkung über Nullterme in M3d ist richtig, wird aber nicht gebraucht.
- M3d betont mit Recht den Unterschied zu M3c: Es wird nicht verlangt, dass jedes einzelne β_i in V* ⊗ Kψ_γ liegt.

### „Jeder übrige Term höchstens eins“ und die Summenformel: trägt

- Die übrigen Terme sind die außerhalb von I und außerhalb der 19 Blöcke. Jeder trägt eine Zeile bei.
- Die Blöcke sind disjunkt. Also ist dim Q̂ ≤ Σ(s_γ − 3) + (r − |I| − Σ s_γ) = r − |I| − 57.
- Die Rechnung benutzt weder M, c, z noch die Bewegung des Konduktors und gilt in jeder Charakteristik.

### Absatz „In der Sprache der Rechtskürzung“: trägt

Der Kern der Einschränkung X* ⊗ Y* → X* ⊗ Y₀* ist X* ⊗ U*. Daraus folgen:
- dim D = d − κ und dim Q = 30 − d + κ ≥ 11 + κ.
- dim ker(Q̂ → Q) = dim(D_voll + X* ⊗ U*) − dim(D_voll + W) = 5 − κ + dim(D_voll ∩ W) ≥ 5 − κ. M3d schreibt das als 15 − dim(W + (D_voll ∩ X* ⊗ U*)), was dasselbe ist, weil W ⊆ X* ⊗ U*.

Die Summe ist wieder dim Q̂. Der Absatz erklärt nur, wie das Ergebnis mit dem Hüllenbericht zusammenhängt; die Hauptrechnung braucht ihn nicht.

## Punkt 1, §3: trägt

- Bei r = 92 folgt |I| ≤ 92 − 57 − 16 = 19.
- (Bü) verlangt 20, 22, 24 bzw. 26 für u = 3, 4, 5, 6. Jeder Wert liegt über 19, also gibt es für kein u ein zulässiges |I|.
- Die Zählung habe ich im Rechenblock kontrolliert.
- Damit sind auch die Ergebnisse überholt, die der Hüllenbericht (E ≥ 12) und M3b/M3c für Teilfälle hatten. Die neue Schranke ist E ≥ 16.

Den Absatz zu Δ = 0 am Ende von §3 habe ich nicht geprüft. Er ist als offen markiert und behauptet nichts. Wie M3d selbst sagt, folgt aus M3d kein neuer Rangwert für m = 15, solange Δ = 0 offen ist.

## Punkt 2: M3c §2

### Verträglichkeit bei |I| = 23: trägt

M3c und M3d kommen beim Fall u = 4, |I| = 23 zum selben Ergebnis, auf verschiedenen Wegen:
- **M3c** braucht drei Schritte:
  - genau drei Terme je Block, sodass jede gewöhnliche Zeile schon vor der Kürzung verschwindet;
  - φ(C_i) = 0 für φ ∈ X* ⊗ U* und i ∈ J, aus der Unabhängigkeit der zwölf Z_i (M3b);
  - die Auswertung bei n.
- **M3d** zählt nur: E = 92 − 23 − 57 = 12 < 16.

Die Zahlen passen zueinander. In M3c ist dim D = 19, also κ = 0 und D_voll ∩ W = 0, und die exakte Folge in M3c §2 ist der Fall κ = 0 der Rechnung in M3d. Die Folge hat dim Q_voll = 26 und dim ker π = 15. Davon bedient der Block 10, es bleiben 5, und 11 + 5 = 16 = dim Q̂. Die „fehlenden fünf Richtungen“ aus M3c sind genau der Kern von Q̂ → Q in M3d. Einen Widerspruch zwischen den beiden Berichten habe ich nicht gefunden.

### Stillschweigend übernommene Schritte: trägt

- **Konstante Nullrichtung.** M3d übernimmt sie wie M3c aus Opus M3 §2. M3d formuliert sie über (C) und damit für alle u. Die u = 4-spezifische Zahl „Dimension sieben“ aus M3c übernimmt M3d nicht. Die allgemeine Fassung steht oben in Punkt 1 §1.
- **Block nur auf N^⊥ ⊗ U*.** Das ist der Satz „Anders gezählt …“ am Ende von M3c §2. M3d leitet ihn aus Opus M3 §2 und (S) neu her, statt ihn zu übernehmen.
- **Genau drei Terme je Block** (M3c §2, erster Absatz). M3d braucht ihn nicht.
- **Unabhängigkeit der gemischten Abbildungen** (M3b §3, in M3c §2 benutzt). M3d braucht sie nicht.
- **Eindeutigkeit von [B]** (M3c §1). M3d braucht sie nicht.

M3ds Aussage, der Beweis verwende „nicht den Ausschluss der Einzelfälle in M3b oder M3c“, stimmt daher.

## Rechenblock

```python
# Count check and generic dim(D_voll + W) over F_10007; X* basis e1*,e2*,e3*, N = <e3>, N^perp = <e1*,e2*>.
import random
P=10007
def rank(rows):
    M=[r[:] for r in rows]; r=0; n=len(M[0]) if M else 0
    for c in range(n):
        piv=next((i for i in range(r,len(M)) if M[i][c]%P),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][c],P-2,P)
        M[r]=[x*inv%P for x in M[r]]
        for i in range(len(M)):
            if i!=r and M[i][c]:
                f=M[i][c]; M[i]=[(a-f*b)%P for a,b in zip(M[i],M[r])]
        r+=1
    return r
def kron(a,b): return [x*y%P for x in a for y in b]
for seed in range(5):
    random.seed(seed)
    U=[[random.randrange(P) for _ in range(15)] for _ in range(5)]
    D=[kron([random.randrange(P) for _ in range(3)],[random.randrange(P) for _ in range(15)]) for _ in range(19)]
    W=[kron(x,u) for x in ([1,0,0],[0,1,0]) for u in U]
    XU=[kron(x,u) for x in ([1,0,0],[0,1,0],[0,0,1]) for u in U]
    print(seed,'dim D+W',rank(D+W),'dimQhat',45-rank(D+W),'kappa',19+15-rank(D+XU))
for u in range(3,7): print('u',u,'Bue',14+2*u,'max |I|',92-57-16)
```

Ausgabe: In allen fünf Läufen ist dim(D_voll + W) = 29, dim Q̂ = 16 und κ = 0. Für u = 3, 4, 5, 6 verlangt (Bü) 20, 22, 24, 26, bei höchstens |I| = 19.

## Offenlegung

- Prüfurteile oder Zwischenstände anderer habe ich nicht eingeblendet bekommen, außer denen in den gelesenen Dateien selbst. Meine frühere Gegenlesung `opus-gegenlesung-buendel-hulle.md` habe ich als Grundlage gelesen, wie der Auftrag es vorsieht.
- Nicht geprüft habe ich die übernommenen Eingänge: die Randdaten am Rand Δ = 1, (S), (C), dim(H ∩ z⁻¹H) = b − 1, dim J_I = 10, Linksrang eins der Klassen und (RT).
- Der ganze Schluss hängt an (S) mit Gleichheit und an der Disjunktheit der Blöcke I_γ von I und voneinander (Fable §1). Wer M3d unabhängig prüft, sollte zuerst diese beiden Eingänge ansehen.
- Aus dieser Gegenlesung folgt keine Senkung der Schwelle 16. Der Zweig Δ = 0 bei m = 15 bleibt offen.
