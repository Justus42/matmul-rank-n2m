Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Familie ⟨4,2,m⟩, R ≥ 6m + 3 ab m = 16

Gelesen: `erkundung/n2n/chatgpt-familie-4m-einheitlich.md` (ChatGPT, Lesestand `752652eb…`, Merge #1290), vollständig.

**übernommen (ChatGPT):** Für jeden Körper und jedes m ≥ 16 gilt R(⟨4,2,m⟩) ≥ 6m + 3. Es gibt keine Annahme über den inneren Rückkehrkern D₀ und keine Profilaufzählung. Der Beweis benutzt weder (HK) noch die Brücke G11/G12. Tragend sind drei Schritte:

1. **Lemma 1:** Ab m = 15 gilt s ≥ 2 und Schlupf υ ≤ 2. Der Beweis läuft über die Zahlbedingungen mit zwei Defekten a = ρ − t, b = 2t − q₀ und vier Fälle für δ.
2. **(PZ+_m) mit Lemma 2:** Die Hüllenargumente aus Schlupf zwei (§3) gelten in m-Form. Lemma 2 wählt eine konstante Zweierscheibe mit Hüllenzuwachs ε ≤ Δ − γ ≤ υ. Bei Δ ≤ 1 ist ε = 0, bei Δ = 0 ist R_z konstant.
3. **(FAM):** Behält man den echten Schlupf in beiden Schranken, folgt 2m ≤ 32 − 5δ + υ. Das schließt m ≥ 18 aus. Für m = 17 und 16 bleiben Gleichheitslagen, die von Hand fallen.

Offen bleiben m = 11 bis 15. Der Bericht nennt bei m = 15 das Profil (8, 17, 21, 0, 7), das seine groben Schranken erfüllt.

**nachgerechnet (Begleitchat, von Hand, ohne Programm):**

- (Lmin) aus q₀ ≤ 2t und h = l + 6 − υ ≥ 2ρ + δ + t: stimmt.
- Die vier Zeilen von (AB) aus (ZB): stimmen. Die Fallunterscheidung δ = 0, 1, 2, 3 unter υ ≥ 3: stimmt in jedem Fall.
- Der Schluss s ≤ 1 ⟹ m ≤ 14: stimmt.
- (FAM) aus (Lmin) und l ≤ 5ρ − 2m + 4ε mit ε ≤ υ: stimmt. Ebenso ρ ≥ m − 6 + δ − υ und l ≥ 3m − 30 + 5δ − υ.
- m = 17: δ = 0, υ = 2, ρ = 9, l = 19, t = 5. (C+) verlangt 20 ≤ 19. Stimmt.
- m = 16: δ = 0 und ρ = 10 − υ, l = 18 − υ, q₀ = 8, t = 4 in allen drei Fällen. υ = 2 scheitert an (C+) mit 16 ≤ 15. υ = 1 scheitert an l ≤ 13 bei ε = 0. υ = 0 scheitert an der strikten Wurzelschranke 30 < 30. Alle Zahlen stimmen.

Nicht geprüft habe ich die Herleitung von (PZ+-a), (RH) mit Striktheit, (BLOCK), RP links, die statische Restriktion und Lemma 2. Davon hängt der Satz ab. Bei m = 16 tragen die strikte Wurzelschranke (Fall υ = 0) und der Zusatz ε = 0 in Lemma 2 (Fall υ = 1) je einen ganzen Fall.

**Einordnung:** Die Bestandsaufnahme von Opus (#1289) hatte dasselbe Ergebnis nur gerechnet, bis m = 200, und ohne (HK) erst ab m = 16. Jetzt liegt dafür ein Prosa-Beweis vor, der für alle m gilt. Ist er richtig, ist ⟨4,2,m⟩ bis auf endlich viele m ein Yang-+-2-Satz: bei m = 10 und ab m = 16 gilt R ≥ 6m + 3, offen sind m = 6 bis 9 und 11 bis 15. Ein Lean-Beweis ist nicht in Sicht. Die Hüllenargumente brauchen den linearen Kneser-Satz. Den Satz würde man als Hypothese mitführen.

**Nächster Schritt:** Gegenlesung durch Opus (`erkundung/n2n/auftrag-opus-gegenlesung-familie-4m.md`), dazu eine Neuzählung der Restprofile für m = 11 bis 15 mit genau den Bedingungen des Berichts. Danach entscheidet sich, ob ein kleiner Auftrag die Lücke 11 bis 15 verkleinert.

## Nachtrag 15.12.2026, 20:30: Gegenlesung

**Opus** (`opus-gegenlesung-familie-4m.md`, #1295): trägt. Bei keinem der sechs Prüfpunkte fand Opus eine Lücke. Eine Reparatur war nicht nötig, es gibt sieben Präzisierungen. Die Bausteine, die ich nicht geprüft hatte, sind damit gelesen: (RH) mit Striktheit, (PZ+-a), BLOCK, RP links und Lemma 2 mit beiden Zusätzen. Kein benutzter Eingang hängt an m = 10 oder an D₀. Als Werkzeuge gehen allgemeine Teile von G18 und G19 ein, ihre Profillisten nicht.
**Restzählung** (Programm `opus-gegenlesung-familie-4m-programme/zaehlung.py`): Mit genau den Bedingungen des Berichts bleiben bei m = 11, …, 15 noch 32, 19, 8, 4 und 1 Profile. Bei m = 16 bis 40 bleibt nichts. Die Spalte „roh“ aus der Bestandsaufnahme ist jeweils eine Teilmenge davon. Bei m = 15 bleibt in jeder Variante nur (8, 17, 21, 0, 7) mit υ = 2.
**Stand:** R(⟨4,2,m⟩) ≥ 6m + 3 für m ≥ 16, über jedem Körper, gegengelesen. Nächster Schritt: das letzte Profil bei m = 15 (`auftrag-chatgpt-4215-letztes-profil.md`).

## Nachtrag 15.12.2026, 20:45: m = 15

**ChatGPT** (`chatgpt-4215-letztes-profil.md`): Das letzte Profil (8, 17, 21, 0, 7) fällt, also R(⟨4,2,15⟩) ≥ 93. Der Hebel ist kurz:
- (HK) sagt s − d₀ ≤ 3k − h = 24 − 21 = 3, also d₀ ≥ 4.
- Die Mehrkernschranke gilt für jeden Teilraum von D mit Dimension ≥ 2. Auf D₀ gibt sie dim A b(D₀) ≥ d₀ + 5 ≥ 9.
- Nach Definition von D₀ ist aber A b(D₀) ⊆ b(D), und dim b(D) = s = 7.
**nachgerechnet:** Die Zahlen stimmen. Die Regel ist allgemein: Ein Profil überlebt nur, wenn es ein d₀ gibt mit s − d₀ ≤ 3k − h, d₀ ≥ 1 ⟹ d₀ + 9 ≤ m und d₀ ≥ 2 ⟹ d₀ + 5 ≤ s. Ich habe sie auf Opus' Restlisten angewandt (`begleitchat-hk-teilraum/hk_teilraum.py`, Ausgabe daneben). Ergebnis bei m = 11 bis 15: 32 → 24, 19 → 13, 8 → 4, 4 → 2, 1 → 0. Bei m = 14 bleiben (7, 15, 19, 1, 5) und (9, 16, 22, 0, 5), bei m = 13 vier Profile.
**Nicht geprüft:** ob (P7) und die Verkürzung auf D₀ ohne weitere Annahme gelten. Davon hängt alles ab. Gegenlesung an Opus (`auftrag-opus-gegenlesung-4215.md`).

## Nachtrag 15.12.2026, 20:50: Gegenlesung m = 15

**Opus** (`opus-gegenlesung-4215.md`, #1301): trägt. Opus hat in (HK) und in der Mehrkernschranke auf D₀ keine Lücke gefunden. Beide gelten ohne D₀ = 0, für jedes m und in jeder Charakteristik. Die Regel und mein Programm hat Opus bestätigt und unabhängig nachprogrammiert, mit denselben Listen. Stand: R(⟨4,2,m⟩) ≥ 6m + 3 für alle m ≥ 15, gegengelesen. Offen sind m = 6–9 und 11–14, mit 24, 13, 4 und 2 Restprofilen bei m = 11 bis 14. m = 14 und m = 13 sind an ChatGPT beauftragt.

## Nachtrag 15.12.2026, 21:10: m = 14 und m = 13

**ChatGPT** (`chatgpt-4214-rest.md`, `chatgpt-4213-rest.md`, nicht gegengelesen): Alle Restprofile fallen, also R(⟨4,2,14⟩) ≥ 87 und R(⟨4,2,13⟩) ≥ 81.
- Schlupf 0, also (9,16,22,0,5) bei m = 14 und (9,15,21,0,4) bei m = 13: R_z ist konstant, die Rückkehr frei, 4s ≤ m scheitert.
- Schlupf 2 mit δ = 1, j = 2, also (7,15,19,1,5) bei m = 14 sowie (7,15,19,1,4) und (6,12,16,1,5) bei m = 13: dieselbe gekoppelte Konduktorkette wie in Rest 6 bei m = 10, eine Stufe tiefer bis E₄. Am Ende scheitert K7: A²b liegt in E₂ der Dimension 6 oder 7.
- Schlupf 1, (8,14,19,0,5) bei m = 13: eine konstante Scheibe mit q = ρ (CS-Z), dann eine konstante, freie volle Rückkehr, 20 ≤ 13 scheitert.
**nachgerechnet (von Hand):** alle Zustände (t, q, ε), d_pair, d_M = 2m + ρ − 3 (32, 30, 29), (PW) mit c = 1, z_M = m + 2 − ρ, die Ketten 15, 9, 7, 5, 3 und 14, 8, 6, 4, 2 bzw. 14, 9, 7, 5, 3 sowie die Freiheitsschranken. Alles stimmt.
**Nicht geprüft:** die Übertragung der Kettenschritte in den Einzelheiten und das neue Argument (CS-Z) in 4213 §3.2. Gegenlesung beider Berichte an Opus.
**Grobe Sichtung m = 11 und 12** (ohne Beweiskraft): Bei m = 12 sind von 13 Profilen drei mit Schlupf 0 schon an 4s ≤ m vorbei, sieben haben Schlupf 2 (fünf davon δ = 1, j ≤ 2), zwei haben δ = 2. Auftrag m = 12 an ChatGPT (`auftrag-chatgpt-4212-rest.md`). m = 11 hat 24 Profile, darunter s ≤ 1.

## Nachtrag 15.12.2026, 21:40: Gegenlesung m = 13, 14; m = 12; Sichtung m = 6–11

**Opus** (`opus-gegenlesung-4213-4214.md`, #1306): Beide Berichte tragen, ohne Reparatur, auch das neue Argument zu Schlupf 1 bei m = 13. Damit gilt R ≥ 6m + 3 für m = 10 und alle m ≥ 13, gegengelesen.
**ChatGPT m = 12** (`chatgpt-4212-rest.md`, nicht gegengelesen): Alle 13 Profile fallen, also R(⟨4,2,12⟩) ≥ 75. Neu sind:
- Schlupf 0: 3m − l ≤ 3(ρ − δ) schließt auch die Profile mit s = 2, 3.
- Schlupf 1 mit q < ρ: konstante Dreierscheibe bzw. rechter Träger mit b_* = 4.
- δ = 2, j = 3, 4: eine feste Bildebene, ker H′ = 0, ein Konduktor mit Kodimension 2, der unter A invariant ist; ein Blocklemma mit (SN) schließt ihn aus.
**nachgerechnet (von Hand):** alle Zustände, d_pair, d_M (26, 27, 27, 28), n, κ, die Ketten 13, 9, 7, 5, 3 und 13, 8, 6, 4, 2, bei δ = 2 dim U′ = 4, dim L′ = 12, c = 2, z_M = 10, dim E₁ = 10, dim(E₁ ∩ B) = 8, bei Schlupf 1 g − 1 ≤ 4 gegen 7 bzw. 6. Alles stimmt. Das Blocklemma ist kurz und schlüssig; geprüft ist es nicht.
**Sichtung m = 6–11** (`begleitchat-hk-teilraum/rest_klein.py`, ohne Beweiskraft): Familienzählung, Kernschranke auf D₀ und die beiden Schlupf-0-Regeln lassen bei m = 6, 7, 8, 9, 10, 11 noch 78, 65, 54, 39, 29 und 16 Profile. m = 10 ist anderweitig geschlossen. Bei m = 11 fallen alle Profile mit Schlupf 0, es bleiben 6 mit Schlupf 1 und 10 mit Schlupf 2. Bei m = 6, 7 treten Schlupf 3 und 4 auf; dort fehlt Lemma 2.

## Nachtrag 15.12.2026, 22 Uhr: m = 12 gegengelesen, m = 11

**Opus** (`opus-gegenlesung-4212.md`, #1309): trägt, ohne Reparatur. Damit gilt Yang + 2 für m = 10 und alle m ≥ 12, gegengelesen.
**ChatGPT m = 11** (`chatgpt-4211-rest.md`, nicht gegengelesen): Alle 24 Profile fallen, also R(⟨4,2,11⟩) ≥ 69. Die Werkzeuge kommen aus 4212–4214. Bei m = 11 ist einiges anders:
- Bei (6,12,16,1,3) ist l = 5ρ − 18, also γ = 1 nicht ausgeschlossen. Die Kette läuft trotzdem ohne γ = 0 und endet eine Stufe früher, mit A²b = E₁.
- Bei Schlupf 1 mit q = ρ = 7 und s = 2, 3 wird G_z = S_Z ⊗ J₀ konstant, dann ist R_z konstant, und (SV) schließt aus.
- Bei q = 6 ist dim J₀ = 1, die Trägerbilanz ergibt b_* = 3.
- Bei δ = 2 hat die Bildebene einen Rangblock der Dimension 5 und λ = 2.
**nachgerechnet (von Hand):** alle Zustände, d_pair, d_M (23, 24, 24, 25, 25), n, κ, die Ketten 12, 9, 7, 5, 3 und 12, 8, 6, 4, 2 sowie 12, 7, 5, 3, bei δ = 2 dim U′ = 3, dim L′ = 9, c = 2, z_M = 10, bei Schlupf 1 g = 6 = 2 · 3, g − 1 ≤ 2 gegen 4 und 5, die Schlupf-0-Zahlen. Alles stimmt.

## Nachtrag 15.12.2026, 22:20: m = 11 gegengelesen, Bestandsaufnahme m = 6–9

**Opus** (`opus-gegenlesung-4211.md`, #1311): trägt, ohne Reparatur. Damit gilt R(⟨4,2,m⟩) ≥ 6m + 3 für alle m ≥ 10 über jedem Körper, gegengelesen. Jeder Schritt hat eine Opus-Lesung; Leser außerhalb von Claude gibt es für m = 10 (Antigravity, Astra), für m ≥ 11 noch nicht. Kein Lean.
**Opus-Bestandsaufnahme m = 6–9** (`opus-restlisten-4m-klein.md`, #1312): 66, 56, 49, 38 Profile. Drei Tests fehlten in meiner Sichtung: G5 (ρ ≥ 3), κ ≥ 0 bei δ = 1, j = 2, und die Rangschranke der Bildebene. Wichtig: Lemma 1 braucht nur s ≥ 2, nicht m ≥ 15. Schlupf 3, 4 kommt nur bei s ≤ 1 vor. Die Kalibrierung an m = 11–14 ordnet jedes Profil dem Werkzeug zu, das der jeweilige Bericht benutzt hat. Pakete für m = 8 und 9: A8-1 bis A8-4 (15, 13, 12, 9), A9-1 bis A9-4 (6, 11, 12, 9). Die Bausteine aus 4211 (VZ, Bildebene mit anderem Rangblock), von denen das Programm abhängt, sind mit #1311 gegengelesen.

## Nachtrag 15.12.2026, 22:40: Pakete A8-3, A8-4, A9-3, A9-4

**ChatGPT** (vier Berichte `chatgpt-4m-paket-*.md`, nicht gegengelesen): Alle Profile der vier Pakete fallen, zusammen 42.
- Übertragen: Konduktorketten mit K7 (auch beim Randfall ρ = l = 3, d_pair = 0), κ = 0 mit (P5), SL in beiden Zweigen, Bildebene mit Rangblock 1, 2, 3.
- Neu:
  - (BR2)/(G8-22): Bei δ = 2, j = 2 enthält das B-Büschel einen Rang-2-Operator, also l − ρ ≤ 2(ρ − 2). Schließt vier Profile bei m = 8 und zwei bei m = 9.
  - Teilkernargument: Ein zweidimensionaler Teilraum D′ des Rückkehrkerns liegt ganz in π⁻¹(M_*), was (P7) widerspricht. Schließt (6,11,15,0,3) bei m = 9 und (5,8,12,0,3) bei m = 8, ohne Sättigung und für Δ = 1 und 2.
  - Kurzkettenbarriere: Bei (5,9,13,1,1), m = 8, Δ = 2 wäre E₃ eine A-invariante Gerade. Über einen nichtskalaren Stabilisator führt das zu einem Widerspruch mit (SN).
  - VZ bei Δ = 1 mit Budgetdefekt, für dasselbe Profil.
**nachgerechnet (von Hand):** d_M (15 + ρ bei m = 9, 13 + ρ bei m = 8, Bildebene 16 + ρ bzw. 17, 18), die PW-Ungleichungen mit c = 1 bzw. 2, die Ketten 10, 8, 6, 4, 2; 10, 7, 5, 3; 10, 6, 4, 2; 9, 7, 5, 3; 9, 6, 4, 2; 9, 5, 3, die Teilkernzahlen (t = 3 bzw. 2, Relationsraum 1, π⁻¹(M_*) Dimension 6) und die BR2-Werte. Alles stimmt.
**Prüfung der Restpakete mit den neuen Zahlentests** (Teilkern mit P-sub, BR2; eigenes Skript, ohne Beweiskraft): Sie streichen in A8-1, A8-2, A9-1, A9-2 kein Profil. Dort braucht es also die eigentlichen neuen Werkzeuge (konstanter Zustand bei 4s ≤ m, Schlupf 1).

## Nachtrag 15.12.2026, 22:50: Paket A9-1, Gegenlesung gebündelt

**ChatGPT** (`chatgpt-4m-paket-a9-1.md`, nicht gegengelesen): Alle sechs konstanten Zustände fallen.
- (7,11,17,1,0) und (7,11,17,1,1): Neue Wurzel-Starrheit (WS1): dim T + 3c ≤ m mit T = J_*^⊥. Gleichheit erzwingt gleiche generische Sternkerne, also s = c. Allgemein folgt für konstantes R_z: 4ρ ≥ 3m + δ + [j > 0].
- s = 2, also (7,9,15,0,2), (7,10,16,0,2): (Q20) gibt 9 + l ≥ 20.
- Randfall 9 + l = 20, also (7,11,17,0,2) und der konstante Zweig von (7,11,16,0,2): Die Kommutationsdimension 27 + h und C40 geben rk 𝓑 = h − 13. Mit der Klein-Quadrik folgt rk 𝓑 ≥ 5, also h ≥ 18.
**nachgerechnet (von Hand):** d = 6 aus 16 < 3d ≤ 18, 3 + 3 · 2 = 9, 20 = 10 · 2, 80 − 40 = 40, 27 + h − 40 = h − 13. Alles stimmt.
**Lücke in der Paketaufteilung (von ChatGPT gemeldet):** Der Zweig Δ = 1 von (7,11,16,0,2) steht in keiner Paketliste. Bei m = 8 betrifft das ebenso fünf Profile mit Schlupf 1, deren Zweig Δ = 0 in A8-1 liegt. Der Paketauftrag ordnet diese Zweige jetzt ausdrücklich A9-2 bzw. A8-2 zu.
**Sichtung A8-1 mit den neuen Zahlentests** (ohne Beweiskraft): Die Wurzel-Starrheit trifft die fünf konstanten Zweige mit δ = 1 (24 ≥ 25 verletzt). (Q20) mit 8 + l ≥ 20 trifft die sieben Profile mit s = 2 (l ≤ 10). Übrig blieben (7,9,15,0,1) und (7,10,16,0,1).
**Gegenlesung:** Auf Wunsch von Justus gebündelt am Ende, je m ein Auftrag, wenn alle Pakete zurück sind. Die beiden Einzelaufträge für m = 8 und 9 sind gestrichen.

## Nachtrag 15.12.2026, 23:10: Pakete A9-2, A8-1, A8-2; alle Pakete zurück

**ChatGPT, A9-2** (`chatgpt-4m-paket-a9-2.md`, nicht gegengelesen): Von 12 Zuständen mit Δ = 1 fallen 7: die fünf Musterprofile, außerdem (6,8,13,0,3) und (6,9,14,0,3).
- (6,8,13,0,3): Im stabilen Zweig ist die konstante Hülle höchstens 19-dimensional (HULL). Ein Transport vom speziellen Scheibenanker zu einem generischen Anker (nur bei j = 0) liefert einen konstanten Zweikern. Damit gilt Q20-hull, also dim R⁺ ≥ 20.
- (6,11,16,1,s): q = 5 fällt durch ein Rang-eins-Scheibenlemma.
- (7,11,16,0,2) bei q = 7, γ = 0: Es gilt 18 ≤ d ≤ 20, und alle drei Werte fallen über die Kommutationsdimension 43.
- Offen bleiben (6,10,15,1,s) für s = 1, 2, (6,11,16,1,s) bei q = 6 und (7,11,16,0,2) bei q = 5, 6 sowie bei q = 7, γ = 1.

**nachgerechnet (von Hand):**
- PZ9 l − q ≤ 4ρ − 18 und dim J₀ = 2q − 9.
- Konstanter Fall: SV 27 − l gegen 15 bzw. 12.
- dim J(T) = 1 + 2 = 3 und g = 6 = dim S_Z ⊗ J(T).
- Teilkern bei l = 10: t = 2, also 7 ≥ 7 (nur Gleichheit); bei l = 11: t = 3, e = 1.
- Kommutation: 27 + 16 = 43, 80 − 40 = 40, Rang 6 − (4 − e₀)(3 − e₀)/2 = 5, 3, 0. Damit 44 > 43, 43 = 43 (Kernschluss) und 45 > 43.
- HULL: 9 + 8 + 2 = 19 < 20.

Alles stimmt.

**ChatGPT, A8-1** (`chatgpt-4m-paket-a8-1.md`, nicht gegengelesen): 13 von 15 konstanten Zuständen fallen, wie in der Sichtung vom 15.12. vorhergesehen. Sieben fallen über Q20: 8 + l ≤ 18 < 20. Sechs fallen über die Wurzel-Starrheit: d ≥ 6 gegen d ≤ 5. Offen bleiben (7,9,15,0,1) und (7,10,16,0,1).
- Neu ist eine Zeilenzählung ohne Ausschluss: Die statischen Zeilen tragen mindestens 2(8 + l), die bewegten mindestens 24 − l. Der Überschuss ist genau λ = 10 − l, also 34/16 oder 35/15 bzw. genau 36/14.

**nachgerechnet:**
- dim ℒ = 24 − l, dim 𝒦 = 18.
- WS8: 3(8 − 6) = 6 > 5.
- CDIM-Rest: 24 + h − 20 = 19 bzw. 20.
- ROW: 50 − 2(8 + l) − (24 − l) = 10 − l.

**ChatGPT, A8-2** (`chatgpt-4m-paket-a8-2.md`, nicht gegengelesen): Von 18 Zuständen mit Δ = 1 fallen 11, offen bleiben 7. Offen sind (5,7,12,1,1) bei q = 5, e = 2 und (5,5,10,0,3) bei q = 4, γ = 0, e = 2. Außerdem bleiben alle fünf nachträglich zugeteilten Zweige offen: (6,8,13,0,2), (6,9,14,0,2), (6,10,15,0,2), (6,10,15,1,0) und (6,10,15,1,1).

Neu sind zwei Werkzeuge:
- **(HH):** Wurzel-Starrheit und Q20 auf der konstanten Hülle: Aus 8 + l + e < 20 folgt ρ + e ≥ 7.
- **(QZ):** Quadratische Injektivität auf einer konstanten Scheibe unter der Bedingung (AZ). Bei einer Zweierscheibe folgt q ≥ 6.

**nachgerechnet:**
- PZ8 g ≤ 4ρ − 16.
- dim K_{Z*} = 10 − (4 − a)(5 − a)/2, also 7, 9, 10 und damit 14, 18, 20.
- Trägerbilanz (TR8) in beiden Tabellen von §7.1.
- Sterntabelle §7.2: t, r_rel = 2t − (l − ρ) und 8 − t.
- Bilanz 11 + 7 = 18.

Alles stimmt.

**Querbezug:** A8-2 (HH) und A9-2 (Q20-hull) haben dieselbe Idee unabhängig voneinander gefunden. Sie beruht darauf, dass der kleinste konstante Raum über R_z eine Produktauswertung mit SN trägt und dass Q20 nur konstante Relationen braucht.

**Stand:** Alle acht Pakete sind zurück. Es bleiben 5 Zustände bei m = 9 und 9 bei m = 8: 2 mit Δ = 0 und 7 mit Δ = 1. Gegenlesung gebündelt je m, wie vereinbart: `auftrag-opus-gegenlesung-4m-m9.md` und `auftrag-opus-gegenlesung-4m-m8.md`. Weitere Angriffe auf die Reste erst danach, denn sie würden auf HH, QZ, Q20-hull und dem Transport aufbauen.

## Nachtrag 16.12.2026, 06:00: gebündelte Gegenlesungen m = 9 und m = 8

**Opus, m = 9** (`opus-gegenlesung-4m-m9.md`, #1317): **trägt**, in allen neun Prüfpunkten ohne Lücke und ohne Reparatur. Drei knappe Stellen hat Opus ausgeschrieben: den Gleichheitsfall von WS1, CDIM ohne Sättigung und VAR9 über das Schurkomplement. Die Abdeckung hat Opus mit `restlisten.py` geprüft: 38 Profile, die Vereinigung der Pakete ist genau diese Menge. Offen bleiben die 5 Zustände aus A9-2 §8. Nebenbefund: Der offene Punkt „4211 nicht gegengelesen“ der Restliste ist erledigt.

**Opus, m = 8** (`opus-gegenlesung-4m-m8.md`, #1318): **trägt**, in allen zehn Prüfpunkten ohne Lücke. Die Bausteine aus m = 9 (Wurzel-Starrheit, Q20-Transfer, Teilkern) hat Opus bei m = 8 selbst nachgerechnet. Das Urteil hängt also nicht an #1317. Die Abdeckung ist mit einem eigenen Skript geprüft: 49 Profile, keine Abweichung. Offen bleiben 9 Zustände: 2 mit Δ = 0 und 7 mit Δ = 1. Vier Unschärfen in der Darstellung, keine betrifft einen Schluss.

**Stand:** Bei m = 8 und m = 9 ist alles außer den Resten gegengelesen, durch ein Claude-Modell und nur in Prosa. Die Reste sind m = 9: (6,10,15,1,s) und (6,11,16,1,s) für s = 1, 2, dazu (7,11,16,0,2) im Zweig Δ = 1. m = 8: (7,9,15,0,1), (7,10,16,0,1), (5,7,12,1,1), (5,5,10,0,3), (6,8,13,0,2), (6,9,14,0,2), (6,10,15,0,2), (6,10,15,1,0), (6,10,15,1,1).

## Nachtrag 16.12.2026, 06:50: Restangriffe Runde 1

**Opus, m = 9** (`opus-rest-4m-m9.md`, #1322, nicht gegengelesen): Vier der fünf Profile fallen ganz: (6,10,15,1,s) und (6,11,16,1,s), s = 1, 2. Bei (7,11,16,0,2) fällt q = 7, γ = 1. Offen ist nur noch (7,11,16,0,2) bei q = 5, 6.

Neu sind vier Bausteine:
- HH9: ρ⁺ ≥ 7, und bei ρ⁺ = 7 gibt es einen konstanten Zweikern am generischen Anker.
- GL: der Gleichheitsfall ρ⁺ = ρ + e.
- KZ: kein konstanter generischer Zweikern bei l = 10, 11; Beweis über Kommutationen und Syzygien.
- AG9: keine echt bewegte Ausnahmegerade bei ρ = 6.

Rechenkontrolle von Opus: Syzygien über GF(2) vollständig, über GF(3) mit Stichproben. Der gescheiterte Weg steht in `versuche/V-R4M9-schlupf-eins-rho7.md`.

**Antigravity, m = 8** (`antigravity-rest-4m-m8.md`, #1321, nicht gegengelesen): (5,7,12,1,1) und (5,5,10,0,3) fallen. Sechs weitere Zustände sind eingeschränkt: Bei (6,8,13,0,2), (6,9,14,0,2) und (6,10,15,0,2) fällt γ = 1 ganz. Bei allen fünf Profilen mit ρ = 6 fällt q = 6. Bei (6,10,15,0,2) fällt zusätzlich q = 4. Offen bleiben 7 Zustände.

Neu sind drei Bausteine:
- (SPEC-t): Aus dem Teilkern-Träger folgt dim(R_z ∩ W ⊗ K) ≥ l − ρ für jede Ebene W. Im Gleichheitsfall l − ρ = 2t liegt W ⊗ K in R_z.
- Ankertransport mit Q20-hull bei m = 8.
- Q-Komm-2.

**nachgerechnet:**
- Nr. 3: t = 1, also 2 = 2t = g, damit b_* = 1, und das war schon in A8-2 ausgeschlossen.
- Nr. 4: j = 8 − 3 − 5 = 0 und dim R⁺ = 8 + 5 + 2 = 15 < 20.
- Für welche Profile ZB den Gleichheitsfall von (SPEC-t) erzwingt (Begleitchat): m = 9 bei (7,11,16,0,2) mit t = 2 und bei (6,10,15,1,s); m = 8 bei (7,9,15,0,1), (6,8,13,0,2) und (6,10,15,1,s). Beim m = 9-Rest gibt das S_Z ⊗ K ⊆ G_z, das nutzt der Folgeauftrag.

**Stand:** Offen sind bei m = 9 ein Profil, bei m = 8 sieben Zustände. Die Gegenlesung bleibt gebündelt am Ende. Runde 2 ist so aufgeteilt:
- Opus übernimmt den Rest von m = 9 und bei m = 8 die Profile mit ρ = 6 und Δ = 1. Das sind dieselben Profile wie bei m = 9, wo Opus sie schon geschlossen hat.
- Antigravity übernimmt bei m = 8 die beiden Zustände mit konstantem R.

## Nachtrag 16.12.2026, 07:45: Restangriffe Runde 2

**Opus** (`opus-rest-4m-runde2.md`, #1324, nicht gegengelesen): Opus hat (SPEC-t) nachgerechnet und bestätigt, auch den Schritt von generischen Ebenen auf alle. Neu ist das Scheibenlemma SJ: Im Gleichheitsfall gilt K_Π ⊆ J₀, also t ≤ 2q − m. Neu ist auch die Folgerung PR: Aus X* ⊗ J ⊆ R_z folgt 2 dim J ≤ l − ρ.

Es fallen:
- m = 9: (7,11,16,0,2) bei q = 5;
- m = 8: (6,8,13,0,2) bei q = 4, (6,10,15,1,0) bei q = 4 und (6,10,15,1,1) bei q = 4.

**Antigravity** (`antigravity-rest-4m-m8-konstant.md`, #1325, nicht gegengelesen): (7,9,15,0,1) fällt, in vier Schritten:
1. Mit t = 1 liegt ein voller Block X* ⊗ β₀ in R.
2. Auf H₀/D vertauschen die Sterne.
3. An jedem gemeinsamen Eigenwert ist die rechte Faser eindimensional (Quadrikinjektivität auf einer Dreierscheibe, auch in Charakteristik 2).
4. Jede aktive Wurzelgerade gibt einen gemeinsamen Eigenwert, also gilt 15 = dim ℒ* ≤ 6.

Für (7,10,16,0,1) gibt Antigravity ein algebraisches Modell mit konstantem R an, das alle Zahlentests erfüllt. Ein Ausschluss braucht dort also die bewegten Zeilen.

**nachgerechnet:**
- SJ: q = 5 bei m = 9 gibt dim J₀ = 1 < 2 = t.
- dim R₀ = 17 − 10 = 7 und 3 + 3 + 3 = 9 > 7.
- dim P₀ = 17 − 4 = 13, dim L₀ = 6, Rang von Kos auf (H₀/D)³ gleich 15 − 3 = 12, Kern 18 − 12 = 6.
- Sym² einer Dreierscheibe ⊗ D′: 6 · 2 = 12, rechte Faser 13 − 12 = 1.

Schritt 4 habe ich gelesen und halte ihn für schlüssig. Die Gegenlesung steht noch aus.

**Stand:**
- m = 9: offen nur (7,11,16,0,2) bei q = 6.
- m = 8: offen (7,10,16,0,1) bei Δ = 0, außerdem fünf Zustände mit ρ = 6 und Δ = 1 (q = 4, 5).

**Runde 3 über Kreuz:** Antigravitys Eigenwerttechnik passt auf die Restlagen, in denen der Gleichheitsfall von PR einen vollen Block X* ⊗ J erzwingt. Das betrifft Opus' Fall (i) bei m = 9 und (6,10,15,1,s) bei m = 8. Opus bekommt den Rest von m = 9 und (7,10,16,0,1), Antigravity die Zustände mit ρ = 6 bei m = 8.

## Nachtrag 16.12.2026, 08:40: Restangriffe Runde 3, Gegenlesung über Kreuz

**Opus** (`opus-rest-4m-runde3.md`, #1328, nicht gegengelesen): Opus hat die Eigenwerttechnik von Antigravity nachgerechnet; sie trägt. Zwei Stellen waren ungenau, Opus hat sie repariert. Den Zählschritt zieht Opus als allgemeines Lemma WZ heraus.

Bei m = 9, (7,11,16,0,2), q = 6:
- Der Trägerschluss BT und die Hüllenfassung von PR (e ≥ 3) schließen Fall (ii) mit k-definierten K_Π aus, dazu die Lage X* ⊗ J₀ ⊆ R⁺ bei γ = 0 und bei γ = 1, dim S = 2.
- Offen bleiben Lage (a): γ = 1, dim S = 1, e ≥ 3.
- Offen bleibt Lage (b): X* ⊗ K ⊆ R^c, K konstant, mit vertauschbaren Sternen.

(7,10,16,0,1) bei m = 8 bleibt offen.

**Antigravity** (`antigravity-rest-4m-m8-rho6.md`, #1329, Neon mittel, nicht gegengelesen): Kein Zustand fällt ganz. Antigravity hat SJ und PR nachgerechnet; beide tragen. Neu sind drei Einschränkungen:
- bei (6,8,13,0,2): X* ⊗ β_S ⊆ R^c und e = 2;
- bei (6,10,15,1,0): e = 1 fällt, und es gilt ρ⁺ = 8;
- bei (6,10,15,1,1): Struktur bei e = 1.

**Gemeinsame Diagnose:** Beide Agenten scheitern an derselben Stelle, und beide haben das unter `versuche/` abgelegt.
- Die Sterne vertauschen in R_z, eingeschränkt auf H.
- Die Wurzelprodukte aus HROOT liegen aber nur in der größeren Hülle R⁺.
- ROOT selbst braucht konstantes R.
- Ihr gemeinsamer Vorschlag: Man müsste die eine bewegte Zusatzzeile a_* ⊗ b_* über B4 direkt an den konstanten Raum R^c koppeln, statt den Umweg über die Hülle zu nehmen.

**Stand:**
- m = 9: (7,11,16,0,2) bei q = 6 in den Lagen (a) und (b) offen.
- m = 8: (7,10,16,0,1) und fünf Zustände mit ρ = 6 offen.

Weitere Runden mit denselben Mitteln lohnen kaum noch. Jetzt folgt, wie vereinbart, die Gegenlesung über Kreuz: Antigravity liest die drei Opus-Berichte. Das ist die erste Lesung außerhalb von Claude in diesem Strang. Opus liest die drei Antigravity-Berichte.

## Nachtrag 16.12.2026, 09:30: Gegenlesung über Kreuz und Astra

**Antigravity liest Opus** (`antigravity-gegenlesung-opus-rest-4m.md`, #1332): Das Urteil lautet **trägt mit Reparatur**. Alle beanspruchten Ausschlüsse halten. Repariert werden zwei Stellen:
- `opus-rest-4m-m9.md` §4.7: Vor dem Schluss über einen algebraisch abgeschlossenen Körper fehlte die Skalarerweiterung F → F̄.
- `opus-rest-4m-runde3.md` §3.1 (BT): „genau eins“ muss „mindestens eins“ heißen.

Das ist in diesem Strang die erste Lesung außerhalb von Claude.

**Opus liest Antigravity** (`opus-gegenlesung-antigravity-rest-4m.md`, #1333): Das Urteil lautet **trägt**. Fünf knappe Stellen hat Opus ausgeschrieben; sie halten. Die Begründung von e = 2 bei (6,10,15,0,2) hat Opus repariert. Nach dieser Lesung bleiben bei m = 8 sechs Zustände offen.

**Astra** (`codex-astra-rest-4m.md`, #1334, Codex, Astra 6.3 medium, nicht gegengelesen) behauptet: **Alle sieben offenen Zustände fallen.** Damit gälte R ≥ 6m + 3 auch für m = 8 und m = 9. Die Hebel:

- **§2.1 (Zusatzzeile über B4):** Jede Originalzeile ist modulo R^c ein konstantes Vielfaches λ_t der bewegten Zusatzzeile, und W λ = 0. Die Formen Q_t sind alle gleich, wegen der Symmetrie der Rückkehr. Daraus folgt dim ker E ≤ 2 auf dem konstanten Dreiraum T. Das ergibt die Widersprüche 12 − 8 > 2 bei m = 8, s = 2 und 12 − 9 > 2 bei m = 9.
- **§3 (m = 9):** Bei dim S = 1 ist der Kern konstant, und FR gibt 3d ≤ dim H. Bei dim S = 2 steigt der Paarrang auf 7, danach greift §2.1.
- **§4 (Zähllemma):** Bei Auswertungskern 0 bzw. höchstens 1 gilt g ≤ d bzw. g ≤ 2d. Für (6,10,15,1,s) gibt das 12 ≤ g ≤ 10.
- **§5 ((7,10,16,0,1)):** Die generische rechte Faser definiert eine rationale Abbildung vom Grad ≤ 1. Daraus folgt entweder X* ⊗ β ⊆ R (dann g ≤ 12 < 14) oder P_T ⊆ R (dann 13 > 6 bzw. 14 > 10).

**nachgerechnet** (nur die Zahlen):
- dim X ⊗ T = 12;
- dim P = 18 + e − 8 = 10 + e, dim P_v = 4 + e, g = 24 − (10 + e);
- in §5: dim R_v = 10, dim R_{v,x} = 18 − 15 = 3, dim R₀ = 8;
- feste Gerade: 14, 7, 28 − 14 = 14;
- dim P_T = 4r − binom(r, 2), also 7 bzw. 9 > 8 bzw. 10;
- 24 − 11 = 13 und 32 − 18 = 14.

Alles stimmt. Die Schlüsse sind sehr knapp formuliert. Besonders §2.1 (Symmetrie auch an Zeilen mit a_t(v) = 0, gleiche Q_t) und §5 (Gradargument) brauchen eine gründliche Lesung.

**Gegenlesung:** Bei dieser Tragweite lesen zwei Prüfer unabhängig voneinander, Opus und Antigravity (Hydrogen hoch). Keiner liest die Lesung des anderen.

## Nachtrag 16.12.2026, 10:05: zwei unabhängige Gegenlesungen des Astra-Berichts

**Opus** (`opus-gegenlesung-astra-rest-4m.md`, #1336) und **Antigravity mit Neon, Reasoning hoch** (`antigravity-neon-gegenlesung-astra-rest-4m.md`, #1337) haben den Bericht unabhängig voneinander gelesen. Beide urteilen: **trägt mit Reparatur**. Beide finden **dieselbe Lücke**, in Astras Zähllemma §4.1 im Fall des eindimensionalen Kerns. Der Zwischensatz, alle Basispunkte mit q_j ≠ 0 lägen auf einer Geraden, ist falsch; Neon gibt ein Gegenbeispiel an. Die Schranke g ≤ 2d stimmt trotzdem, und beide reparieren den Beweis mit einer Fallunterscheidung.

§2.1, §2.2, §3, §4.2 und §5 tragen ohne eigene Lücke. Die Programme laufen und reproduzieren `ausgabe.txt`. Sie prüfen aber nur Teilschritte.

**Damit gilt in Prosa, relativ zu den gegengelesenen Eingängen:** Alle sieben Reste fallen, also R(⟨4,2,m⟩) ≥ 6m + 3 über jedem Körper auch für m = 8 und m = 9. Zusammen mit der Familie für m ≥ 10 gilt das für alle m ≥ 8. Bei m = 8 trifft die Schranke 51 die Obergrenze aus dem Katalog, also R(⟨4,2,8⟩) = 51 = Yang + 2. Bei m = 9 bleibt der Abstand 57 gegen 58 bei 2 ≠ 0 und 57 gegen 59 in Charakteristik 2.

**Leseketten** (alles Prosa, nichts in Lean):
- Pakete A8 und A9: Opus (#1317, #1318).
- Restberichte von Antigravity: Opus (#1333).
- Restberichte von Opus: Antigravity mit Hydrogen, also Flash (#1332). SJ und PR hat zusätzlich Neon nachgerechnet (#1329 §1).
- Astra: Opus und Neon (#1336, #1337).

**Noch offen:** Die Lemmata HH9, GL und KZ in `opus-rest-4m-m9.md` und die runde-3-Schlüsse hat außerhalb von Claude bisher nur Hydrogen gelesen. Darauf stützt sich Astras Schluss bei m = 9. Vorschlag: eine gebündelte Lesung mit Neon über die drei Opus-Restberichte.

**Modellangaben berichtigt:** Die Antigravity-Läufe #1321, #1325 und #1329 liefen mit Neon, #1332 mit Hydrogen, #1337 mit Neon hoch. Die Lesung mit Hydrogen zur Astra-Lesung wurde abgebrochen.

## Nachtrag 16.12.2026, 11:00: Neon-Lesung der Opus-Restberichte, Vorsortierung m = 6 und m = 7

**Antigravity mit Neon, Reasoning hoch** (`antigravity-neon-gegenlesung-opus-rest-4m.md`, #1340) urteilt **trägt** über alle sechs Prüfpunkte. Es gibt keine Lücke und nur vier Präzisierungen. Eine davon: Die Faktor-2-Kritik von Opus an der Eigenwerttechnik trifft nicht zu. **Damit ist für m = 8 und m = 9 jedes Glied der Kette auch außerhalb von Claude von einem Pro-Modell gelesen.** Die Glieder sind die Pakete, die Restberichte von Opus und Antigravity und Astra. Ausnahme sind die Pakete A8 und A9 selbst; sie hat nur Opus gelesen.

**Opus-Vorsortierung** (`opus-vorsortierung-4m-m6-m7.md`, #1341, mit Programm):

| | m = 6 | m = 7 |
|---|---:|---:|
| Profile | 66 | 56 |
| Zustände | 183 | 127 |
| fallen | 58 | 42 |
| offen | 125 | 85 |
| (a) Übertragung | 27 | 27 |
| (b) Astra-Lemma | 2 | 8 |
| (c) Werkzeug fehlt | 96 | 50 |

Die Zahl in (c) ist eine Obergrenze, das zeigt die Kalibrierung an m = 8 und 9. Der Paketvorschlag sieht so aus:
- **A:** s ≤ 1, konstant oder hoher Sternrang; 27 + 11 Zustände.
- **B:** δ ≥ 1 oder s = 2 bei ρ = m − 2; 29 + 29 Zustände.
- **Zurückgestellt:** SAT2-open, UNSAT2, D3 und D4. Dort fehlen Grundwerkzeuge: ein Ersatz für P5, eine Bildebene bei j ≤ 2 und Lemma 2 bei Δ ≥ 3.

**Vergeben:** Astra bekommt Paket A und Paket B (Wunsch von Justus). Opus bekommt die gesättigten Muster SAT2 aus der Klasse (a).

## Nachtrag 16.12.2026, 11:40: m = 6 und m = 7, erste Runde

Alle drei Berichte sind nur Prosa und nicht gegengelesen.

**Opus, SAT2** (`opus-4m-m6-m7-sat2.md`, #1343): **Alle 34 Zustände fallen**, 14 bei m = 6 und 20 bei m = 7. In 28 Fällen trägt das Argument wörtlich. An zwei Stellen hat Opus es angepasst und den Schritt ausgeschrieben:
- m = 6, (3,3,7,1,1): Das Kettenende trägt eine Stufe höher, oder die Kurzkettenbarriere aus A8-3 §6.2 greift.
- m = 6, (4,7,11,1,0): n = 4 und s = 0 kommen hier neu vor.

**Astra, Paket B** (`codex-astra-4m-m6-m7-paket-b.md`, #1345): Je **24 von 29** Zuständen fallen. Neu sind eine verschärfte Wurzelzählung bei einer Kerndimension (§3) und die Hyperebene bei m = 7, l = 8 mit einer Faser, die sich mit z bewegt. Offen bleiben 10 Zustände, Tabelle in §6. Dazu kommt ein Befund zur Vorsortierung: Deren e-Schranke für dim S = 2 hat Astra zurückgenommen; die betroffenen Streichungen sind im Programm mit „+“ markiert.

**Astra, Paket A** (`codex-astra-4m-m6-m7-paket-a.md`, #1346): **16 von 27** Zuständen fallen bei m = 6, **8 von 11** bei m = 7. Neu sind:
- ein Kegelschnittschluss bei zwei Kerndimensionen;
- die Projektion entlang eines linearen Faserbilds ohne Rückkehrkern;
- e ≤ l − q − 2 am Ausnahmeblock.

Offen bleiben die Zustände der Tabelle in §7.

**Wichtig für die Gegenlesung:** Astra stellt in Paket A §5 fest, dass die allgemeine Schranke **e ≤ 1 bei γ = 1, dim S = 2** aus der Vorsortierung §2.2 nicht begründet ist. Für m = 9 leitet Neon (#1340, Prüfpunkt 6, Punkt 4) sie konkret über den Container her, also nicht über diese allgemeine Schranke. Zu prüfen bleibt, ob einer der Ausschlüsse bei m = 8, 9 oder in der Vorsortierung von m = 6, 7 die allgemeine Fassung benutzt.

**Stand m = 6, 7:** SAT2 ist geschlossen. Aus den Paketen A und B bleiben etwa 20 Zustände offen. Zurückgestellt bleiben SAT2-open, UNSAT2 und Δ ≥ 3 (Vorsortierung §4.4).

## Nachtrag 16.12.2026, 12 Uhr: Werkzeuge für allgemeines n; nächste Schritte

**Opus** (`opus-werkzeuge-n2m-allgemein.md`, #1348, mit Programm): Die Werkzeugtabelle liegt jetzt für allgemeines n vor. An diesen Stellen ist n = 4 wesentlich:
- die Klein-Quadrik;
- die Zahl der Ergänzungsrichtungen in WS1;
- SPEC-t; bei n = 3 ist es leer.

Die Selbstprobe bei n = 4 stimmt mit der Vorsortierung überein.

**⟨5,2,5⟩:** Kein Zahlentest streicht etwas, weil s = 0 überall gilt. Ein neuer Faserschluss ZF (SPEC-t mit Gleichheit, braucht n ≥ 5) schließt 80/Δ0 und 81/Δ0. Er ist nur Prosa und nicht gegengelesen. Danach liegen 10 Zustände in Klasse (b), wo voraussichtlich ein Astra-Zähllemma auf der Hülle greift. In Klasse (c) liegen 12 Zustände, in Charakteristik 2 sind es 15.

**A₁₀:** Die Übersetzung in die Normalform trägt: l = 9, s = 3, h = 7. Übrig bleibt ρ = 7. Es ergibt sich kein Ausschluss, nur Zahlen, die schon bekannt sind.

Opus empfiehlt für ⟨5,2,5⟩ zwei Schritte: zuerst ZF gegenlesen, dann einen Auftrag für die Hüllenroute in Klasse (b). Für A₁₀ empfiehlt Opus keinen Angriff aus diesem Block.

**Vergeben auf Wunsch von Justus:**
- Antigravity (Neon hoch) übernimmt die rund 20 Reste der Astra-Pakete bei m = 6 und 7.
- Opus erstellt das Gerüst einer Beweisfassung 6m + 3 für m ≥ 8, mit einem eigenen Abschnitt zu Vereinfachungen. Lean folgt erst, wenn die Geschichte stabil ist.
- ⟨5,2,5⟩ wird zurückgestellt, bis m = 6 und 7 entschieden sind, weil das Codex-Kontingent knapp ist.

## Nachtrag 16.12.2026, 12:30: Reste m = 6 und m = 7 (Antigravity), Gerüst der Beweisfassung

**Antigravity, Neon hoch** (`antigravity-rest-4m-m6-m7.md`, #1351, nicht gegengelesen): 7 von 24 Zuständen fallen ganz, 10 weitere werden eingeschränkt. Offen bleiben **17**: 5 aus Paket B (m = 6 einer, m = 7 vier) und 12 aus Paket A. Neu sind die Lemmata L1–L4 (V-Fibre, T-Slice, Q10-M4). Die unbegründete Schranke e ≤ 1 hat Antigravity nicht benutzt. Für zwei konstante Zustände gibt es ein Modell mit konstantem R, ein Ausschluss muss dort also die bewegten Zeilen benutzen.

**Opus, Gerüst** (`opus-beweisfassung-4m-geruest.md`, #1350): Das Gerüst liegt vor, mit Satz, Gliederung in die Teile A–G, Lemmaverzeichnis und Abhängigkeitsgraph. Die Vorschläge zur Vereinfachung, alle nur vermutet:
- **S1:** m = 10 wird ins Schema von m = 11–15 gezogen. Spart rund 10 000 Wörter, setzt aber B5 voraus.
- **S2:** Musterlemmata in m-Form plus eine Tabelle ersetzen die Einzelberichte für m = 8–15. Spart rund 25 000 Wörter. Die einheitliche Kettenformel ist dabei nur vermutet.
- **S3–S7:** kleinere Kürzungen.
- **S9:** Die Konduktorketten bleiben nötig.

Dazu ein Lesebedarf L1–L16 vor einer Abnahme. Die wichtigsten Punkte:
- L2–L9: Familie, Muster, E2–E7 und die Hüllenwerkzeuge hat außerhalb von Claude noch niemand gelesen.
- L13: Ob die Lille-Obergrenze 51 bei m = 8 über **jedem** Körper gilt, ist ungeprüft. Bis das geklärt ist, gilt „R(⟨4,2,8⟩) = 51“ nur für die Körper, über denen die Zerlegung existiert.
- L14: Die Restlisten müssen außerhalb von Claude unabhängig nachgerechnet werden.

## Nachtrag 16.12.2026, 13 Uhr: Opus-Gegenlesung m = 6 und m = 7

**Opus** (`opus-gegenlesung-4m-m6-m7.md`, #1358) liest den Antigravity-Rest sowie die Astra-Pakete A und B. Ergebnis: Kein Fehler wirft einen Ausschluss um. In Paket A §3.1 gibt es eine echte Lücke, die Antigravity schon selbst gefunden und richtig geschlossen hat.

Die Ausschlüsse tragen relativ zu zwei neuen Lemmata aus Paket A: der k = 2-Schranke (3) und e ≤ G₀ − 2. Bei zwei Unterschritten ist Opus' Lesung dünner als beim Rest. Die Programme reproduzieren ihre Ausgaben byteweise.

Die Schranke e ≤ 1 benutzen die drei Berichte nicht. Die Vorsortierung benutzt sie, dort streicht sie aber nur Zweige; kein ganz gefallener Zustand hängt an ihr.

**Offen sind nach dieser Lesung** 66 Zustände bei m = 6 und 31 bei m = 7. Davon stammen 11 bzw. 6 aus den Paketen. Der Rest sind die zurückgestellten Gruppen.

Die Neon-Lesung (Vorsortierung Pass 2, SAT2, Astra) steht noch aus.

## Nachtrag 16.12.2026, 13:15: Neon-Lesung m = 6 und m = 7

**Antigravity, Neon hoch** (`antigravity-gegenlesung-4m-m6-m7.md`, #1359): Urteil **trägt mit Reparatur**. Gelesen wurden die Vorsortierung Pass 2, SAT2 und die Astra-Pakete A und B. Alle 125 behaupteten Zustandsausschlüsse halten, wenn man drei eng begrenzte lokale Reparaturen und einen fehlenden Querverweis ergänzt.
- SAT2 trägt ohne Reparatur.
- Die Schranke e ≤ 1 bei γ = 1 und dim S = 2 beeinflusst keinen gefallenen Zustand. In der Vorsortierung streicht sie aber bei je 10 offenen Zuständen zu Unrecht den Zweig q = ρ, dim S = 2. Diese Zweige gehören wieder in die Restlage.

**Damit ist m = 6/7 auf dem jetzigen Stand über Kreuz gegengelesen:** Opus (#1358) und Neon (#1359). Offen bleiben 66 Zustände bei m = 6 und 31 bei m = 7, davon 11 bzw. 6 aus den Paketen. Die Angriffe ruhen.

## Nachtrag 16.12.2026, 18:10: Körper der Obergrenzen (L13 erledigt)

**Opus** (`opus-lille-koerper.md`, #1386; Skript und Quellen in `opus-lille-koerper/`): Für m = 6 bis 10 gibt es veröffentlichte Zerlegungen der Längen 39, 45, 51, 58 und 64 mit Koeffizienten in {−1, 0, 1}. Sie stammen aus Lille und aus Perminovs Flip-Graph-Repo (MIT). Das Skript rechnet die Brent-Gleichungen exakt über ℚ nach, außerdem modulo 2 und 3, im Format ⟨2,4,m⟩ und nach der Umformung in ⟨4,2,m⟩. Damit gelten die Obergrenzen über **jedem** Körper.
- **L13 ist erledigt:** R(⟨4,2,8⟩) = 51 über jedem Körper, relativ zur gegengelesenen Untergrenze.
- **Korrektur in `stand.yml`:** Bei m = 9 und m = 10 sind die Obergrenzen über jedem Körper 58 und 64, nicht 59 und 65. Bei Lille brauchen die Zerlegungen 1/2, Perminovs ternäre Fassungen nicht.
- Fremde Zerlegungsdateien wurden nicht abgelegt, nur URL, Commit und SHA-256.
