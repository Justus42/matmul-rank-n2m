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
