Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6TZ: H6 bei θ ≥ 2 im Profil 14.3, Resträume nach dem binären Filter

- **Ziel:** H6 bei θ ≥ 2 entscheiden (Profil 14.3, π′ = 2; Tupel (0,1,1), (1,1,1), (2,1,1); neun Labeltypen). Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-theta-zwei.md` (Zweig `begleitchat-auftrag-h6-theta-zwei`). Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-theta-zwei.md` und der gleichnamige Ordner.
- **Was trägt (siehe Bericht §§3–4):**
  - Der binäre Filter aus Satz L, dem gemeinsamen K-Schnitt und B′ (Dot, `chatgpt-14-3-theta-zwei-binaer`) lässt sich auf alle binären H6-Zeilen mit θ ≥ 2 übertragen. Er schließt den größten Teil der Zeilen aus, vollständig aber nur den binären Typ (2,1,1), θ = 2, δ = (0,2,2).
  - Alle übrigen binären Zeilen sind **ungesättigt** (Σκ_c < 3 + θ). Dort ist B′ nicht anwendbar, weil die Farbhüllen nicht direkt sein müssen.
- **Idee und Scheitern, binärer Rest:**
  1. **Suche über Labelmasken.** Trägt bis zum Restregister. Weiter kommt sie nicht, weil die Überlebenden das Kernbudget nicht ausschöpfen.
  2. **Verallgemeinerter Punktpreis ohne Direktheit.** Ansatz |Ω| ≤ 2(u_c + s_c) + ε + γ mit ε = Σu_c − 24 und γ = dim Γ_c (Familien, deren Farbbilder alle verschwinden). Scheitert:
     - Der skalare Teil Γ auf den 42 geordneten Punktpaaren hat Dimension 16 und Mindestgewicht 6 (35 Wörter, darunter die sieben Geradenwörter aus allen sechs geordneten Paaren einer Geraden). γ = 0 ist also nicht automatisch.
     - Für die ρ = 1-Überlebenden des Tupels (0,1,1) (|Ω| = 17) mit u = (7,7,11) und ε = 1 gibt die Schranke 15 + γ. Ein Ausschluss bräuchte γ ≤ 1. Eine obere Schranke für γ fehlt.
     - Für die θ = 3-Überlebenden mit ρ = 0 reicht die Schranke selbst bei γ = 0 nicht.
  3. Nicht durchgeführt: der einseitige Fünf-Richtungen-Satz (H6 §3) für die ρ = 1-Zeilen.
- **Idee und Scheitern, nichtbinärer Teil:**
  1. **Keilstruktur** (r_σ = 1, θ = 2). In den Typen mit einer Farbe δ_c = 0 ist die Keilform dort null, und die beiden anderen Farbkeile stimmen auf D überein. Ist diese Abbildung D → a₀ ∧ A ein Isomorphismus, so liegen alle aktiven Ω einer Klasse auf einer festen Geraden durch a₀. Das ist eine Strukturaussage, kein Ausschluss.
  2. **Satz P.** Die Bilanz lässt wie bei H4 eine Einheit frei (Σκ ≤ 1 + ω_L). Kein Ausschluss.
  3. Die Längenrouten aus V-OTZL wurden nicht neu angesetzt; ihr Scheitern im Typ (3,1) gilt dort.
- **Was man daraus lernt:**
  - Im binären Teil hängt alles an einem Preis für nicht direkte Farbhüllen. Die Überlebenden haben Σκ_c = 4 oder 5 bei Budget 5, 6 oder 7.
  - Bei θ = 2 überleben nur Zeilen mit einer vollen reinen Relation. Ein Teil davon (Farbe mit dim D_c = 13, 14) fiele vielleicht schon mit einer schärferen lokalen Aussage über reine Relationen und Labelvergleiche.
  - Im nichtbinären Teil muss nach Satz M die Länge eingehen. Lokale Label-, Keil- und Budgetdaten genügen nicht.
- **Wiedereinstieg:**
  - Eine obere Schranke für γ (gemeinsame α auf Geradenfamilien) in den ρ = 1-Zeilen.
  - Fünf-Richtungen-Satz mit der vollen Richtung der reinen Relation als a.
  - Die Geradenstruktur der nichtbinären Typen mit δ = 0-Farbe mit einem Längeneingang koppeln.
- **Nicht abgedeckt:** π′ ≠ 2; die nichtbinären Restregister im Einzelnen; Realisierbarkeit der Überlebenden.
- **Runde und Datum:** außerhalb der Stufen, 25.12.2026.
