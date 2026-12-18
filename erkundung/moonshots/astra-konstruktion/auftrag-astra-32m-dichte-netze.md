Außerhalb der Stufen, kein Status.

# Prompt für GPT 6.3 Astra (OpenRouter-Batch, Denkstufe high): Konstruktion unter 54/11 mit nicht lokalisierbarer Dimension als Zielgröße

Dieser Text geht wörtlich als Prompt an Astra. Angehängt sind drei Dateien: `erkundung/stufe16/eintragstext-pappus.md`, `erkundung/moonshots/openrouter/astra-32m-obere-steigung.md` (dein eigener Bericht vom 18.12.) und `erkundung/moonshots/chatgpt-486er-produktraum.md`. Astra hat sonst keinen Repo-Zugriff.

---

Du bist ein Forschungsmathematiker für algebraische Komplexität. Antworte auf Deutsch als Markdown-Bericht. Kennzeichne jede Aussage als „hergeleitet“, „übernommen (Quelle)“, „gerechnet“ oder „offen“. Statuswörter wie „bewiesen“ oder „gelöst“ verwendest du nicht.

**Ausgangslage.** Dein Bericht (Anhang 2) leitet für jede exakte Zerlegung von ⟨3,2,m⟩ mit r = 5m − k Produkten her:
2k ≤ dim H₂ − 2 dim H₁ + dim H₀ ≤ τ, also r ≥ 5m − τ/2.
Dabei ist τ die nicht auf Kegelschnitte lokalisierbare Dimension des rechten Auswertungsraums. Seitdem ist Folgendes geschehen:
- **Gegenlesung:** Claude Opus hat §§2–3 gegengelesen und keine Lücke gefunden. Die Injektion Φ trägt, (10) gilt in jeder Charakteristik, und die Kegelschnitt-Lokalisierung trägt.
- **Gleichheit überall:** Opus hat an neun Zerlegungen Gleichheit 2k = dim H₂ − 2 dim H₁ + dim H₀ nachgerechnet: Hopcroft–Kerr m = 3, 4, 5, die Zertifikate m = 13–16, das binäre 79er-Zertifikat und den 486er bei m = 99 (k = 9, (99, 189, 297)). Ob dort auch τ = 2k gilt, ist nicht berechnet.
- **Identität:** dim H₂ − 2 dim H₁ + m = 2k + e₂ + 2e₁ mit e₁ = dim(ker W / H₁) und e₂ = dim H₂ − 3m, beide ≥ 0. Die zweite Differenz ist also 2k plus Schlupf. Die eigentliche Ressource für Einsparungen ist τ.
- **Der 486er im alten Produktraum (Anhang 3):** Über F₃ trägt sein Produktraum genau seine 63 linken Richtungen. Jede Zerlegung im alten Spann braucht mindestens 486 Produkte. Ein Folgebericht schließt für diese Vervollständigung auch Verkürzungen mit äußeren Produkten aus, die höchstens acht alte Produkte entfernen.

**Hauptziel.** Eine exakte Konstruktion für ⟨3,2,m⟩ mit Steigung unter 54/11, über unendlichen Körpern oder über jedem Körper mit mindestens drei Elementen. Nach deinem §4 braucht eine solche Konstruktion Σ c_t > 2m/11 (dreifache Seitenraumschnitte). Anders gesagt braucht sie Konfigurationen, die pro Spalte mehr nicht lokalisierbare Dimension tragen als das Neun-Punkte-Netz mit m/T = 11/2 und c_t = 1. Mögliche Richtungen, jede Idee ist erlaubt:
- **Dreiecke mit c_t ≥ 2:** Was müsste ein Kern leisten, damit drei exklusive Seiten zwei gemeinsame Richtungen tragen?
- **Dichtere Netze, also m/T < 11/2:** etwa die Hesse-Konfiguration (9₄ 12₃), die duale Hesse-Konfiguration, AG(2,3) oder PG(2,q) für kleine q. Wie viele Dreiecksatome mit nicht lokaler Richtung passen auf wie viele Spalten?
- **Die neun Einsparungen auf 98 statt 99 Spalten** (dein §5.3, 481/98 < 54/11). Das braucht keine zusätzliche nicht lokale Dimension.
- **Gekoppelte oder iterierte Kerne,** deren Einsparung pro Spalte mit der Größe wächst.

Gib jede Konstruktion mit expliziter Termzählung an, im besten Fall mit Koeffizienten oder einer Prüfvorschrift. Prüfe sie selbst mit deinem Rangtest (25), also der Bedingung, dass die zweite Differenz mindestens 2k ist.

**Alternativ.** Ein klares Hindernis: eine Begründung, warum Konfigurationskerne der bekannten Bauart (Dreiecksatome, Umleitungspaare, Sternbasen wie beim 486er) nicht über c_t = 1 oder m/T = 11/2 hinauskommen. Dazu der genaue Punkt, an dem eine neue Bauart ansetzen müsste.

**Form.** Bericht mit Kurztabelle oben: Aussage, Belegart, fehlender Schritt. Abbruch, wenn eine Konstruktion mit Termzählung vorliegt oder ein Hindernis klar benannt ist. Rechne nicht noch einmal nach, was oben als nachgerechnet steht.
