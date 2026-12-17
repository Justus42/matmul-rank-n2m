Außerhalb der Stufen, ungeprüft, kein Status.

# (CH) über die kleinen Lücken von „plus zwei überall“: L4, L3, L1, L2

Auftrag: `erkundung/format-npm/auftrag-opus-ch-luecken.md`. Autor: Opus (Claude Code, Sitzung vom 17.12.2026).

**Lesestand.** Der Auftrag kam mit Commit `9b09d5d23b6b8db09780fac82fa139ab0dc748a3` („Aufträge: Filter über die kleinen Lücken, Regel G eins bei A zehn“) in das Repo und erreichte `main` mit dem Merge `01141211ff176a17f817ba54df5fa5a6274d6ce0` (Pull Request #1491). Das ist der erste Commit auf `main`, der den Auftrag enthält, und der Stand, auf dem dieser Bericht beruht. (hergeleitet)

**Gelesen.** `CLAUDE.md`; aus `PROTOKOLL.md` die Abschnitte 5 und 11; den Kopf von `STATUS.md` und das Ende von `LOG.md`; den Auftrag; `opus-plus-zwei-ueberall.md` (Lückenkarte); `fable-delta-positiv.md` ganz; `opus-gegenlesung-kanalzerlegung.md` (Urteil, §§0, 1, 7, Anhang A); S1 = `chatgpt-stapleton-plus-eins.md` ganz; S2 = `chatgpt-stapleton-plus-zwei.md` ganz; `antigravity-stapleton-potential.md` §§1–2.2 (AG); `opus-gegenlesung-stapleton-kdg.md` §§0–4 und 6–8; `sol-drittlesung-stapleton-plus-zwei.md` ganz; `versuche/V-NPM-kneser-rest-gross-j.md` und die Dateiliste von `versuche/`. Alle Dateien liegen unter `erkundung/format-npm/`, wo kein anderer Pfad steht. Ungeprüfte Dateien habe ich als Werkzeugkasten benutzt, nicht als gegeben. (hergeleitet)

**Verbrauch.** Zwei Rechenblöcke: 15:34 bis 15:41 UTC (Abzählung, Kontrolle) und 15:46 UTC, wenige Sekunden (die Skripte aus Anhang A und C direkt aus dem Berichtstext neu ausgeführt; die Ausgaben stimmen bis auf Leerzeichen am Zeilenende mit Anhang B und C überein). Keine Subagenten, keine Fremdmodell-Anfragen, kein Lean. (hergeleitet)

## Ergebnis

| Lücke | Format | Ergebnis | Restprofile (u, δ, q, l, k, h, w; σ_w, B_*) |
|---|---|---|---|
| L4 | n = 6, p = 3, m ≥ 6 | **geschlossen für alle m ≥ 6**, relativ zu den Werkzeugen | keines |
| L3 | n = 5, p = 3, m ≥ 5 | **offen** | 13 Profile, alle mit u = 0, δ ∈ {1, 2}; 12 davon für jedes m ≥ 5, eines (l = 10) für jedes m ≥ 6. Liste in §4. |
| L1 | n = 4, p = 3, m ≥ 5 | **offen** | 65 Profile für jedes m ≥ 10, weniger für 5 ≤ m ≤ 9 (53, 55, 61, 62, 64). Mit dem Zusatzfilter aus §7 62. Liste in Anhang B. |
| L2 | n = p = 4, m ≥ 6 | **offen** | 2 Profile für jedes m ≥ 6: (0, 2, 6, 9, k, 11, 2; 0, 3) mit k ∈ {6, 7}. Das dritte Restprofil (0, 1, 4, 7, 5, 9, 1) fällt durch S1 §7.3. |

„Teilweise“ kommt nicht vor: In L1, L2 und L3 überlebt für jedes m des Bereichs mindestens ein Profil. (hergeleitet, Rechnung und §§3–6)

1. **L4.** Für jeden Körper K und jedes m ≥ 6 gilt R_K(⟨6,3,m⟩) ≥ 9m + 6, wegen der Invarianz unter Permutation also auch für die anderen Orientierungen. Das gilt relativ zu S1, S2, (K-DG) (also Mirandola–Zémor Thm. 3.3) und (KZ)/(CH). Die Herleitung in §3 ist reine Prosa und braucht kein Skript. Die Abzählung bestätigt sie für 6 ≤ m ≤ 150. (hergeleitet)
2. **L3, L1, L2.** Die Restmengen sind für alle m bestimmt. Ab einer ausdrücklichen Schwelle M* (§2) hängt keine Filterentscheidung mehr von m ab. Die Abzählung läuft bis m = 150, weit über M* = 41, 21, 13. Keines der genannten Werkzeuge schließt die Restprofile. Was fehlt, steht in §8. (hergeleitet, Rechnung)
3. **Strukturbefund.** (CH) zusammen mit dem Sternbudget ist gleichwertig zu einer linearen Profilungleichung (CH*), §1. In ihr heben sich die q-Glieder bei n = 4, p = 3 genau auf. Bei n = 5, p = 3 heben sie sich zusammen mit der Kneser-Kette auf. Bei n = 6, p = 3 bleibt ein positiver Rest. Das erklärt, warum L4 fällt und L1, L3 nicht. (hergeleitet)

## 1. Werkzeuge und die Form (CH*)

**Schreibweise (übernommen, S1 §3, S2 §§1–2).** d = n − 1, a = p − 1, Länge r = (n+p)m + d (e = d), b = am. Profil: ρ = d + u, l = ρ + q, δ, k, s = am − k, h, w = j − m, σ_w = w − (h − d²), B_* = l − aw. Ausgeschlossen werden soll diese Länge. Kürzere schließt S1 aus. (übernommen)

**Benutzte Werkzeuge (übernommen).**

- S1 (1): ρ ≥ d, ρ ≤ k ≤ ρ + (d−1)δ, δ ≤ (d−1)(k − ρ).
- S1 (2), Stern: h ≥ (d−1)ρ + δ + (d−2)q/2. Bei d = 3 schärfer: h ≥ 2ρ + δ + t mit q ≤ 2t (S1 §4.1).
- S1 (4): j ≥ m − d² + h, also σ_w ≥ 0.
- S1 (7): l ≥ d + a − 1 + (a−1)w für w ≤ d − 1.
- S1 (10): s ≥ 2 ⇒ k ≥ 2d − 1, mit Gleichheitsfall (𝒜B(D_R) = B, die G_i spannen U′, (11)).
- S1 §7.3 und §7.4.
- S2: (12+), (DG), (W), (P+), (Q-out) s > 0 ⇒ k + l ≥ d(d+3)/2, Schur-Filter für t, (HK+), (P-sub), (Q-inner).
- (KD), (K-DG) mit σ_w statt Δ (AG §2.1.1, Reparaturen nach `opus-gegenlesung-stapleton-kdg.md` §§2–3 und Sol §§1–2).
- (K-DG-Kette): σ_w ≥ d − l/a für e = d, d ≥ 4, a ≥ 2, m ≥ d + 1 (AG §2.1.2; Kdg-Gegenlesung §3.3; Sol §2).
- (KZ) und (CH): (a − 1)·B_* ≥ a·d − ρ, für m ≥ d, jede Länge, jeden Körper (Fable §§2, 7; Kanalzerlegungs-Gegenlesung Punkte 1 und 7).

**(K-DG-Kette) bei d = a = 3 (hergeleitet, wie Sol §3, für allgemeines m).** Sei σ_w < 3 − l/3. Wegen l ≥ 3 ist σ_w ≤ 2. Aus B_* ≥ 0 folgt w ≤ l/3 < 3 − σ_w. Der verschärfte Stern gibt j ≥ m − 3 + 2u + δ + ⌈q/2⌉ + σ_w. Also ist

3 − σ_w + 2j − l ≥ 2m − 6 + σ_w + 3u + 2δ + (2⌈q/2⌉ − q) > 0 für m ≥ 4.

Beide Terme von (K-DG) liegen also über l, ein Widerspruch. Es gilt σ_w ≥ 3 − l/3 für n = p = 4 und jedes m ≥ 4.

**(CH) als Schranke für w (hergeleitet).** Mit B_* = l − aw, l = d + u + q und ρ = d + u ist (CH) gleichwertig zu

(CH-w)  a(a − 1)·w ≤ a·u + (a − 1)·q.

Denn (a−1)(d + u + q − aw) ≥ (a−1)d − u ist umgeformt genau diese Ungleichung.

**(CH*) (hergeleitet).** Aus Stern und S1 (4) folgt w = h − d² + σ_w ≥ −d + (d−1)u + δ + (d−2)q/2 + σ_w. Mit (CH-w) und Division durch a(a−1) ergibt sich

(CH*)  δ + σ_w + (d − 1 − 1/(a−1))·u + ((d−2)/2 − 1/a)·q ≤ d.

Bei d = 3 tritt ⌈q/2⌉ − q/a an die Stelle von ((d−2)/2 − 1/a)q, nach dem verschärften Stern. Für die vier Lücken lautet (CH*):

| Lücke | (CH*) | q-Koeffizient |
|---|---|---|
| L4 (d = 5, a = 2) | δ + σ_w + 3u + q ≤ 5 | 1 |
| L3 (d = 4, a = 2) | δ + σ_w + 2u + q/2 ≤ 4 | 1/2 |
| L1 (d = 3, a = 2) | δ + σ_w + u + (⌈q/2⌉ − q/2) ≤ 3 | 0 |
| L2 (d = 3, a = 3) | δ + σ_w + 3u/2 + (⌈q/2⌉ − q/3) ≤ 3 | etwa 1/6 |

## 2. Abzählung und warum große m nichts Neues bringen

**Abzählung (hergeleitet, Rechnung).** Das Skript in Anhang A zählt für jedes m alle ganzzahligen Profile (u, δ, q, l, k, h, w) nach den Filtern der Nachzählung in `opus-gegenlesung-kanalzerlegung.md` Anhang A. Das sind S1 (1), (2), (4)–(8), (10), (12), dazu S2 (12+), (G1), (DG), (W), (P+), (Q-out), der Schur-Filter, (HK+), (P-sub) und (Q-inner), sowie (K-DG) mit σ_w. Danach wendet es nacheinander an: (CH); die Teilbarkeit aus (KZ) 5 bei B_* = 0; S1 §7.3/§7.4 (d = 3, ρ = 3, δ = 1, k = 5, s ≥ 2, q ∈ {3, 4}); den Zusatzfilter (KZ-Q) aus §7. Ohne (CH) reproduziert das Skript die bekannten Zahlen: V-NPM nennt 94/155 (n = 5, m = 5/10), 135/221 (n = 4, m = 4/10), 12/13 (n = p = 4, m = 6/10) und 4/5 (n = 6, m = 6/10). Den Wert 135 bei m = 4 (außerhalb von L1) habe ich in einem Vorlauf derselben Funktion nachgezählt. Mit (CH) stimmt die Nachzählung der Kanalzerlegungs-Gegenlesung bei n = 6 und n = p = 4. Bereich: n ≤ m ≤ 150 je Lücke.

**Endliche Profilmenge (hergeleitet).** Jede Komponente eines Profils ist unabhängig von m beschränkt:

- u durch (12+), weil L = a(d−1) − 1 > 0;
- δ ≤ ρ;
- q ≤ (d−1)t ≤ (d−1)ρ durch den Schur-Filter;
- k ≤ ρ + (d−1)δ;
- h ≤ binom(d,2)·k;
- h − d² ≤ w ≤ l/a.

Alle Profile liegen also in einer endlichen Menge Ω(n,p), die nicht von m abhängt. Die Schranken sind k ≤ 10, 9, 16, 25 und l ≤ 18, 15, 24, 35 für L1, L2, L3, L4.

**Stabilisierung (hergeleitet).** m geht nur an diesen Stellen ein:

- s = am − k;
- l ≤ m + d;
- w ≥ −m und m + w ≤ nm;
- v ≤ m in (DG);
- j = m + w in (K-DG);
- (HK+)/(P-sub)/(Q-inner) über s;
- in (KZ-Q) über m und s.

Setze M* := max(d², 2d + 1, Q_n + 1, l_max − d, ⌈((d+1)k_max + 2)/a⌉) mit Q_n = binom(n+1, 2). Für m ≥ M* und jedes Profil aus Ω(n,p) gilt:

1. s ≥ dk + 2 ≥ κ + 2 ≥ 2, denn κ ≤ k + (d−1)(k−ρ) ≤ dk. Also gelten (10) und (Q-out) in der Form für s ≥ 2. Der Block (HK+)/(P-sub)/(Q-inner) wird zu einer Bedingung, die nicht von s abhängt. Schreibe x = s − d₀. Dann ist x ≤ κ ≤ s − 2, also d₀ ≥ 2, und man braucht ein x ∈ [2d − 1, κ] mit max(2d − 1, Q_n − 1 − x) ≤ min(k, dx).
2. l ≤ m + d, w ≥ −m und m + w ≤ nm gelten von selbst.
3. In (DG) erfüllen die zulässigen v die Bedingung v ≤ d ≤ m. Die Grenze v ≤ m ist also leer.
4. In (K-DG) ist j = m + w ≥ 1 und d − σ_w + (a−1)j ≥ a(d − σ_w), weil w ≥ −d und m ≥ 2d. Die Bedingung lautet also l ≥ a(d − σ_w) und hängt nicht mehr von m ab.
5. (CH), (KZ) 5, Stern, Schur, (12+), (7), (W) und (P+) hängen nicht von m ab. (W) und (P+) brauchen m ≥ n, das in jeder Lücke gilt.
6. In (KZ-Q) ist jeder Kanal im Bereich s^i ≥ 2. Die Bedingung wird zu Σ_i max(2d − 1, Q_n − 1 − l^i) ≤ k + dι und hängt nicht von m ab.

Also ist die Menge der überlebenden Profile für alle m ≥ M* dieselbe. M* = 21, 13, 41, 76 für L1, L2, L3, L4. Das Skript prüft zusätzlich, dass die Menge mit allen Urteilen auf [M*, 150] gleich bleibt („stable … yes“ in Anhang B). Für n ≤ m < M* zählt das Skript vollständig. Zusammen deckt das alle m ab. (hergeleitet; Rechnung)

## 3. L4: n = 6, p = 3, alle m ≥ 6

**Herleitung (hergeleitet).** Es ist d = 5, a = 2, m ≥ 6 = d + 1. Benutzt werden (CH*), (K-DG-Kette), S1 (1), (7), (10) und (Q-out).

1. (CH*): δ + σ_w + 3u + q ≤ 5.
2. (K-DG-Kette): 2σ_w ≥ 10 − l = 5 − u − q.
3. Das Doppelte von 1 zusammen mit 2 gibt 2δ + 5u + q ≤ 5. Also ist u ≤ 1, und u = 1 erzwingt δ = q = 0.
4. Sei δ = 0. Dann ist k = ρ ≤ 6 und s = 2m − k ≥ 6. S1 (10) verlangt k ≥ 9, ein Widerspruch. Also ist δ ≥ 1, damit u = 0, ρ = 5, δ ∈ {1, 2} und q ≤ 5 − 2δ.
5. *Fall s > 0.* (Q-out) verlangt k + l ≥ 20. Aber k + l ≤ (5 + 4δ) + (5 + q) ≤ 15 + 2δ ≤ 19, ein Widerspruch.
6. *Fall s = 0.* Dann ist k = 2m ≥ 12 und k ≤ 5 + 4δ ≤ 13. Also ist m = 6, k = 12, δ = 2 und q ≤ 1.
   - q = 0, l = 5: Aus 1 und 2 folgt σ_w = 3. Der Stern gibt h ≥ 22, also w = h − 22 ≥ 0. (CH-w) gibt w ≤ 0, also w = 0. S1 (7) bei w = 0 verlangt l ≥ 6, ein Widerspruch.
   - q = 1, l = 6: Aus 1 und 2 folgt σ_w = 2. Der Stern gibt h ≥ ⌈23,5⌉ = 24, also w = h − 23 ≥ 1. (CH-w) gibt 2w ≤ 1, ein Widerspruch.

Es bleibt kein Profil, für kein m ≥ 6. Also R_K(⟨6,3,m⟩) ≥ 9m + 6 für jedes m ≥ 6 und jeden Körper K, relativ zu den genannten Werkzeugen. Fable §7 und die Kanalzerlegungs-Gegenlesung sagten das für 6 ≤ m ≤ 20, abhängig von der Profilbeschreibung in V-NPM. Jetzt gilt es ohne diese Beschreibung und ohne Grenze für m. (hergeleitet)

**Kontrolle (hergeleitet, Rechnung).** Die volle Abzählung gibt vor (CH) 4 (m = 6) bzw. 5 Profile (7 ≤ m ≤ 150), nach (CH) keines. Ein zweites Skript (Anhang C) benutzt nur die Ungleichungen aus 1–6 und findet für 6 ≤ m < 40 kein Profil.

**Was dabei nicht gebraucht wird (hergeleitet).** (HK+), (P-sub), (Q-inner), (DG), (P+), (KZ) 5 und die Teilbarkeit gehen nicht ein. (K-DG) geht nur über die Kneser-Kette ein, also über Mirandola–Zémor Thm. 3.3.

## 4. L3: n = 5, p = 3, alle m ≥ 5

**Herleitung der Restmenge (hergeleitet).** Es ist d = 4, a = 2, m ≥ 5 = d + 1.

1. (CH*): δ + σ_w + 2u + q/2 ≤ 4.
2. (K-DG-Kette): 2σ_w ≥ 8 − l = 4 − u − q.
3. Das Doppelte von 1 zusammen mit 2 gibt 2δ + 3u ≤ 4. Die q-Glieder heben sich auf. Also ist u ≤ 1, und u = 1 erzwingt δ = 0.
4. δ = 0 gibt k = ρ ≤ 5 und s ≥ 5. S1 (10) verlangt k ≥ 7, ein Widerspruch. Also ist u = 0, ρ = 4, δ ∈ {1, 2}.
5. *δ = 1.* Es ist k ≤ 7 und s ≥ 3, also k = 7 nach (10). (Q-out) verlangt q ≥ 3. Aus 1 folgt q/2 + σ_w ≤ 3. Das w-Fenster aus Stern und (CH-w) ist q − 3 + σ_w ≤ w ≤ q/2, und es gilt h = 16 + w − σ_w. Es bleiben sechs Profile:
   - q = 3, σ_w = 1, w = 1;
   - q = 4 mit (σ_w, w) = (0, 1), (0, 2) oder (1, 2);
   - q = 5, σ_w = 0, w = 2;
   - q = 6, σ_w = 0, w = 3. Dieses braucht l = 10 ≤ m + 4, also m ≥ 6.
6. *δ = 2.* Aus 1 und 2 folgt Gleichheit: σ_w = (4 − q)/2, q ∈ {0, 2, 4}, w = q/2, h = 14 + q. Den Fall q = 0 (l = 4, w = 0) schließt S1 (7) aus, denn l ≥ 5. Es ist k ≤ 10 nach (1) und k ≥ 7 nach (10), wenn s ≥ 2. Ist s ≤ 1, so ist k ≥ 2m − 1 ≥ 9. Bei q = 2 verlangt (Q-out) k ≥ 8. Es bleiben sieben Profile: q = 2 mit k ∈ {8, 9, 10} und q = 4 mit k ∈ {7, 8, 9, 10}.

Die Werkzeuge in 1–6 lassen also höchstens diese 13 Profile übrig. Umgekehrt zeigt die volle Abzählung, dass jedes dieser 13 Profile alle Filter aus §2 besteht, für jedes m ∈ [5, 150] (das Profil mit l = 10 ab m = 6). Nach §2 gilt das für alle m. (hergeleitet; Rechnung)

**Restprofile L3 (offen).** (u, δ, q, l, k, h, w; σ_w, B_*), jeweils für alle m ≥ 5, das mit l = 10 für alle m ≥ 6:

| Nr. | Profil | k = 2d − 1? |
|---|---|---|
| 1 | (0, 1, 3, 7, 7, 16, 1; 1, 5) | ja |
| 2 | (0, 1, 4, 8, 7, 17, 1; 0, 6) | ja |
| 3 | (0, 1, 4, 8, 7, 17, 2; 1, 4) | ja |
| 4 | (0, 1, 4, 8, 7, 18, 2; 0, 4) | ja |
| 5 | (0, 1, 5, 9, 7, 18, 2; 0, 5) | ja |
| 6 | (0, 1, 6, 10, 7, 19, 3; 0, 4), m ≥ 6 | ja |
| 7–9 | (0, 2, 2, 6, k, 16, 1; 1, 4), k ∈ {8, 9, 10} | nein |
| 10–13 | (0, 2, 4, 8, k, 18, 2; 0, 4), k ∈ {7, 8, 9, 10} | nur k = 7 |

Bei m = 5 ist s = 0 für k = 10 und s = 1 für k = 9. (KZ) 5 und (KZ-Q) streichen keines, denn B_* ≥ 4. S1 §7 ist für d = 3 geschrieben und greift hier nicht. (hergeleitet, Rechnung)

## 5. L1: n = 4, p = 3, alle m ≥ 5

**Herleitung der Gestalt (hergeleitet).** Es ist d = 3, a = 2.

1. (CH*): δ + σ_w + u + (⌈q/2⌉ − q/2) ≤ 3. Die q-Glieder heben sich bis auf den Rest ½ bei ungeradem q auf.
2. (CH) begrenzt q also nicht. q ist nur durch den Schur-Filter q ≤ 2t ≤ 2ρ und durch l ≤ m + 3 beschränkt. Deshalb wächst die Restmenge mit m, bis l = 13 erreicht ist (m = 10), und bleibt dann gleich.
3. Die Kneser-Kette σ_w ≥ d − l/a ist für d = 3, a = 2 nicht hergeleitet: In der Rechnung der Kdg-Gegenlesung §3.3 ist der q-Koeffizient dort −1/2. Die Abzählung wendet (K-DG) direkt an. Selbst die Kette σ_w ≥ 3 − l/2 würde nur bei kleinem q helfen, weil l = 3 + u + q.
4. (12+) lautet 3u + 2δ ≤ 9 und begrenzt q ebenfalls nicht (C = 0, wie AG §1.1).
5. (DG) hat bei a = 2 keinen Mehrwert über S1 (7) (übernommen, AG §1.1).

Aus 1, (12+), (10) und (Q-out) folgen u ≤ 3, u + δ + σ_w ≤ 3, 5 ≤ k ≤ 3 + u + 2δ und k + l ≥ 9. Die Einzelliste liefert die Abzählung.

**Restmenge L1 (offen; hergeleitet, Rechnung).** Nach (CH), (KZ) 5 und S1 §7.3/§7.4 bleiben je nach m:

| m | 5 | 6 | 7 | 8 | 9 | ≥ 10 |
|---|---:|---:|---:|---:|---:|---:|
| vor (CH) | 184 | 188 | 206 | 209 | 220 | 221 |
| nach (CH) | 63 | 64 | 70 | 71 | 73 | 74 |
| nach (KZ) 5 und S1 §7 | 53 | 55 | 61 | 62 | 64 | 65 |
| zusätzlich (KZ-Q), §7 | 52 | 52 | 58 | 59 | 61 | 62 |

Die 65 Profile für m ≥ 10 verteilen sich so:

- (u, δ) = (0, 1): 4; (0, 2): 22; (0, 3): 8; (1, 1): 13; (1, 2): 11; (2, 1): 6; (3, 0): 1.
- σ_w ∈ {0, 1, 2}; w ∈ [0, 6]; B_* ∈ [0, 5]; k ∈ [5, 9].
- 58 der 65 Profile liegen im Groß-l-Zweig l ≥ ad = 6.

Jedes Profil mit seinem m-Bereich steht in Anhang B, Block „L1“. Es sind die Zeilen mit „rest“ oder „KZQ“; die Zeilen mit „S1par7“ oder „KZ5“ fallen. Ein Profil mit „rest“ und Bereich „m = a..end“ bleibt für jedes m ≥ a. Nach §2 heißt „end“ alle m.

**Was (CH) in L1 leistet (hergeleitet).** (CH) streicht 147 von 221 Profilen (m ≥ 10). (KZ) 5 streicht eines (3, 0, 2, 8, 6, 13, 4) mit B_* = 0, weil h = 13 ungerade ist. S1 §7.3 und §7.4 streichen die acht Profile mit (ρ, δ, k) = (3, 1, 5) und q ∈ {3, 4}; bei m = 5 kommt ein neuntes hinzu. Diese Anwendung ist wörtlich die von S1, denn §7.3 und §7.4 benutzen e nicht. (übernommen, S1 §7; Rechnung)

## 6. L2: n = p = 4, alle m ≥ 6

**Herleitung der Restmenge (hergeleitet).** Es ist d = a = 3 und m ≥ 6.

1. (CH*): 3u/2 + δ + σ_w + g(q) ≤ 3, mit g(q) = ⌈q/2⌉ − q/3 ≥ q/6.
2. Kneser-Kette (§1): 3σ_w ≥ 9 − l = 6 − u − q.
3. Aus 1 folgt δ ≤ 3 − 3u/2. Also ist k ≤ 3 + u + 2δ ≤ 9 und s = 3m − k ≥ 9. Damit gelten (10) (k ≥ 5) und (Q-out) (k + l ≥ 9).
4. *u ≥ 2.* Aus 1 folgen u = 2, δ = q = σ_w = 0. Das widerspricht 2.
5. *u = 1.* Aus (10) folgt δ ≥ 1, also σ_w + g(q) ≤ ½. Das heißt σ_w = 0 und q ∈ {0, 2}. Das widerspricht 2, denn 6 − 1 − q > 0.
6. *u = 0.* Aus (10) folgt δ ≥ 1, aus 2 folgt σ_w ≥ ⌈(6 − q)/3⌉ für q ≤ 5. Der Schur-Filter gibt q ≤ 2ρ = 6, und bei δ = 1 sogar q ≤ 2(ρ − 1) = 4. Bedingung 1 lässt nur (q, δ) ∈ {(0, 1), (3, 1), (4, 1), (6, 2)} zu.
   - (0, 1): k + l ≤ 5 + 3 < 9, gegen (Q-out).
   - (3, 1) und (4, 1): Dann ist k = 5 = 2d − 1, ρ = 3, δ = 1, s ≥ 2. S1 §7.4 (q = 3) bzw. §7.3 (q = 4) schließen aus. Die Übertragung auf a = 3 steht in der Kdg-Gegenlesung §4.1 und in Sol §3. Sie benutzt m und e nicht. (übernommen)
   - (6, 2): Aus 1 folgt σ_w = 0. Der Schur-Filter gibt t = 3, der verschärfte Stern h ≥ 11, also w = h − 9 ≥ 2. (CH-w) gibt w ≤ 2. Also w = 2, h = 11, l = 9, B_* = 3, k ∈ {5, 6, 7}.
7. *k = 5 in (6, 2).* (HK+) gibt κ = min(5 − 3 + min(4, 6), 3·5 − 11) = 4. Wegen s ≥ 13 ist d₀ ≥ s − 4 ≥ 2, und (P-sub) auf D₀ verlangt s − d₀ ≥ 2d − 1 = 5 > 4. Ein Widerspruch.

Es bleiben genau die zwei Profile (0, 2, 6, 9, k, 11, 2; σ_w = 0, B_* = 3) mit k ∈ {6, 7}. Wegen l = 9 ≤ m + 3 treten sie ab m = 6 auf. Die volle Abzählung zeigt, dass beide alle Filter aus §2 für jedes m ∈ [6, 150] bestehen. Nach §2 gilt das für alle m ≥ 6. Das unabhängige Skript in Anhang C findet mit den Ungleichungen aus 1–7 genau diese zwei Profile (m = 6, 7, 20, 39). (hergeleitet; Rechnung)

**Restprofile L2 (offen).** (u, δ, q, l, k, h, w) = (0, 2, 6, 9, 6, 11, 2) und (0, 2, 6, 9, 7, 11, 2), mit ρ = 3, t = 3, σ_w = 0 (also Δ = 0), B_* = 3 = a, w = 2 = d − 1, l = 9 = ad, s = 3m − k. Das sind die beiden Profile mit w = 2 aus der Kanalzerlegungs-Gegenlesung, jetzt für alle m ≥ 6. (offen)

**Gleichheit in (KZ) (hergeleitet).** In beiden Profilen gilt (CH) mit Gleichheit, also ρ = ad − (a−1)B_* = 9 − 6. Nach (KZ) 2 und 4 heißt das:

- ι = (a − 1)B_* = 6;
- jeder Kanal hat ρ_i = d = 3;
- jeder Kanal erreicht die Schranke aus (KZ) 1: dim P^i = j + B_* = m + 5, also l^i = 5. Die Summe der dim P^i ist 3m + l + ι = 3m + 15, und keine kann größer als m + 5 sein.

Die Kanalzahlen sind damit festgelegt, und alle bekannten Kanalschranken sind erfüllt (§7).

## 7. Zusatz: Kanalform von (P-sub) und (Q-sub)

**(KZ-Q) (hergeleitet aus (KZ) 1–4, S2 (P-sub) und (Q-sub)).** Sei D^i der Rückkehrkern des Kanals i und s^i = dim D^i. Nach (KZ) 3 ist ⊕_i D^i ⊆ D_R, und es gilt Σ_i s^i = s − κ mit 0 ≤ κ ≤ dι. Für η ∈ D^i ist 𝒜B_η ⊆ B^i, also 𝒜B(D^i) ⊆ B^i und 𝒜²B(D^i) ⊆ P^i. (P-sub) und (Q-sub), angewandt auf T = D^i ⊆ D_R, geben:

- s^i ≥ 2 ⇒ s^i ≤ m − 2d + 1;
- s^i ≥ 1 ⇒ s^i ≤ dim P^i − Q_n + 1.

Dazu kommen m + d ≤ dim P^i ≤ j + B_* (nach (KZ) 4 und 1) und Σ_i dim P^i = am + l + ι mit ι ≤ (a − 1)B_* (nach (KZ) 2). Ein Profil besteht (KZ-Q), wenn sich die dim P^i und s^i so wählen lassen. Das ist eine Folgerung aus vorhandenen Werkzeugen, kein neues Lemma. Gegengelesen ist sie nicht.

**Wirkung (hergeleitet, Rechnung).**

- L2, L3, L4: (KZ-Q) streicht nichts.
- L1, m ≥ 10: (KZ-Q) streicht drei Profile, nämlich (3, 0, 0, 6, 6, 12, 3) mit B_* = 0, (2, 1, 2, 7, 6, 12, 3) und (2, 1, 4, 9, 6, 13, 4) mit B_* = 1.

Keine Lücke ändert dadurch ihr Urteil. Deshalb stützt sich die Ergebnistabelle nicht auf (KZ-Q).

## 8. Was fehlt

**L2 (offen).** Die zwei Restprofile liegen genau auf dem Gegenmodell mit w = d − 1 aus V-NPM, Punkt 1 (m + d − 1 Rang-1-Paare, B_* = a). Sie haben σ_w = 0, also Δ = 0. Nach (KD) zerfällt R deshalb in j = m + 2 Rang-1-Funktionale ℓ_ν ⊗ ψ_ν. Zugleich ist die Überlappung der Kanäle in (KZ) maximal: ι = (a − 1)B_* = 6, jeder Kanal hat l^i = 5 und ρ_i = 3. Die Dualseite verbietet das nicht (V-NPM). Die Zählung im Kanal ((KZ-Q)) verbietet es auch nicht. Es fehlt ein Werkzeug, das die Überlappung N_⊕ (Dimension 6) mit der Rang-1-Blockstruktur von R verbindet. Ein Beispiel wäre eine Aussage, wie ker M im Gleichheitsfall von (KZ) 1 auf den Blöcken von R liegt. S1 §7 hilft nicht, weil δ = 2 ist. Dann ist T = Σ f_i(N) zweidimensional, und k > 2d − 1 außer bei k = 5, das (HK+) schon streicht. (offen)

**L3 (offen).** Die sechs Profile mit δ = 1 und das Profil Nr. 10 (δ = 2, k = 7) liegen im Gleichheitsfall k = 2d − 1 von S1 (10). Dort spannen die Rückkehrbilder G₁, …, G₄ den Raum U′ auf, und (11) gilt. Die Büschel-Normalform aus S1 §7.1 und S2 §5.2 gilt für jedes d. Es fehlt der Schluss von S1 §7.3/§7.4 für d = 4: Man müsste zeigen, dass alle G_i(D_R) in einem echten Teilraum wie T ⊕ N liegen. Bei d = 4 gibt es drei Restabbildungen C₂, C₃, C₄ auf einem vierdimensionalen U₀, und die Paarbedingungen C_iG_j = C_jG_i erzwingen das nicht ohne weitere Struktur. Die übrigen sechs Profile (δ = 2, k ≥ 8) liegen nicht im Gleichheitsfall. Für sie fehlt jede Kopplung der Rückkehrbilder. (HK+) ist dort zu schwach, wie V-NPM Punkt 2 schon für den ganzen Streifen feststellt. (offen)

**L1 (offen).** Bei d = 3, a = 2 verschwindet der q-Koeffizient in (CH*), und (12+) begrenzt q nicht (C = 0). Es fehlt ein Werkzeug, das q oder l bei n = 4, p = 3 und Länge 7m + 3 beschränkt, etwa eine Fassung von S1 §7.2 (Geometrie bei e = 2) für e = 3. Außerdem fehlt ein Büschelschluss für δ ≥ 2 und k > 2d − 1. Die Restmenge ist groß (65 Profile) und hat viele Gestalten. Ein einzelnes zusätzliches Argument wird sie kaum schließen. (offen)

## 9. Offenlegung

- Ich habe keine Datei außer dieser geändert, auch nicht `versuche/`. Die gescheiterten Schritte (L1, L2, L3) stehen in §8, weil der Auftrag nur diese Datei erlaubt. (hergeleitet)
- Statuswörter: Alles hier ist ungeprüft. S1, S2, (KD), (K-DG), (KZ)/(CH) und S1 §7 haben keinen Status. Die Aussage zu L4 gilt nur relativ zu ihnen. (hergeleitet)
- Aus dem Projektgedächtnis wurde mir nichts eingeblendet. Ich habe nichts hineingeschrieben. (hergeleitet)
- Die Skripte prüfen ganzzahlige Buchführung, nicht die Algebra der Werkzeuge. Für L4 trägt die Prosa in §3, das Skript ist Kontrolle. Für L1–L3 tragen die Prosa in §§2, 4–6 und die Abzählung zusammen. (hergeleitet)

## Anhang A: Skript `ch_luecken.py`

Aufruf: `python3 ch_luecken.py` (Python 3, nur Standardbibliothek, Laufzeit etwa 2 Sekunden).

```python
#!/usr/bin/env python3
"""Profile count for the small gaps L1-L4 of erkundung/format-npm/opus-plus-zwei-ueberall.md
with the filter (CH) from erkundung/format-npm/fable-delta-positiv.md par. 7.

Outside the stages, unverified, no status. Integer bookkeeping only, no proof.
Length r = (n+p)m + d (e = d), d = n - 1, a = p - 1. A profile is (u, delta, q, l, k, h, w);
sigma_w = w - (h - d^2), B* = l - a w, s = a m - k are derived.

Base filters (as in opus-gegenlesung-kanalzerlegung.md, appendix A):
 S1 (1), (2), (4)-(8), (10), (12); S2 (12+), (G1), (DG), (W), (P+), (Q-out), Schur t-choice,
 (HK+), (P-sub), (Q-inner); (K-DG) with Delta replaced by sigma_w.
Further levels:
 CH   (a-1) B* >= a d - rho                                       (KZ) 4 with S' = R
 KZ5  B* = 0  =>  rho, l, k, delta, q, h divisible by a           (KZ) 5
 S17  d = 3, rho = 3, delta = 1, k = 5, s >= 2, q in {3, 4}       S1 par. 7.3 / 7.4
 KZQ  channel form of (P-sub) and (Q-sub) via (KZ) 1-4            report par. 7 (side check)
"""
from math import comb, ceil, floor
from fractions import Fraction as Fr

GAPS = (('L1', 4, 3, 5), ('L2', 4, 4, 6), ('L3', 5, 3, 5), ('L4', 6, 3, 6))
M_END = 150


def hk_ok(n, d, k, rho, delta, h, s, t, Qn):
    kap = k - t + min((d - 1) * (k - rho), delta * comb(d, 2))
    if d == 3:
        kap = min(kap, 3 * k - h)
    for d0 in range(0, s + 1):
        if s - d0 > kap: continue
        if d0 == 1 and s < d + 1: continue
        if d0 >= 2 and s < d0 + 2 * d - 1: continue
        plo = 0 if s == 0 else (d if s == 1 else 2 * d - 1)
        phi = 0 if s == 0 else min(k, d * (s - d0))
        for ps in range(plo, phi + 1):
            if d0 > 0 and d0 + Qn - 1 > s + ps: continue
            return True
    return False


def profiles(n, p, m):
    a, d = p - 1, n - 1
    e, b, Qn = d, a * m, comb(n + 1, 2)
    L, C = a * (d - 1) - 1, Fr(a * (d - 2), 2) - 1
    out = []
    u = 0
    while L * u <= d * (a + 1):
        rho = d + u
        for q in range(0, (d - 1) * rho + 1):
            l = rho + q
            if l > m + d: break
            for delta in range(0, rho + 1):
                if L * u + a * delta + C * q > d * (a + 1): continue
                for k in range(rho, min(b, rho + (d - 1) * delta) + 1):
                    if delta > (d - 1) * (k - rho): continue
                    s = b - k
                    if s >= 2 and k < 2 * d - 1: continue                       # (10)
                    if s > 0 and k + l < Qn - 1: continue                       # (Q-out)
                    ts = [t for t in range(0, min(rho, (d - 1) * q) + 1)        # Schur
                          if q <= (d - 1) * t and not (delta == 1 and t > rho - 1)]
                    if not ts: continue
                    hlo = ceil(Fr((d - 1) * rho + delta) + Fr(d - 2, 2) * q)     # (2)
                    hhi = min(d * l, comb(d, 2) * k, floor(Fr(a * d * e + l, a)))  # (6)
                    for h in range(hlo, hhi + 1):
                        for w in range(max(-m, h - d * d), l // a + 1):        # (4), B* >= 0
                            if m + w > n * m: continue
                            j = m + w
                            if w <= d - 1:
                                if l < d + a - 1 + (a - 1) * w: continue        # (7)/(G1)
                            elif l < a * d: continue
                            if any(w + v >= 0 and v * (w + v) <= d and l < d + (a - v) * (w + v)
                                   for v in range(1, m + 1)): continue          # (DG)
                            if m >= n and a <= d:
                                if w < 1 - d: continue                          # (W)
                                if l < a * d and delta + (d - 2) * u + Fr(d - 4, 2) * q > d - a + 1:
                                    continue                                    # (P+)
                            sig = w - (h - d * d)
                            if j >= 1 and sig <= d - 1 and w < d - sig:         # (K-DG)
                                if l < min(a * (d - sig), d - sig + (a - 1) * j): continue
                            if any(not (d == 3 and h < 2 * rho + delta + t)
                                   and hk_ok(n, d, k, rho, delta, h, s, t, Qn) for t in ts):
                                out.append((u, delta, q, l, k, h, w))
        u += 1
    return out


def derived(n, p, m, x):
    a, d = p - 1, n - 1
    u, delta, q, l, k, h, w = x
    return w - (h - d * d), l - a * w, a * m - k       # sigma_w, B*, s


def kzq_ok(n, p, m, x):
    a, d = p - 1, n - 1
    u, delta, q, l, k, h, w = x
    sig, Bst, s = derived(n, p, m, x)
    Qn1 = comb(n + 1, 2) - 1
    Pmin, Pmax = m + d, m + w + Bst                    # rho_i >= d;  dim P^i <= j + B*
    if Pmin > Pmax: return False

    def smax(P):                                       # largest admissible s^i for dim P^i = P
        best = 1 if P - Qn1 + 1 >= 1 else 0
        c = min(m - 2 * d + 1, P - Qn1 + 1, m)
        return max(best, c) if c >= 2 else best

    def best_sum(tot, parts):
        if parts == 1:
            return smax(tot) if Pmin <= tot <= Pmax else -1
        res = -1
        for P in range(Pmin, min(Pmax, tot - (parts - 1) * Pmin) + 1):
            r = best_sum(tot - P, parts - 1)
            if r >= 0: res = max(res, smax(P) + r)
        return res

    for iota in range(0, (a - 1) * Bst + 1):           # (KZ) 2
        bs = best_sum(a * m + l + iota, a)
        if bs >= 0 and bs >= s - d * iota:             # (KZ) 3: sum s^i = s - kappa, kappa <= d iota
            return True
    return False


def level(n, p, m, x):
    """0 = survives everything; otherwise the first filter that removes x."""
    a, d = p - 1, n - 1
    u, delta, q, l, k, h, w = x
    sig, Bst, s = derived(n, p, m, x)
    rho = d + u
    if (a - 1) * Bst < a * d - rho: return 'CH'
    if Bst == 0 and not all(v % a == 0 for v in (rho, l, k, delta, q, h)): return 'KZ5'
    if d == 3 and u == 0 and delta == 1 and k == 5 and s >= 2 and q in (3, 4): return 'S1par7'
    if not kzq_ok(n, p, m, x): return 'KZQ'
    return 'rest'


def m_star(n, p):
    """m from which every filter verdict is independent of m (report par. 2)."""
    a, d = p - 1, n - 1
    L, C = a * (d - 1) - 1, Fr(a * (d - 2), 2) - 1
    kmax = lmax = 0
    u = 0
    while L * u <= d * (a + 1):
        rho = d + u
        for delta in range(0, rho + 1):
            if L * u + a * delta <= d * (a + 1):
                kmax = max(kmax, rho + (d - 1) * delta)
        lmax = max(lmax, rho + (d - 1) * rho)
        u += 1
    Qn = comb(n + 1, 2)
    return max(n, d * d, 2 * d + 1, Qn + 1, lmax - d, -(-((d + 1) * kmax + 2) // a)), kmax, lmax


def main():
    for name, n, p, m1 in GAPS:
        Ms, kmax, lmax = m_star(n, p)
        print('=== %s  <%d,%d,m>, m >= %d   (k <= %d, l <= %d, M* = %d)' % (name, n, p, m1, kmax, lmax, Ms))
        fam, counts = {}, []
        for m in range(m1, M_END + 1):
            raw = profiles(n, p, m)
            lv = {x: level(n, p, m, x) for x in raw}
            for x, v in lv.items():
                fam.setdefault(x, []).append((m, v))
            cnt = tuple([len(raw)] + [sum(1 for v in lv.values() if v not in drop)
                                      for drop in (('CH',), ('CH', 'KZ5', 'S1par7'), ('CH', 'KZ5', 'S1par7', 'KZQ'))])
            counts.append((m, cnt, frozenset(lv.items())))
        # stabilisation: identical verdict sets for all m >= M*
        ref = [c for c in counts if c[0] == Ms][0][2]
        assert all(c[2] == ref for c in counts if c[0] >= Ms), 'not stable'
        print('stable for %d <= m <= %d: yes' % (Ms, M_END))
        print('counts (raw, after CH, after CH+KZ5+S1par7, after KZQ):')
        start = counts[0]
        for i in range(1, len(counts) + 1):
            if i == len(counts) or counts[i][1] != start[1]:
                print('  m = %d..%d: %s' % (start[0], counts[i - 1][0], start[1]))
                if i < len(counts): start = counts[i]
        print('profiles after CH (u, delta, q, l, k, h, w | sigma_w, B*): m-range, removed by')
        for x in sorted(fam):
            vs = fam[x]
            if all(v == 'CH' for _, v in vs): continue
            ms = [mm for mm, _ in vs]
            assert ms == list(range(ms[0], ms[-1] + 1))
            verdicts = sorted({v for _, v in vs})
            sig, Bst, _ = derived(n, p, ms[0], x)
            print('  %s | %d %d : m = %d..%s, %s' % (x, sig, Bst, ms[0], ms[-1] if ms[-1] < M_END else 'end',
                                                    '/'.join(verdicts)))
        print(flush=True)


if __name__ == '__main__':
    main()
```

## Anhang B: Ausgabe von `ch_luecken.py`

„end“ heißt m = 150, nach §2 also alle m. „rest“ heißt: übersteht alle Filter. „KZQ/rest“ bei (2, 1, 2, 7, 6, 12, 3): übersteht nur bei m = 5, fällt für 6 ≤ m ≤ 150 durch (KZ-Q).

```
=== L1  <4,3,m>, m >= 5   (k <= 10, l <= 18, M* = 21)
stable for 21 <= m <= 150: yes
counts (raw, after CH, after CH+KZ5+S1par7, after KZQ):
  m = 5..5: (184, 63, 53, 52)
  m = 6..6: (188, 64, 55, 52)
  m = 7..7: (206, 70, 61, 58)
  m = 8..8: (209, 71, 62, 59)
  m = 9..9: (220, 73, 64, 61)
  m = 10..150: (221, 74, 65, 62)
profiles after CH (u, delta, q, l, k, h, w | sigma_w, B*): m-range, removed by
  (0, 1, 1, 4, 5, 8, 0) | 1 4 : m = 5..end, rest
  (0, 1, 2, 5, 5, 8, 0) | 1 5 : m = 5..end, rest
  (0, 1, 2, 5, 5, 8, 1) | 2 3 : m = 5..end, rest
  (0, 1, 2, 5, 5, 9, 1) | 1 3 : m = 5..end, rest
  (0, 1, 3, 6, 5, 9, 0) | 0 6 : m = 5..end, S1par7
  (0, 1, 3, 6, 5, 9, 1) | 1 4 : m = 5..end, S1par7
  (0, 1, 3, 6, 5, 10, 1) | 0 4 : m = 5..end, S1par7
  (0, 1, 4, 7, 5, 9, 0) | 0 7 : m = 5..end, S1par7
  (0, 1, 4, 7, 5, 9, 1) | 1 5 : m = 5..end, S1par7
  (0, 1, 4, 7, 5, 9, 2) | 2 3 : m = 5..end, S1par7
  (0, 1, 4, 7, 5, 10, 1) | 0 5 : m = 5..end, S1par7
  (0, 1, 4, 7, 5, 10, 2) | 1 3 : m = 5..end, S1par7
  (0, 1, 4, 7, 5, 11, 2) | 0 3 : m = 5..5, S1par7
  (0, 2, 2, 5, 5, 9, 1) | 1 3 : m = 5..end, rest
  (0, 2, 2, 5, 6, 9, 1) | 1 3 : m = 5..end, rest
  (0, 2, 2, 5, 7, 9, 1) | 1 3 : m = 5..end, rest
  (0, 2, 3, 6, 5, 10, 1) | 0 4 : m = 5..end, rest
  (0, 2, 3, 6, 6, 10, 1) | 0 4 : m = 5..end, rest
  (0, 2, 3, 6, 7, 10, 1) | 0 4 : m = 5..end, rest
  (0, 2, 4, 7, 5, 10, 1) | 0 5 : m = 5..end, rest
  (0, 2, 4, 7, 5, 10, 2) | 1 3 : m = 5..end, rest
  (0, 2, 4, 7, 5, 11, 2) | 0 3 : m = 5..5, rest
  (0, 2, 4, 7, 6, 10, 1) | 0 5 : m = 5..end, rest
  (0, 2, 4, 7, 6, 10, 2) | 1 3 : m = 5..end, rest
  (0, 2, 4, 7, 6, 11, 2) | 0 3 : m = 5..end, rest
  (0, 2, 4, 7, 7, 10, 1) | 0 5 : m = 5..end, rest
  (0, 2, 4, 7, 7, 10, 2) | 1 3 : m = 5..end, rest
  (0, 2, 4, 7, 7, 11, 2) | 0 3 : m = 5..end, rest
  (0, 2, 5, 8, 5, 11, 2) | 0 4 : m = 5..5, rest
  (0, 2, 5, 8, 6, 11, 2) | 0 4 : m = 5..end, rest
  (0, 2, 5, 8, 7, 11, 2) | 0 4 : m = 5..end, rest
  (0, 2, 6, 9, 6, 11, 2) | 0 5 : m = 6..end, rest
  (0, 2, 6, 9, 6, 11, 3) | 1 3 : m = 6..end, rest
  (0, 2, 6, 9, 6, 12, 3) | 0 3 : m = 6..end, rest
  (0, 2, 6, 9, 7, 11, 2) | 0 5 : m = 6..end, rest
  (0, 2, 6, 9, 7, 11, 3) | 1 3 : m = 6..end, rest
  (0, 2, 6, 9, 7, 12, 3) | 0 3 : m = 6..end, rest
  (0, 3, 4, 7, 5, 11, 2) | 0 3 : m = 5..5, rest
  (0, 3, 4, 7, 6, 11, 2) | 0 3 : m = 5..end, rest
  (0, 3, 4, 7, 7, 11, 2) | 0 3 : m = 5..end, rest
  (0, 3, 4, 7, 8, 11, 2) | 0 3 : m = 5..end, rest
  (0, 3, 4, 7, 9, 11, 2) | 0 3 : m = 5..end, rest
  (0, 3, 6, 9, 6, 12, 3) | 0 3 : m = 6..end, rest
  (0, 3, 6, 9, 7, 12, 3) | 0 3 : m = 6..end, rest
  (0, 3, 6, 9, 8, 12, 3) | 0 3 : m = 6..end, rest
  (0, 3, 6, 9, 9, 12, 3) | 0 3 : m = 6..end, rest
  (1, 1, 2, 6, 5, 10, 1) | 0 4 : m = 5..end, rest
  (1, 1, 2, 6, 5, 10, 2) | 1 2 : m = 5..end, rest
  (1, 1, 2, 6, 5, 11, 2) | 0 2 : m = 5..5, rest
  (1, 1, 2, 6, 6, 10, 1) | 0 4 : m = 5..end, rest
  (1, 1, 2, 6, 6, 10, 2) | 1 2 : m = 5..end, rest
  (1, 1, 2, 6, 6, 11, 2) | 0 2 : m = 5..end, rest
  (1, 1, 3, 7, 5, 11, 2) | 0 3 : m = 5..5, rest
  (1, 1, 3, 7, 6, 11, 2) | 0 3 : m = 5..end, rest
  (1, 1, 4, 8, 5, 11, 2) | 0 4 : m = 5..5, rest
  (1, 1, 4, 8, 5, 11, 3) | 1 2 : m = 5..5, rest
  (1, 1, 4, 8, 6, 11, 2) | 0 4 : m = 5..end, rest
  (1, 1, 4, 8, 6, 11, 3) | 1 2 : m = 5..end, rest
  (1, 1, 4, 8, 6, 12, 3) | 0 2 : m = 5..end, rest
  (1, 1, 5, 9, 6, 12, 3) | 0 3 : m = 6..end, rest
  (1, 1, 6, 10, 6, 12, 3) | 0 4 : m = 7..end, rest
  (1, 1, 6, 10, 6, 12, 4) | 1 2 : m = 7..end, rest
  (1, 1, 6, 10, 6, 13, 4) | 0 2 : m = 7..end, rest
  (1, 2, 2, 6, 5, 11, 2) | 0 2 : m = 5..5, rest
  (1, 2, 2, 6, 6, 11, 2) | 0 2 : m = 5..end, rest
  (1, 2, 2, 6, 7, 11, 2) | 0 2 : m = 5..end, rest
  (1, 2, 2, 6, 8, 11, 2) | 0 2 : m = 5..end, rest
  (1, 2, 4, 8, 6, 12, 3) | 0 2 : m = 5..end, rest
  (1, 2, 4, 8, 7, 12, 3) | 0 2 : m = 5..end, rest
  (1, 2, 4, 8, 8, 12, 3) | 0 2 : m = 5..end, rest
  (1, 2, 6, 10, 6, 13, 4) | 0 2 : m = 7..end, rest
  (1, 2, 6, 10, 7, 13, 4) | 0 2 : m = 7..end, rest
  (1, 2, 6, 10, 8, 13, 4) | 0 2 : m = 7..end, rest
  (1, 2, 8, 12, 7, 14, 5) | 0 2 : m = 9..end, rest
  (1, 2, 8, 12, 8, 14, 5) | 0 2 : m = 9..end, rest
  (2, 0, 1, 6, 5, 11, 2) | 0 2 : m = 5..5, rest
  (2, 0, 2, 7, 5, 11, 2) | 0 3 : m = 5..5, rest
  (2, 0, 2, 7, 5, 11, 3) | 1 1 : m = 5..5, rest
  (2, 1, 2, 7, 6, 12, 3) | 0 1 : m = 5..end, KZQ/rest
  (2, 1, 2, 7, 7, 12, 3) | 0 1 : m = 5..end, rest
  (2, 1, 4, 9, 6, 13, 4) | 0 1 : m = 6..end, KZQ
  (2, 1, 4, 9, 7, 13, 4) | 0 1 : m = 6..end, rest
  (2, 1, 6, 11, 7, 14, 5) | 0 1 : m = 8..end, rest
  (2, 1, 8, 13, 7, 15, 6) | 0 1 : m = 10..end, rest
  (3, 0, 0, 6, 6, 12, 3) | 0 0 : m = 5..end, KZQ
  (3, 0, 2, 8, 6, 13, 4) | 0 0 : m = 5..end, KZ5

=== L2  <4,4,m>, m >= 6   (k <= 9, l <= 15, M* = 13)
stable for 13 <= m <= 150: yes
counts (raw, after CH, after CH+KZ5+S1par7, after KZQ):
  m = 6..6: (12, 3, 2, 2)
  m = 7..150: (13, 3, 2, 2)
profiles after CH (u, delta, q, l, k, h, w | sigma_w, B*): m-range, removed by
  (0, 1, 4, 7, 5, 9, 1) | 1 4 : m = 6..end, S1par7
  (0, 2, 6, 9, 6, 11, 2) | 0 3 : m = 6..end, rest
  (0, 2, 6, 9, 7, 11, 2) | 0 3 : m = 6..end, rest

=== L3  <5,3,m>, m >= 5   (k <= 16, l <= 24, M* = 41)
stable for 41 <= m <= 150: yes
counts (raw, after CH, after CH+KZ5+S1par7, after KZQ):
  m = 5..5: (94, 12, 12, 12)
  m = 6..6: (131, 13, 13, 13)
  m = 7..7: (145, 13, 13, 13)
  m = 8..8: (154, 13, 13, 13)
  m = 9..150: (155, 13, 13, 13)
profiles after CH (u, delta, q, l, k, h, w | sigma_w, B*): m-range, removed by
  (0, 1, 3, 7, 7, 16, 1) | 1 5 : m = 5..end, rest
  (0, 1, 4, 8, 7, 17, 1) | 0 6 : m = 5..end, rest
  (0, 1, 4, 8, 7, 17, 2) | 1 4 : m = 5..end, rest
  (0, 1, 4, 8, 7, 18, 2) | 0 4 : m = 5..end, rest
  (0, 1, 5, 9, 7, 18, 2) | 0 5 : m = 5..end, rest
  (0, 1, 6, 10, 7, 19, 3) | 0 4 : m = 6..end, rest
  (0, 2, 2, 6, 8, 16, 1) | 1 4 : m = 5..end, rest
  (0, 2, 2, 6, 9, 16, 1) | 1 4 : m = 5..end, rest
  (0, 2, 2, 6, 10, 16, 1) | 1 4 : m = 5..end, rest
  (0, 2, 4, 8, 7, 18, 2) | 0 4 : m = 5..end, rest
  (0, 2, 4, 8, 8, 18, 2) | 0 4 : m = 5..end, rest
  (0, 2, 4, 8, 9, 18, 2) | 0 4 : m = 5..end, rest
  (0, 2, 4, 8, 10, 18, 2) | 0 4 : m = 5..end, rest

=== L4  <6,3,m>, m >= 6   (k <= 25, l <= 35, M* = 76)
stable for 76 <= m <= 150: yes
counts (raw, after CH, after CH+KZ5+S1par7, after KZQ):
  m = 6..6: (4, 0, 0, 0)
  m = 7..150: (5, 0, 0, 0)
profiles after CH (u, delta, q, l, k, h, w | sigma_w, B*): m-range, removed by
```

## Anhang C: Kontrolle der Handherleitungen, `hand_check.py`

Das Skript benutzt nur die Ungleichungen aus §3, §4 und §6. Es soll zeigen, dass die Prosa keine Ungleichung übersieht, die sie behauptet.

```python
"""Check of the hand derivations in par. 3-6: only the inequalities named in the prose.
Variables u, delta, q, sigma, w, h, k over generous boxes; m enters only via s = a m - k."""
from math import ceil
def hand(n, p, m, use_s17=False, use_hk_k5=False):
    a, d = p - 1, n - 1
    Qn1 = (d + 1) * (d + 2) // 2 - 1
    res = set()
    for u in range(0, 6):
        rho = d + u
        for q in range(0, 2 * (d - 1) * rho + 1):
            l = rho + q
            if l > m + d: continue
            for delta in range(0, rho + 1):
                for k in range(rho, rho + (d - 1) * delta + 1):
                    s = a * m - k
                    if s < 0: continue
                    if s >= 2 and k < 2 * d - 1: continue                     # (10)
                    if s > 0 and k + l < Qn1: continue                        # (Q-out)
                    if d == 3:
                        tmin = ceil(q / 2)                                    # q <= 2t
                        if delta == 1 and tmin > rho - 1: continue            # Schur, delta = 1
                        hmin = 2 * rho + delta + tmin
                    else:
                        hmin = ceil((d - 1) * rho + delta + (d - 2) * q / 2)  # (2)
                    for sig in range(0, d + 1):
                        if d >= 4 or a == 3:                                  # (K-DG-Kette)
                            if a * sig < a * d - l: continue
                        for h in range(hmin, hmin + 3 * d):
                            w = h - d * d + sig                               # definition of sigma
                            if a * (a - 1) * w > a * u + (a - 1) * q: continue   # (CH) as w <= u/(a-1) + q/a
                            if w <= d - 1 and l < d + a - 1 + (a - 1) * w: continue  # (7)
                            if use_s17 and d == 3 and u == 0 and delta == 1 and k == 5 and s >= 2 and q in (3, 4): continue
                            if use_hk_k5 and (n, p) == (4, 4) and k == 5 and delta == 2: continue
                            res.add((u, delta, q, l, k, h, w, sig))
    return res
for m in range(6, 40): assert not hand(6, 3, m), m
print('L4: empty for 6 <= m < 40')
for m in (6, 7, 20, 39):
    print('L2 m=%d:' % m, sorted(hand(4, 4, m, True, True)))
for m in (5, 6, 20, 39):
    r = hand(5, 3, m); print('L3 m=%d: %d' % (m, len(r)), sorted(r) if m == 6 else '')
```

Ausgabe:

```
L4: empty for 6 <= m < 40
L2 m=6: [(0, 2, 6, 9, 6, 11, 2, 0), (0, 2, 6, 9, 7, 11, 2, 0)]
L2 m=7: [(0, 2, 6, 9, 6, 11, 2, 0), (0, 2, 6, 9, 7, 11, 2, 0)]
L2 m=20: [(0, 2, 6, 9, 6, 11, 2, 0), (0, 2, 6, 9, 7, 11, 2, 0)]
L2 m=39: [(0, 2, 6, 9, 6, 11, 2, 0), (0, 2, 6, 9, 7, 11, 2, 0)]
L3 m=5: 12 
L3 m=6: 13 [(0, 1, 3, 7, 7, 16, 1, 1), (0, 1, 4, 8, 7, 17, 1, 0), (0, 1, 4, 8, 7, 17, 2, 1), (0, 1, 4, 8, 7, 18, 2, 0), (0, 1, 5, 9, 7, 18, 2, 0), (0, 1, 6, 10, 7, 19, 3, 0), (0, 2, 2, 6, 8, 16, 1, 1), (0, 2, 2, 6, 9, 16, 1, 1), (0, 2, 2, 6, 10, 16, 1, 1), (0, 2, 4, 8, 7, 18, 2, 0), (0, 2, 4, 8, 8, 18, 2, 0), (0, 2, 4, 8, 9, 18, 2, 0), (0, 2, 4, 8, 10, 18, 2, 0)]
L3 m=20: 13 
L3 m=39: 13
```

Zur Lesart: Bei L2 ist der Ausschluss von k = 5 durch (HK+) und (P-sub) (§6, Schritt 7) im Skript als Schalter `use_hk_k5` eingetragen und nicht nachgerechnet. Die volle Abzählung in Anhang A rechnet ihn nach.
