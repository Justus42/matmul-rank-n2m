Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Gegenlesung der kleinen Kerne bei ⟨4,2,6⟩ und ⟨4,2,7⟩

Modell: Gemini 4 Neon, Reasoning-Stufe hoch.

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Lesestand 812e67dc8389bf00db2baaf5bc69b83a1ddfa413. Lies nur:

- `erkundung/n2n/chatgpt-n4-kleine-kerne.md`, §§1 bis 4
- `erkundung/n2n/begleitchat-lesenotiz-n4-kleine-kerne.md`, Abschnitt „Kettenschluss für m = 6 und m = 7“

**Ziel (nur eins):** Tragen der Ausschluss der fünf Profile mit dim D = 1 und der Kettenschluss für m = 6 und 7?

**Prüfe genau diese vier Punkte:**

1. §2.1: das Lemma (Qmin), dim Σ_i f_i(U_*) ≥ 10 − m, auch in Charakteristik 2.
2. §3: die Ausschlüsse der vier Profile bei m = 6, einschließlich des Basiswechsels in §3.2.
3. §4: das Stern-Invarianz-Lemma (SI) und der Ausschluss von (4, 8, 11, 1) bei m = 7.
4. Der Kettenschluss der Lesenotiz: Sind die fünf Profile bei m = 6 und 7 genau der Rest, gegeben δ ≤ 1, 3ρ + 2δ ≤ m + 7, dim D ≥ m − ρ − 2δ, (K5) und der Ausschluss von dim D = m − 5 für m ≥ 7? Die Ausschlüsse selbst sind übernommen.

**Abbruchregel:** Findest du bei Punkt 1 eine Lücke, beschreibe sie und mach mit Punkt 4 weiter. Keine eigenen neuen Beweise, keine anderen Profile.

**Form:** Markdown-Datei `erkundung/n2n/antigravity-gegenlesung-kleine-kerne.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Je Punkt ein Urteil „trägt“, „trägt mit Reparatur“ (Reparatur ausschreiben) oder „Lücke“ (Stelle nennen). Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“. Formeln als Text. Lege die Datei auf einem eigenen Branch ab und öffne einen Pull Request an `main`.
