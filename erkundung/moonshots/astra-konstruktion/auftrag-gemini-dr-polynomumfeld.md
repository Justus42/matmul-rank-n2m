Außerhalb der Stufen, kein Status.

# Auftrag an Gemini Deep Research: Polynomumfeld von Astras Konstruktion

Wache für die laufende Forschung, keine maßgebliche Wache vor einer Einreichung. Ein Prompt, ein PDF-Bericht.

**Kontext.** R(⟨n,p,m⟩) ist der Tensorrang der Multiplikation einer n×p- mit einer p×m-Matrix; n, p fest, m wächst. Eine Konstruktion (GPT 6.3 Astra, Dezember 2026, im Projekt nachgerechnet) fasst die m Spalten als homogene Polynome vom Grad d in np Variablen auf (m = N_d = dim P_d). Die linke Matrix wird zur Linearform a = Σ A_ik X_ik. Mit D_i(f) = Σ_k ∂_ik f_k gilt die Produktregel (AB)_i = D_i(a f) − a·D_i(f). Die p Produkte a·f_k und die n Produkte a·D_i(f) werden durch Auswertung an Punkten und Interpolation berechnet. Daraus folgt R(⟨n,p,N_d⟩) ≤ n·N_d + p·N_{d+1} über jedem unendlichen Körper (über F_q ab q ≥ d + 1), also Steigung n + p. Mit bekannten Untergrenzen folgt lim R/m = n + p für min(n,p) ≥ 2, max(n,p) ≥ 4. Über festem F_q gibt es Untergrenzen mit echt größerer Steigung (z. B. ⟨5,2,m⟩ über F₂: R ≥ 441m/62).

**Fragen.**

1. **Vorläufer.** Steht die Konstruktion oder die Schranke (n+p)m + o(m) in der Literatur? Besonders: Bürgisser–Clausen–Shokrollahi, Kapitel zu polynomialer Arithmetik, Differentialmethoden und bilinearer Komplexität; Pans trilineare Aggregation; Kommutator- oder Weyl-Algebra-Tricks; Rang der Multiplikation mit einer Linearform in Polynomringen; Alder–Strassen.
2. **Endliche Körper.** Was ist über den Rang der Multiplikation P_1 × P_e → P_{e+1} in vielen Variablen über festem kleinem F_q bekannt? Gemeint sind Interpolation auf Kurven oder Varietäten (Chudnovsky–Chudnovsky, Shparlinski–Tsfasman–Vlăduţ, Ballet, Randriambololona), Punkte höheren Grades und Untergrenzen. Was ersetzt die Bedingung „q ≥ d + 1 Punkte“? Gibt es bekannte Ergebnisse, dass die Steigung von R(⟨n,p,m⟩) vom Körper abhängt?
3. **Zweiter Term.** Was ist über R(⟨n,p,m⟩) − (n+p)m bekannt, also beschränkt oder unbeschränkt? Was weiß man über Grenzrang (n+p)m + O(1), etwa über abgeschnittene Polynomalgebren in Charakteristik p?
4. **Asymptotisches Spektrum.** Hat „Euclidean geometry in the asymptotic spectrum of tensors“ (OpenAI-Repo math, 24.11.2026) oder verwandte Spektralpunkt-Arbeiten Folgen für lineare Steigungen bei festem n, p? Ein Absatz genügt.
5. **⟨2,3,m⟩.** Aktueller Stand der unteren und oberen Steigung über beliebigen und über unendlichen Körpern.

**Form.** PDF-Bericht. Je Befund: Quelle mit Link, genaue Stelle (Satz, Abschnitt, Gleichung), Körperbedingung, Lesetiefe (Volltext, Abstract, Inhaltsverzeichnis). Ein Nichtfund ist kein Neuheitsnachweis; nicht zugängliche Quellen ausdrücklich nennen. Keine GitHub-Codesuche. Abbruch, wenn die fünf Fragen beantwortet oder als nicht auffindbar ausgewiesen sind.
