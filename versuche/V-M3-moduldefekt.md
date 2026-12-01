# V-M3: Moduldefekt η durch den Überschuss d beschränken

- Ziel: die Restfälle für ⟨3,2,m⟩ bei Länge ⌈(24m+2)/5⌉ schließen, in denen (K1) K″ nicht zum 𝒜-Modul macht (alle Restklassen außer m ≡ 2, 3 mod 5). Gehört zu keiner Stufe; Erkundung eines Chats außerhalb des Projekts im Auftrag von Justus.
- Idee: Vermutung (M3): für jedes Verfahren mit (SC) ist η ≤ d, mit η = dim(𝒜·K′) − dim K″ und d = dim K″ − dim K′ − dim J³_0. Zusammen mit (B) e ≤ 2δ + 2η und (K3) schlösse das alle Restfälle für große m.
- Woran es scheiterte: `erkundung/m3-vermutung/m3probe.py` findet unter 410 erzeugten Verfahren zehn mit η > d, sieben davon mit (FE), etwa m = 5, r = 26, d = 2, η = 5 (`erkundung/m3-vermutung/m3probe-ausgabe.txt`). Auch d = 1 mit η = 1 kommt unter (FE) vor.
- Was man daraus lernt: Eine allgemeine Schranke für η durch d gibt es nicht, auch nicht mit (FE). Ein Lemma für die offenen Restfälle muss deren besondere Lage benutzen (Länge unter 5m, rk L = dim Q, Gleichheit in (★), dim V_0 = dim D_N − 2). An bekannten Verfahren ist das nicht vorzuprüfen, weil dort V_0 = 0 ist. Einzelheiten: `erkundung/m3-vermutung/notiz.md`.
- Runde und Datum: außerhalb der Stufen, 30.11.2026.
