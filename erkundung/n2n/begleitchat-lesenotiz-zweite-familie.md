Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: zweite Familie bei Grad 1 (ChatGPT, 15.12.2026)

Gelesen: `erkundung/n2n/chatgpt-zweite-familie.md` vollständig.

**übernommen (ChatGPT):** Fables Polynommodell bei Grad 1 lässt sich zu einer echten Zerlegung mit allen vier Brent-Gleichungen ergänzen: ⟨3,2,3⟩ mit 15 und ⟨4,2,4⟩ mit 26 Produkten, explizit mit konstantem W. Die Zerlegung für n = 4 hat das Profil (ρ, l, h, s) = (3, 6, 8, 1), δ = 0, anders als `verfahren/4x2x4-r26-s001.json` mit (4, 6, 11, 0). Grad 2 (n = 4, m = 10, r = 62) ist nicht bearbeitet.

**Nachgerechnet:** ChatGPTs Prüfprogramm exakt über ℚ ausgeführt: Die Formel gibt für n = 3, 4, 5, 6 Zerlegungen von ⟨n,2,n⟩ mit 15, 26, 40, 57 Produkten, also genau die Hopcroft–Kerr-Länge (3n² + n)/2. Den algebraischen Nachweis (1) bis (3) habe ich nicht Zeile für Zeile gelesen; das Programm deckt ihn für diese n ab. Die Profilrechnung in §5 ist nicht nachgerechnet.

**Einordnung:**

- Bei Grad 1 ist die Barriere damit echt, aber dort ohnehin wenig aussagekräftig: Die Längen sind die bekannten.
- Nebenbei die erste Zerlegung für n = 4 mit gemeinsamem Kern D ≠ 0 (s = 1). Fable fehlte so ein Beispiel für die Gegenproben von (R) und (QS) bei n = 4. Für (I1) braucht es s ≥ 2; das liefert sie nicht.
- Die eigentliche Frage ist Grad 2: Das Modell mit n = 4, D = 2 hat m = 10 und Länge 62 = 6m + 2. Lässt es sich ergänzen, wäre das eine Zerlegung von ⟨4,2,10⟩ mit 62 Produkten. Das läge unter Hopcroft–Kerr (65) und auf der Prosa-Untergrenze 62, gäbe also in Prosa den exakten Rang. Lässt es sich nicht ergänzen, ist die fehlende Bedingung gefunden, nach der Fable und der n = 6-Bericht suchen. Beides wäre ein Ergebnis. Ein solcher Fund verlangt vor jeder Verwendung eine exakte Prüfung der Brent-Gleichungen und einen Abgleich mit den bekannten Obergrenzen (Lille, Katalog).

Auftrag: `erkundung/n2n/auftrag-chatgpt-grad-zwei.md`.
