Außerhalb der Stufen, kein Status.

# Prompt für Claude Fable (Bridge-Batch, Denkstufe high, Ausgabe 128.000): Kerne mit Umleitungssternen in Ceva-Punkten für ⟨3,2,m⟩ unter 54/11

Dieser Text geht wörtlich als Prompt an Fable. Angehängt sind vier Dateien:
- `erkundung/stufe16/eintragstext-pappus.md`
- `erkundung/moonshots/openrouter/astra-32m-dichte-netze.md`
- `erkundung/moonshots/chatgpt-486er-produktraum.md`
- `erkundung/moonshots/chatgpt-ausnahmeterm-481-98.md`

Fable hat sonst keinen Repo-Zugriff.

---

Du bist ein Forschungsmathematiker für algebraische Komplexität und Inzidenzgeometrie. Antworte auf Deutsch als Markdown-Bericht. Kennzeichne jede Aussage als „hergeleitet“, „übernommen (Quelle)“, „gerechnet“ oder „offen“. Statuswörter wie „bewiesen“ oder „gelöst“ verwendest du nicht.

**Die Frage.** R_K(m) ist der Tensorrang von ⟨3,2,m⟩ über dem Körper K. Die beste bekannte obere Steigung über Körpern mit mindestens drei Elementen ist 54/11 ≈ 4,909. Sie kommt von einem 486er bei m = 99 (Anhänge 1 und 3): 18 Dreiecksatome auf einem Neun-Punkte-Netz, 27 Umleitungssterne, Sternbasen. Die beste bekannte Untergrenze der Steigung ist 165/34 ≈ 4,853.

**Was seit heute bekannt ist.**
- **Kapazitätsschranke (Anhang 2):** GPT 6.3 Astra hat für Kerne aus Dreiecksatomen mit beliebig gekoppelten Umleitungen und Sternbasen 22r ≥ 108m + 30σ + 15h + b hergeleitet, also 11r ≥ 54m. Der Mechanismus ist der Normalenoperator Λ: Jede zusätzliche Gewichtsdimension trägt höchstens zwei weitere Kernterme. Der 486er ist genau der Gleichheitsfall (T = 18, n = 108, d = 27).
- **Gegenlesung durch Claude Opus:**
  - §§1–3 und §5 tragen. Die Rangschranke (22) trägt mit einem ergänzten Schritt: Für ein Atom t, für das die Gerade L keine Seite ist, haben alle Terme der Gruppe (v, L) dasselbe Paar alter Sterne {a_t, b_t}. Wählt man die Orientierung einheitlich, wird die Gruppenschranke 2 dim W_{v,L} linear.
  - Am 486er gerechnet: rk Λ = rk Λ_w = 216 = 6T + 4d, Gleichheit in (20), (21) und (22).
- **Die Lücke im Geometrie-Lemma (19):** Astras Fallunterscheidung übersieht die drei **Ecktransversalen** eines Atoms, also die Geraden von einer Ecke X zum gegenüberliegenden Seitenpunkt A, dazu YB und ZC. Zwischen den sechs Punkten eines Atoms gibt es neun Geraden, nicht sechs. Liegt ein Umleitungsstern p auf allen drei Ecktransversalen, also in einem **Ceva-Punkt** des Atoms (etwa der Schwerpunkt bei Seitenmitten über ℚ), hat das Paar (v, t) drei nutzbare Geraden statt zwei. Mit der Zusatzbedingung „kein Ceva-Punkt“ gilt 11r ≥ 54m. Ohne sie liefert dieselbe Rechnung nur Σ_L dim W_{v,L} ≤ 3q_v, rk Λ_w ≤ 6T + 6d und bei σ = h = b = 0 nur m ≥ 19T/4, also r ≥ 93m/19 ≈ 4,895 < 54/11.
- **Im Pappus-Netz** gehen die Ecktransversalen durch fehlende Punkte. Ceva-Punkte kommen dort nicht vor.
- **Ausnahmeterm (Anhang 4, Dot):** Im F108-Netz liefert kein einzelner Kernterm neuen Inzidenztyps (ein alter und zwei zusätzliche Sterne, drei zusätzliche, drei alte) die fehlende Kapazität für 481 auf 98. Dot zeigt dabei, dass die Gewichtsräume zusätzlicher Sterne verschiedener Farben sich nur in null schneiden.

**Hauptziel.** Ein Kern der Dreiecks- und Umleitungsbauart, dessen Umleitungssterne ganz oder teilweise in Ceva-Punkten der Atome liegen, mit Steigung unter 54/11. Dafür ist alles erlaubt:
- ein neues Netz oder eine neue Konfiguration statt des Neun-Punkte-Netzes, über ℚ, einem Zahlkörper oder einem endlichen Körper, mit Farben, Atomen, Umleitungen und Sternen nach Anhang 3 oder in einer naheliegenden Verallgemeinerung;
- Atome, die sich Ceva-Punkte teilen;
- jede Kopplung der Umleitungsgewichte.

Nenne die Parameter T, n, d, j, m, r und die Kapazitätsrechnung. Prüfe, wenn möglich, den Normalenrang (rk Λ = 2n bei h = 0) und die Spannbedingung (3) aus Anhang 2. Prüfe auch, ob die erhöhte Kapazität überhaupt ausgeschöpft werden kann. Dots Befund zu den Farben und Astras Farbbedingung 5 sind mögliche Hindernisse. Eine vollständige Brent-Prüfung ist nicht nötig. Die macht danach Dot mit seinem Gerüst. Gib so viele Daten an, dass er den Kandidaten bauen kann.

**Alternativ.** Ein klares Hindernis: warum Ceva-Punkte die Kapazität 3q_v in dieser Bauart nicht ausschöpfen können. Liefere dann die korrekte Schranke für Kerne mit Ceva-Punkten, ob 54/11 oder etwas dazwischen, und benenne den nächsten Umbau, der noch offen bleibt.

Du hast freie Hand beim Weg. Wenn dir eine ganz andere Bauart unter 54/11 einfällt, ist sie ebenso willkommen.

**Form.** Bericht mit Kurztabelle oben: Aussage, Belegart, fehlender Schritt. Abbruch, wenn ein Kandidat mit Parametern und linearen Tests vorliegt oder ein Hindernis klar benannt ist.
