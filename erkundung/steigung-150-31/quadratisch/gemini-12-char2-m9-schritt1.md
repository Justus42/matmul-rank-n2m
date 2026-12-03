Außerhalb der Stufen, ungeprüft, kein Status. Gemini-App, Charakteristik 2 für ⟨3,2,9⟩ (Auftrag `gemini-char2-m9.md` vom Chat), Schritt 1, unverändert eingefügt. Schritt 2 brach ab.

Anmerkung des Chats: Das Ziel dim K₂(H) ≤ 7 für Fall B war im Auftrag falsch gesetzt (s = 1 erzwingt dim K₂(H) ≥ 8). Der Ausschluss von Fall B bei char ≠ 2 bleibt richtig: K52 gibt dort K₂(H) = 0, im Widerspruch zu diesen Relationen.

**Schritt 1 — Befund:** **Fehler: Ja** — die beiden Tupel (Fall A und Fall B), die Werte für dim S sowie das Ziel für Fall A (dim K₂(H) = 0) sind korrekt, aber **für Fall B sind sowohl das Ziel dim K₂(H) ≤ 7 als auch die Begründung über 6n ≤ dim S (24 ≤ 16) in Charakteristik ≠ 2 falsch**: Wegen s = 1 gilt in **jeder** Charakteristik zwangsläufig dim K₂(H) ≥ 8 und damit dim(H·P₂) ≤ 16 = dim S, sodass 24 − dim K₂(H) > 16 unerreichbar ist. Außerdem erzwingt die bereits verfügbare Schranke s ≤ 2·dim U in Fall B sofort **dim U = 1** (der Fall dim U = 0 ist schon vor Schritt 3 erledigt).

---

### Nachgerechnet

**1. Prüfung der Parameter und der beiden Tupel (m = 9, r = 44)**

Aus den Gleichungen in Anhang A ergibt sich:

* k = r − 3m = 44 − 27 = 17, x = 5r − 24m = 220 − 216 = 4.
* DIM1: v + g + 2d + 2e + h* = 4.
* DIM3: 5n = 3·9 − 3·4 + 5(g + d + e) = 15 + 5(g + d + e), also n = 3 + g + d + e.
* s = n − v = 3 + g + d + e − v.



Vollständige Fallunterscheidung über alle nichtnegativen ganzzahligen Tupel (v, g, d, e, h*, n, s) mit den char-2-tauglichen Filtern (Satz über invariante Räume, K39a, K39b sowie d = 0 ⇒ s ≤ 2·dim U ≤ 2g):

* **v = 0:** n = 3 + g + d + e ≥ 3 > 0 widerspricht v = 0 ⇒ n = 0.
* **v = 1:** s = 2 + g + d + e ≥ 2 widerspricht K39a (v ≥ 2) und K39b (v ≥ 3).
* **v = 2:** Es gilt s = 1 + g + d + e. Ist g + d + e ≥ 1 (insbesondere immer bei d ≥ 1 oder e ≥ 1), folgt s ≥ 2, Widerspruch zu K39b (v ≥ 3). Bleibt einzig g = d = e = 0, also das Tupel (2, 0, 0, 0, 2, 3, 1); dieses hat d = 0, g = 0 und s = 1 und wird von s ≤ 2g = 0 ausgeschlossen (1 > 0).
* **v = 3:** g + 2d + 2e + h* = 1 erzwingt d = e = 0 und g + h* = 1. Es bleiben genau:
* **Fall A:** (3, 0, 0, 0, 1, 3, 0) mit dim S = k − g = 17 − 0 = 17 und U = 0 (alle Brent-Fehler verschwinden).
* **Fall B:** (3, 1, 0, 0, 0, 4, 1) mit dim S = k − g = 17 − 1 = 16 und dim U ≤ 1.


* **v = 4:** g = d = e = h* = 0 liefert s = 3 − 4 = −1 < 0, unmöglich.



Ergebnis: Die Liste aus genau Fall A und Fall B sowie die Werte dim S = 17 bzw. dim S = 16 sind **vollständig und korrekt** (e = 0 wird nicht einmal zusätzlich vorausgesetzt, sondern folgt aus DIM1, DIM3 und K39b).

**2. Verschärfung in Fall B vorab: dim U = 1**

* Claudes verkürzter Beweis für dim U ≤ g ist korrekt: U ⊆ D₁ ⊆ L₀ ⊆ K′ (unter d = 0 und Faserinklusion) und S ∩ L₀ = 0 (Lean T-05) liefern U ∩ S = 0 in K′, also dim U ≤ dim K′ − dim S = g.


* In Fall B gilt d = 0 und s = 1. Da s ≤ 2·dim U (bzw. U = 0 ⇒ s = 0) bereits bewiesen ist, folgt sofort **dim U ≥ 1**, zusammen mit dim U ≤ g = 1 also zwingend **dim U = 1**. Die Fallunterscheidung dim U = 0 in Schritt 3 entfällt damit bereits.



**3. Prüfung der Ziele für dim K₂(H) — Fehler in Fall B**

Es gilt H·P₂ = (H·P₁)·P₁ ⊆ J·P₁ = S und dim(H·P₂) = 6n − dim K₂(H) ≤ dim S (charakteristikfrei).

* **Fall A (n = 3, dim S = 17):** 18 − dim K₂(H) ≤ 17 ⇔ dim K₂(H) ≥ 1. Das Ziel **dim K₂(H) = 0** (< 1) ist **korrekt**. (In char K ≠ 2 greift hier auch E2, da p = g + dim U = 0 ⇒ |Y| = 2k, also 6n = 18 ≤ 17.)


* **Fall B (n = 4, dim S = 16) — Fehlerfund:** Das Dokument gibt als Ziel dim K₂(H) ≤ 7 an und begründet dim K₂(H) ≥ 3 mit den drei L3-Relationen. Tatsächlich gilt in **jeder Charakteristik** (ohne jede Fehlerannahme):
**dim K₂(H) ≥ 8** und **dim(H·P₂) ≤ 16 = dim S**.


*Beweis (zwei Wege):*
1. *Über Dimensionszählung:* Sei 0 ≠ h₀ ∈ V₀ (s = 1). Dann liegen h₀, h₁ := a₁h₀ und h₂ := a₂h₀ in H und sind nach K35 (D = 1) linear unabhängig. Der Unterraum H₁ := h₀·P₁ = ⟨h₀, h₁, h₂⟩ ⊆ H hat Dimension 3; wegen dim H = 4 existiert h′ ∈ H mit H = H₁ ⊕ K(z)·h′. Damit gilt:
H·P₂ = (h₀·P₁ + K(z)·h′)·P₂ = h₀·P₃ + h′·P₂,
wobei P₃ von den 10 Monomen vom Grad ≤ 3 in a₁, a₂ und P₂ von den 6 Monomen vom Grad ≤ 2 aufgespannt wird. Folglich ist
dim(H·P₂) ≤ dim(h₀·P₃) + dim(h′·P₂) ≤ 10 + 6 = 16 = dim S
(wegen h₀·P₂ ⊆ H·P₁ ⊆ J gilt nach K35 mit D = 3 sogar dim(h₀·P₃) = 10 und dim(h′·P₂) = 6). Daraus folgt unmittelbar:
dim K₂(H) = 24 − dim(H·P₂) ≥ 24 − 16 = 8.
2. *Explizit als 8 linear unabhängige Relationen in K₂(H₁) ⊆ K₂(H) (Format (f₀, f₁, f₂, f₁₁, f₁₂, f₂₂) ∈ H⁶):*
* R1 = (−h₁, h₀, 0, 0, 0, 0)  [a₁·h₀ − h₁ = 0]
* R2 = (−h₂, 0, h₀, 0, 0, 0)  [a₂·h₀ − h₂ = 0]
* R3 = (0, h₂, −h₁, 0, 0, 0)  [a₁·h₂ − a₂·h₁ = 0, lineare Koszul-Syzygie]
* R4 = (0, −h₁, 0, h₀, 0, 0)  [L3: a₁²·h₀ − a₁·h₁ = 0]
* R5 = (0, −h₂, 0, 0, h₀, 0)  [L3: a₁a₂·h₀ − a₁·h₂ = 0]
* R6 = (0, 0, −h₂, 0, 0, h₀)  [L3: a₂²·h₀ − a₂·h₂ = 0]
* R7 = (0, 0, 0, −h₂, h₁, 0)  [quadratische Koszul-Syzygie: a₁a₂·h₁ − a₁²·h₂ = 0]
* R8 = (0, 0, 0, 0, −h₂, h₁)  [quadratische Koszul-Syzygie: a₂²·h₁ − a₁a₂·h₂ = 0].
Aus c₁R1 + ... + c₈R8 = 0 liest man wegen linearer Unabhängigkeit von h₀, h₁, h₂ der Reihe nach ab: f₀-Komponente ⇒ c₁ = c₂ = 0; f₁₁-Komponente ⇒ c₃? (hier c₄h₀ − c₇h₂ = 0 ⇒ c₄ = c₇ = 0); f₂₂-Komponente ⇒ c₆h₀ + c₈h₁ = 0 ⇒ c₆ = c₈ = 0; f₁₂-Komponente ⇒ c₅h₀ = 0 ⇒ c₅ = 0; f₂-Komponente ⇒ −c₃h₁ = 0 ⇒ c₃ = 0. Alle 8 Relationen sind linear unabhängig.




* **Folgefehler in der Bemerkung zu char K ≠ 2:** Auch in Charakteristik ≠ 2 kann Fall B nicht über 6n ≤ dim S (24 ≤ 16) ausgeschlossen worden sein, weil erstens dim K₂(H) ≥ 8 gilt (also 6n ≤ dim S strukturell falsch ist) und zweitens wegen g = 1, dim U = 1 die Größe p = g + dim U = 2, also |Y| = 2k − 2 ≠ 2k ist, sodass die Voraussetzung von E2 nicht erfüllt ist.



---

### Skizze

* **Konsequenz für Schritt 3 (Fall B):** Der Weg „dim K₂(H) ≤ 7“ scheitert prinzipiell. Stattdessen bleiben für Fall B zwei echte Angriffsflächen:
1. Ein direkter Widerspruch aus dim U = 1, L2, L3 und V₀ ∩ H_e = 0 (wie im Dokument als zweiter Weg zu Schritt 3 bereits angelegt).


2. Die Gleichheitsbedingung dim(H·P₂) ≤ 16 = dim S: Entweder gibt es mindestens eine neunte Relation in K₂(H) (etwa h₀·P₃ ∩ h′·P₂ ≠ 0), oder es gilt exakt **H·P₂ = S** (d. h. J·P₁ = h₀·P₃ ⊕ h′·P₂), was extrem stark einschränkt (insbesondere muss dann H_e·P₂ oder jeder weitere Vektor aus J·P₁ darin liegen).



---

### Offen

* **Wie fiel Fall B im Prosa-Beweis für char K ≠ 2?** Im Dokument steht für char K ≠ 2 pauschal „6n ≤ dim S, also 18 ≤ 17 bzw. 24 ≤ 16“. Da 24 ≤ 16 für Fall B nicht zutreffen kann, lief der dortige Ausschluss vermutlich über Q18 angewandt auf H_e (wo dim H_e = 3 und V₀ ∩ H_e = 0 gilt) oder ein anderes Argument — das ist rein für den Abgleich mit dem char-≠-2-Dokument relevant, blockiert Schritt 2 und 3 hier aber nicht.


* **Unveränderte Voraussetzung FE:** Wie schon bei m = 14 hängen d = 0 ⇒ u(J³₀) = 0 und dim U ≤ g weiterhin an der Faserinklusion K^Ω ⊆ K″ (d = 0 und FE).

---

Ich stoppe hier nach Schritt 1 und warte auf dein **OK** für Schritt 2 (Fall A).