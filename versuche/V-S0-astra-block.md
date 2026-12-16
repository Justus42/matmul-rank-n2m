Außerhalb der Stufen, ungeprüft, kein Status.

# V-S0 · Wachstum um eins auf dem Ausnahmeblock

- **Ziel (übernommen).** Nebenfrage in [Auftrag Astra](../erkundung/n2n/auftrag-codex-astra-werkzeug-s0.md). Lässt sich die Eins für den Hüllenzuwachs bei $\Delta=\gamma=1$ und $\dim S=2$ lokal aus [Paket A](../erkundung/n2n/codex-astra-4m-m6-m7-paket-a.md) §5.1 und dem Wachstum von $D^\vee$ gewinnen?
- **Idee (hergeleitet).** Für $A=\langle 1,Q\rangle$ die Gewichte in einer Kette $h,Qh,\ldots,Q^5h$ koppeln. Die zweite Zeile jedes zugehörigen Funktionals ist nach der rechten Paarungsformel die erste des nächsten. Die Hoffnung war, zwei unabhängig bewegte rechte Teilräume würden mindestens zwei Ketten benötigen.
- **Woran es scheiterte (hergeleitet).** Im [Bericht](../erkundung/n2n/codex-astra-werkzeug-s0.md) §5 liefern zwei Kopien mit versetzten Momenten 2 und 5 gerade eine Kette. Ihr Übergang hat eine verschwindende gemeinsame Zeile. Die sechs Funktionale sind unabhängig, jede Kopie trägt drei bei. Die Hülle hat Dimension acht. [block.py](../erkundung/n2n/codex-astra-werkzeug-s0/block.py) liefert bei allen sechs erlaubten Spezialisierungen über GF(8) `rank(G)=6 hull=8 D=5 H=6 F5=6`.
- **Folgerung (hergeleitet / offen).** Beide lokalen Paarungen zusammen mit der Kette reichen nicht aus. Ein konstantes $W$ kann diese Gewichte wegen des Pols von $Q^5$ nicht erzeugen (§5.2). Die Frage für eine echte Zerlegung bleibt offen.
- **Runde und Datum (übernommen aus der Arbeitsumgebung).** Außerhalb der Stufen, 16.12.2026.
