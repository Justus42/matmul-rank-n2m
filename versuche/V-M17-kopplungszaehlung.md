# V-M17: Kopplungsbudget und Kanalschranke nur zählen

- **Ziel:** Ausschluss der Profile (5,0,1,0,0,7,2) und (4,1,1,0,0,8,4) bei (m, x) = (17, 7), also Länge 83 für ⟨3,2,17⟩. Das ist außerhalb der Stufen, Auftrag `erkundung/char2-allgemein/auftrag-opus-m17-defekt.md`.

- **Idee:** Die beiden Profile haben h* = e = 0. Damit lassen sich zwei übernommene Werkzeuge rein numerisch gegeneinander stellen:
  - Das Kopplungsbudget (K) aus `erkundung/chatgpt-m10-12-quotientenangriff.md` §6 mit der Kleinbreitentabelle b(k) liefert eine Untergrenze β_H ≥ b(k) − 3k − L.
  - Die Kanalschranke aus `erkundung/char2-allgemein/chatgpt-b11-mischrang-folgeangriff.md` §5.3 liefert die Obergrenze β_H ≤ 3 dim D′ + dim D″, mit D′ ⊆ G′ und D″ ⊆ G″.

  Gehofft war, dass schon die Dimensionen von G′ und G″ (Tabelle in `kopplung-ausgabe.txt`) keinen Platz lassen.

- **Woran es scheiterte:** Die Ausgabe von `erkundung/char2-allgemein/opus-m17-defekt/kopplung_m17.py` zeigt das Gegenteil: In jeder Klasse (k, L) ist 3 dim G′ + dim G″ größer als die geforderte Untergrenze.
  - (5,0,1,0,0,7,2), k = 12…15: β_H ≥ 6, 5, 4, 3, möglich bis 15, 12, 9, 6.
  - (4,1,1,0,0,8,4), k = 11…13: β_H ≥ 8, 7, 6, möglich bis 19, 16, 13.

  Auch das Restriktionslemma (Qall) bei r = 83 (d_G ≤ 1, 3, 5, … für j = 1, 2, 3, …) gibt in der Zählung keinen Widerspruch. Die Zählung allein reicht also nicht.

- **Was man daraus lernt:** Ein Ausschluss braucht eine strukturelle Aussage über die Lage von C ∩ F^Ω modulo HP₃, also dim D_Ω ≤ 1 oder D_Ω = 0 in den engen Klassen. Wie bei B₁₁ hängt das an der tatsächlichen Kanalspanne, nicht an Dimensionen. Wer hier weitermacht, sollte nicht erneut die Budgets (K), (Qall) und Kanal-Lemma nur gegeneinander zählen.

- **Runde und Datum:** außerhalb der Stufen, 16.12.2026.
