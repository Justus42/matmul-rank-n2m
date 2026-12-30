Außerhalb der Stufen, ungeprüft, kein Status.

# V-VH148I: 14.8, injektiver Fall j = 1 (Typen linear und voll) mit linearen Mitteln schließen

- **Ziel:** Hängestelle H2 aus `erkundung/char2-allgemein/opus-vh-14-8.md` entscheiden: Relationsraum R der Dimension 4, Typen „linear“ (t = 1) und „voll“ (t = 2), e = a_Ω − 3 ∈ {0, 1}. Vermutung aus §4.5 dort: voller Typ fällt am Eingang, linearer Typ hat Preis ≥ 5 > e.
  - Auftrag: `erkundung/char2-allgemein/auftrag-opus-vh-14-8-injektiv.md`.
  - Bericht und Programme: `erkundung/char2-allgemein/opus-vh-14-8-injektiv.md` und der gleichnamige Ordner.
- **Ansatz 1: Preis allein, mit Monotonie.** Idee: Der OQ-Preis wächst beim Hinzufügen konstanter Spalten. Dann reicht eine Schranke für kleine r, und der Eingangstest wird nicht gebraucht.
  - **Woran es scheiterte:** Der Preis ist nicht monoton. Beim Hinzufügen einer Spalte ändert er sich um −2 bis +6. Preis 0 und 1 sind bei r ≤ 2 häufig und kommen bei r = 3 vor (linear) sowie bei strukturierten vollen Lagen. Ohne Eingangstest entscheidet der Preis nichts.
- **Ansatz 2: Paarfilter auf dem bewegten Teil beim linearen Typ.** Idee: Wie beim vollen Typ R_U filtern, deren Ebenen alle eine erlaubte Spaltenwahl in der Paartafel haben.
  - **Woran es scheiterte:** Beim linearen Typ hat jede U-unabhängige Ebene eine erlaubte Spaltenwahl. Der Filter entfernt nichts. (Beim vollen Typ wirkt er: 136 164 von 3 309 747 R_U bleiben; er wird dort benutzt.)
- **Ansatz 3: Die Vermutung aus den Stichproben vollständig machen.** Idee: Vollständige Durchmusterung aller R_U-Bahnen und aller Unterräume konstanter Spalten mit der Preisformel, dann Eingangstest für Preis ≤ 1, in der Erwartung, dass nichts übrig bleibt.
  - **Woran es scheiterte:** Die Durchmusterung läuft durch, aber es bleibt etwas übrig: 234 Bahnen bestehen Eingangstest, Preis ≤ 1, k_H = m und Ker κ = 0 (linear 226, davon 6 mit Preis 0; voll 8). Für beide Typen gibt es Gegenbeispiele zur Vermutung. Die Stichproben des alten Berichts waren dichte Zufallsrelationen; die Überlebenden sind dünn besetzt (kleinstes Beispiel: vier Relationen mit höchstens drei Termen).
- **Was man daraus lernt:**
  - Tripel- und andere Hüllenbedingungen aus Teilräumen von R helfen nicht: Sie folgen aus dem vollen Eingangstest auf W (Monotonie), und den bestehen die Überlebenden.
  - H2 braucht wie H1 nichtlineare Information: die Paarung der Ω-Stellen mit ihren linken Paaren und den Brent-Abgleich außerhalb des Quotienten.
  - Gegenmodell (linear, Preis 0, auch bei a_Ω = 3): ρ₁ = u₁¹ + c₁¹ + c₁², ρ₂ = u₁², ρ₃ = u₂¹ + c₂¹ + c₂³, ρ₄ = u₂³.
- **Runde und Datum:** außerhalb der Stufen, 30.12.2026.
