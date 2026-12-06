Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zum Dreipunkt-Lemma und zum Pilot-Chart von A₁₀ bei 2 ≠ 0

Gegenstand: `chatgpt-a10-pilot.md` (ChatGPT, Auftrag `auftrag-chatgpt-a10-pilot.md`), vom Begleitchat abgelegt.

**übernommen (Quelle)** — ChatGPT urteilt:

1. **Fables Dreipunkt-Lemma trägt.** Das gilt auch im Defektzweig D = Fk. Die Eigenwerte sind −s_j/t_j und −s_k/t_k.
2. **Der reguläre Dreipunkt-Pilot-Chart ist leer**, und zwar in beiden Defekthaushalten. Der Pilot-Chart heißt: elf Dreipunktträger, zehn reguläre Y-Punkte mit Blockdimensionen 2⁹ und 1, keine Ω-Rohgerade durch P_*. Das Ergebnis gilt unter den übernommenen Eingängen.
   - **Neue Filter G1 bis G6:** Sie schließen jede mehrfach belegte Rohgerade aus.
     - kein gemeinsamer h-Kern;
     - Θ-Lift an einem Punkt mit d_P ≤ e_P ≤ 2d_P;
     - Konikbüschel an einer doppelten Rohgeraden;
     - Paarzählung.
   - **Enumeration:** Danach bleiben 98 einfache Inzidenztypen. Die vollständige Aufzählung der notwendigen lokalen Steigungsgleichheiten lässt keinen davon übrig.
   - **Nicht behandelt:**
     - Träger mit vier oder mehr Punkten;
     - andere Blockpartitionen;
     - Sonderpunkte κ(P) = 0 und P_*;
     - Rohgeraden durch P_*;
     - Lagen mit s_ω ≠ 0.

   Kein Zweig ist damit als Ganzes ausgeschlossen.
3. **Generator für Singular:** ChatGPT liefert einen Python-Generator für Singular-Chartideale als Reserve. Singular selbst wurde nicht ausgeführt.

**hergeleitet (Prosa)** — Nachlauf durch den Chat:
- **Die beiden C++-Programme** (Anhang A und B) habe ich hier kompiliert und ausgeführt.
  - Die Inzidenzzählung ergibt 24 360 und 78 240 beschriftete Typen, also 5 und 93 Repräsentanten.
  - Die Steigungssuche endet mit und ohne die Schranke m ≤ 13 bei null Blättern. Die Knotenzahlen 28 840 und 93 029 stimmen überein.
  - Die Ausgabe ist zeichengleich mit der abgedruckten, bis auf die Zeitangaben.
- **Den Selbsttest des Generators** habe ich mit SymPy ausgeführt. Er liefert das Einheitszertifikat (P5) wie abgedruckt.

**offen** — Nicht gelesen habe ich:
- die geometrischen Filter G1 bis G6, insbesondere den Konik-Schritt G5c und den Fall mit gemeinsamem Faktor (G5b);
- die Vollständigkeit der Enumeration nach §3.8.

Eine Gegenlesung durch eine andere Modellfamilie als ChatGPT steht aus. Das Ergebnis betrifft einen Teilfall. Wie viele weitere Charts für einen vollständigen Ausschluss von A₁₀ nötig wären, ist ungeklärt.
