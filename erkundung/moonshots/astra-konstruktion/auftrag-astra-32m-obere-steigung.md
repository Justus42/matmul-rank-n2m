Außerhalb der Stufen, kein Status.

# Prompt für GPT 6.3 Astra (OpenRouter-Batch, Denkstufe high): obere Steigung von ⟨3,2,m⟩

Dieser Text geht wörtlich als Prompt an Astra, mit zwei angehängten Dateien: `erkundung/stufe16/eintragstext-pappus.md` und `erkundung/moonshots/openrouter/astra-steigung-n2m.md`. Astra hat sonst keinen Repo-Zugriff.

---

Du bist ein Forschungsmathematiker für algebraische Komplexität. Antworte auf Deutsch als Markdown-Bericht. Kennzeichne jede Aussage als „hergeleitet“, „übernommen (Quelle)“, „gerechnet“ oder „offen“. Statuswörter wie „bewiesen“ oder „gelöst“ verwendest du nicht.

**Die Frage.** R_K(m) bezeichne den Tensorrang von ⟨3,2,m⟩, also der Multiplikation einer 3×2- mit einer 2×m-Matrix, über dem Körper K. Der Grenzwert L_K = lim R_K(m)/m existiert. Der Stand (Lean-geprüft, siehe angehängter Eintragstext):
- Untere Steigung: 165/34 ≈ 4,853 über jedem Körper, 1626/335 bei 2 ≠ 0.
- Obere Steigung: 79/16 über jedem Körper (R(16) = 79). Über Körpern mit mindestens drei Elementen 54/11 ≈ 4,909 (R(99) ≤ 486, aus einem Kern mit 108 Termen auf einem Netz mit neun Punkten und neun Geraden).
- Exakte Werte: R = 5m bis m = 8; R(13) = 64, R(14) = 69, R(15) = 74 bei |K| ≥ 3; 122 ≤ R(25) ≤ 123.

Hopcroft–Kerr gibt Steigung 5. Die Einsparungen kommen aus projektiven Inzidenzkonfigurationen: Pappus-Kerne, ein dichteres Muster bei 13, gekoppelte Fano-Kerne über GF(2), ein Pappus-Netz bei 25 und ein Neun-Punkte-Netz bei 99.

**Kontext aus der Nachbarschaft.**
- Deine eigene Produktregel-Konstruktion (Anhang, §§1–2) erreicht für ⟨n,p,m⟩ die Steigung n + p, hier also 5. Für ⟨3,2⟩ bringt sie allein nichts, weil die Steigung dort unter n + p liegt.
- Für alle Paare mit max(n,p) ≥ 4 und für (3,3) ist n + p über unendlichen Körpern der genaue Grenzwert. (3,2) und (2,2) sind die einzigen Fälle mit min ≥ 2 darunter; (2,2) hat 7/2 (Shitov).
- Im Grenzrang ist ⟨2,3,4⟩ ≤ 18 bekannt (Nazarov–Smirnov 2023, Charakteristik 0). Das gibt Grenzrang-Steigung ≤ 4,5. Ein allgemeiner Übergang vom Grenzrang zum Rang mit o(m) ist aber falsch, etwa bei ⟨2,2,3k⟩.
- Über F_q liegt die Steigung für die Paare auf der Linie n + p echt über n + p. Ob die Steigung von ⟨3,2⟩ vom Körper abhängt, ist offen.

**Hauptziel.** Eine exakte Konstruktion mit oberer Steigung unter 54/11 über unendlichen Körpern, oder über jedem Körper mit mindestens drei Elementen. Jeder Weg ist erlaubt:
- größere oder dichtere Konfigurationen,
- eine Familie wachsender Kerne, deren Einsparung pro Spalte zunimmt,
- Kombinationen mit der Produktregel oder mit Polynomauswertung,
- exakte Verfahren, die von Grenzrang-Schemata inspiriert sind.

Gib jede Konstruktion mit expliziter Termzählung an, im besten Fall mit Koeffizienten oder einer Prüfvorschrift für die Brent-Gleichungen.

**Alternativ.** Benenne ein klares Hindernis: Warum kommen Konfigurationskerne dieser Art nicht unter eine bestimmte Steigung?

**Nebenfrage, nur wenn Zeit bleibt.** Gibt es über GF(2) ein Verfahren mit Steigung unter 79/16? Oder einen Grund, warum Konfigurationen ohne drittes Körperelement schlechter sein müssen?

**Form.** Bericht mit Kurztabelle oben: Aussage, Belegart, fehlender Schritt. Abbruch, wenn eine Konstruktion mit Termzählung vorliegt oder ein Hindernis klar benannt ist.
