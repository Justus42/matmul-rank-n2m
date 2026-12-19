Außerhalb der Stufen, kein Status.

# Auftrag an Gemini Deep Research: Prior-Art-Check zur Schnittgeraden-Formel

Dieser Text geht als ein einziger Prompt an Gemini Deep Research. Repo-Zugriff ist nicht nötig, alles Nötige steht im Prompt.

---

Ich suche nach Literatur (Artikel, Bücher, Preprints, Dissertationen bis Dezember 2026) zu einer konkreten Formel für den **exakten Tensorrang** (nicht Grenzrang/border rank) rechteckiger Matrixmultiplikation ⟨n,p,m⟩, also (n×p)-Matrix mal (p×m)-Matrix.

**Die Formel:** Für h = np − 1 und m = C(k,h) mit k verschiedenen Elementen eines Körpers K gilt
R_K(⟨n,p,m⟩) ≤ (n+p)·m + C(k, h−1).

Über einem endlichen Körper F_q mit q ≥ h folgt daraus für die asymptotische Steigung L = lim R(⟨n,p,m⟩)/m die Schranke L ≤ n + p + h/(q − h + 1). Über unendlichen Körpern folgt R(⟨n,p,m⟩) − (n+p)m = O(m^{1−1/h}).

**Die Konstruktion dahinter:**
- Spalten sind indiziert durch h-Teilmengen I von k Parametern. Jeder Spalte entspricht das Polynom a_I(Z) = ∏_{i∈I}(1 − t_i Z) vom Grad ≤ h, gelesen als n×p-Matrix.
- Es gibt k Rang-eins-Matrizen B_t[r,c] = t^{p(n−1−r)+(p−1−c)}, das ist die Auswertung eines Polynoms in umgekehrter Reihenfolge. Je h+1 davon zusammen mit einer Ankermatrix bilden eine Basis (MDS-Lage).
- Pro (h−1)-Teilmenge S, also pro „Schnittgerade“ durch alle Spalten S ∪ {i}, gibt es genau ein Korrekturprodukt.
- Die Grundoperation (n+p)m entsteht als P·D_A − D_A·Q mit Diagonalskalierung durch λ_I(A) = ⟨A, a_I⟩.

**Bitte prüfe gezielt:**
1. Gibt es diese Formel oder eine äquivalente obere Schranke für den exakten Rang (auch als Spezialfall, in anderer Notation, als Folgerung einer MDS-, Reed–Solomon-, Lagrange- oder Interpolationskonstruktion)? Zu prüfen sind besonders:
   - Bini, Capovani, Lotti, Romani;
   - Schönhage;
   - Bürgisser–Clausen–Shokrollahi (Algebraic Complexity Theory, Kapitel zu rechteckiger Multiplikation und Kodierungstheorie);
   - Alekseev (Rang von ⟨n,p,m⟩ über endlichen Körpern);
   - Brockett–Dobkin;
   - Ja'Ja';
   - Grigoriev;
   - Shitov;
   - Arbeiten 2020–2026 zu „asymptotic rank of rectangular matrix multiplication“, „finite field tensor rank“, „rank of ⟨n,p,m⟩ for large m“, „Kruskal–Katona“ oder „joints problem“ in Verbindung mit Tensorrang.
2. Ist bekannt, dass lim R(⟨n,p,m⟩)/m = n + p über unendlichen Körpern gilt (für n,p ≥ 3 bzw. min(n,p) = 2, max(n,p) ≥ 4)? Ist bekannt, dass dieser Grenzwert über endlichen Körpern echt größer ist (Abstand der Ordnung 1/q)?
3. Gibt es bekannte Verbindungen zwischen dem Joints-Problem (Guth–Katz, Quilodrán, Yu–Zhao, Chao–Yu) und Tensorrang-Korrekturen dieser Art?

**Liefere:** einen Bericht mit
- einer Tabelle: Quelle, genaue Fundstelle (Seite oder Satz), was dort steht, ob es die Formel ganz, teilweise oder nicht abdeckt;
- einer klaren Antwort auf Frage 1 (ja / teilweise / nein, mit Begründung);
- einer Liste der Quellen, die du nicht einsehen konntest.

Unterscheide streng zwischen exaktem Rang und Grenzrang. Ähnliche Interpolationsideen für Grenzrang reichen nicht als Vorwegnahme.
