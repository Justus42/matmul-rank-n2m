Außerhalb der Stufen, kein Status.

# Auftrag an Gemini Deep Research: Prior-Art-Check zum projektiven Kommutator

Ein einziger Prompt. Ergebnis als Bericht (PDF) an Justus. Keine Repo-Arbeit durch GDR.

**Prompt (kopierbar):**

> Prüfe die Fachliteratur (Algebraic Complexity Theory, bilineare Komplexität, Matrixmultiplikation über endlichen Körpern, Polynom- und Reed–Muller-Codes) darauf, ob die folgende Konstruktion oder Schranke schon bekannt ist.
>
> Konstruktion: Für die Matrixmultiplikation ⟨n,p,m⟩ (n×p mal p×m) über F_q mit q ≥ 3 setze s = np und N_s = (q^s−1)/(q−1). Dann gilt R(⟨n,p,N_s⟩) ≤ (n+p)·N_s + s·N_{s−1}. Daraus folgt für den Grenzwert lim R/m über F_q eine obere Schranke von unter n + p + s/q. Der Beweis identifiziert die Spalten mit homogenen Polynomen vom Restgrad 1 modulo q−1 in s Variablen mit Einzelgraden kleiner q. Er schreibt das Produkt als Differenz eines Kommutators aus formaler Ableitung (im Quotienten K[x]/(x_e^q)) und punktweiser Multiplikation (im Quotienten K[x]/(x_e^q − x_e)) und wertet an je einem Vertreter jedes Punkts des projektiven Raums P^{s−1}(F_q) aus. Die Korrektur besteht aus den Koeffizienten von x_e^{q−1} und kostet s·N_{s−1} Produkte.
>
> Fragen:
> 1. Ist diese Konstruktion, eine gleichwertige oder eine stärkere bekannt, etwa als Variante von Interpolations- oder Auswertungsalgorithmen (Bini, Schönhage, Strassen, Chudnovsky–Chudnovsky, Algorithmen über algebraischen Kurven) oder in der Literatur zu Reed–Muller- und projektiven Reed–Muller-Codes?
> 2. Welche expliziten oberen Schranken für lim R(⟨n,p,m⟩)/m über festem F_q, die den Abstand zu n+p als Funktion von q angeben, sind bekannt? Vergleiche insbesondere mit A. Ivanov, „Distinguishing fields by matrix multiplication rank“ (github.com/AIV5/mmfield, Dezember 2026). Dort ist die obere Schranke p(np−1)/q für den Abstand.
> 3. Gibt es bekannte Verfahren, die die Ableitungs-/Auswertungs-Differenz (statt einer vollständigen Rekonstruktion der Zwischenprodukte) ausnutzen?
>
> Nenne bei jeder Fundstelle Autor, Jahr, Abschnitt und ob du den Volltext gelesen hast. Schreibe ausdrücklich, welche Quellen du nicht einsehen konntest.
