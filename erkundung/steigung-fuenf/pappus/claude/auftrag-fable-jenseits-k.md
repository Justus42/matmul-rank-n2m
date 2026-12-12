Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Jenseits des Koordinatenmodells – ist 54/11 eine echte Grenze?

Dein letzter Lauf (`claude/fable-umleitung.md`, beigelegt) hat getragen:

- **F40 und F108 sind Verfahren.** Der Begleitchat hat beide Kerne gebaut, x = 0 gilt. ChatGPT hat daraus explizite Verfahren konstruiert: ⟨3,2,37⟩ mit 182 und ⟨3,2,99⟩ mit 486 Produkten über GF(11). Der Begleitchat hat alle Brent-Identitäten unabhängig nachgerechnet, ohne Fehler. In Charakteristik 11 ist die Steigung damit höchstens 54/11.
- **F27 gilt inzwischen über jedem Körper ≠ F₂**, in Lean mit den Zertifikaten über ℤ[1/6], F₂(t) und GF(3).
- **Gegenlesung** (`chatgpt-gegenlesung-fable-umleitung.md`, beigelegt):
  - R′ und die Entkopplung je Atom tragen.
  - Die Bilanz je Atom trägt mit einer neuen Begründung über den vollen Rang von G.
  - **ℓ ≥ 6e im einfachen Koordinatenmodell 𝔎 trägt mit Reparatur**: Kosten 3 scheitern an der Paarung, Kosten 4 und 5 an kurzen Inzidenzargumenten.
  - Deine Spannregel trägt in ganz 𝔐 nicht, der punktweise Schritt fehlt.
  - Dein Baum-Grenzwert 59/12 ist auf dem endlichen Netz nicht realisierbar.
- **T-3** (`chatgpt-t3-e4-26.md`, beigelegt): Die Aufzählung im beschrifteten Netz ist vollständig, auch mit doppelten Umleitungen. Es gibt kein paarbares System aus vier Atomen mit Kosten ≤ 26 und keine paarbaren Atome der Kosten ≤ 5.

Innerhalb von 𝔎 auf dem Neun-Geraden-Netz ist der Mechanismus damit verstanden und begrenzt: 54/11 ist dort das Beste. Die Untergrenze für den Tensorrang liegt bei 1626/335 ≈ 4,854 (Charakteristik ≠ 2).

## Die Frage

Lässt sich ℓ/e < 6 in 𝔐 erreichen, also eine Steigung unter 54/11, oder ist 6 auch außerhalb von 𝔎 eine Grenze?

Mögliche Richtungen, alle offen; du wählst:

- **Andere Netze.** Das Neun-Geraden-Netz ist das 3-Netz der Ordnung 3, also das lateinische Quadrat der Ordnung 3. Was ändert sich bei 3-Netzen der Ordnung n (3n Punkte, n² Geraden, z. B. aus der zyklischen Gruppe ℤ/n oder aus anderen Gruppen), bei Teilnetzen oder bei Netzen mit mehr Zusatzpunkten? Hängt die Konstante 15/2 in der Atombilanz von n ab? Gibt es billigere Atome?
- **Mehr Freiheit im lokalen Code:** mehrere fehlende Inzidenzen eines Atoms auf derselben Geraden, Zusatzpunkte vom Rang ≥ 2 oder auf drei benutzten Geraden (Satz R′), nicht-koordinatenweise Räume W_{τ,c}. Der 69er-Block und die freien Basen des 64ers liegen außerhalb von 𝔎.
- **Eine Grenze in 𝔐:** ein Argument für ℓ ≥ 6e ohne die Koordinatenannahme. Die offene Spannregel wäre ein Weg, aber nicht der einzige.

Gib jeden neuen Bauplan so explizit an wie F40, mit Körper, Punkten, Geraden, Termen und Gewichten, damit der Begleitchat ihn sofort rechnen kann. Ein ehrliches Teilergebnis ist mehr wert als eine Antwort auf alles. Wenn etwas nicht schließt, sag, wo es hängt.

## Rahmen

- Kennzeichne jeden Absatz mit „hergeleitet (Hand)“, „übernommen“ oder „offen“. Schreibe nicht „bewiesen“.
- Formuliere höchstens drei endliche Tests für ChatGPT, jeder mit einem Ziel. Ein neuer Bauplan ist immer Test 1.
- Aussagen über F₂ brauchen Vorsicht: Das bisherige Netz mit Klassenschnittpunkten braucht einen größeren Körper.

## Beigelegte Dateien (unter `erkundung/steigung-fuenf/pappus/`)

1. `claude/fable-umleitung.md` (dein letzter Lauf)
2. `claude/fable-e4.md` (der Lauf davor: Satz R, J, N, 7e, F27)
3. `chatgpt-gegenlesung-fable-umleitung.md`
4. `chatgpt-gegenlesung-fable-e4.md`
5. `chatgpt-t3-e4-26.md`
6. `begleitchat-f40-f108-bau.py` (Bau von F40 und F108, mit Netzkoordinaten)
7. `claude/fable-schranke-14.md` (Satz K, Satz L)
