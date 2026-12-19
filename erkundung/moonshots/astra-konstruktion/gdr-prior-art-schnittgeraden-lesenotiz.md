Außerhalb der Stufen, kein Status.

# Lesenotiz (Begleitchat): Prior-Art-Check der Schnittgeraden durch Gemini Deep Research

**übernommen (Quelle).** `gdr-prior-art-schnittgeraden.pdf`, 18 Seiten, von Justus am 19.12.2026 weitergegeben. Auftrag: `auftrag-gdr-prior-art-schnittgeraden.md`.

**Kernaussagen von GDR:**
- **Frage 1 (Vorwegnahme der Formel (n+p)m + C(k, h−1) für den exakten Rang):** nein. Weder Hopcroft–Kerr, Brockett–Dobkin, Ja'Ja', Grigoriev noch Bini et al., Schönhage, Bläser, Alekseev/Nazarov, Shitov oder Yang enthalten die Formel. Auch MDS-, Reed–Solomon- und AG-Code-Arbeiten sowie Flip-Graph-Kataloge enthalten sie nicht. Interpolation von Grenzrang auf exakten Rang vervielfacht die Steigung um (1 + δ) ≥ 2, statt nur einen sublinearen Term zu addieren.
- **Frage 2a (lim R/m = n + p über unendlichen Körpern bekannt):** nein. Untere Schranken der Steigung n + p gibt es erst seit Yang (2026) für min(n,p) = 2. Obere Schranken der Steigung n + p für den exakten Rang sind nicht bekannt (nur im Grenzrang Nazarov–Smirnov 2023 für ⟨2,4,m⟩).
- **Frage 2b (Abstand der Ordnung 1/q über F_q bekannt):** nein. Nazarovs F_q-Schranken bauen auf Steigung n + p − 1 auf und fallen wie Θ(q^{−s}) ab.
- **Frage 3 (Joints-Problem und Tensorrang):** keine dokumentierte Verbindung. Die Konstruktion entspricht Glied für Glied der Extremalkonfiguration von Chao–Yu (arXiv:2307.15380, Satz 1.2–1.3). GDR nennt das den ersten Brückenschlag dieser Art.

**Nicht vollständig eingesehen** (nach GDR): Bürgisser–Clausen–Shokrollahi (Kap. 15.10 und 18 nur über Inhaltsverzeichnis), Bini 1980/1986, Schönhage 1981, Brockett–Dobkin 1978, Ja'Ja', Grigoriev, Bläser, Alekseev, Lempel–Winograd und weitere, außerdem Interplane Paper 68 und einige Preprints aus Ende 2026. GDR empfiehlt eine direkte Prüfung von BCS Kap. 15 und 18 vor jeder Prioritätsbehauptung.

**Einordnung (Begleitchat).**
- **Keine Vorwegnahme gefunden.** Das stützt die Schnittgeraden-Konstruktion als Oberseitenbeweis. BCS bleibt zum dritten Mal unzugänglich. Die maßgebliche Literaturwache vor einer Einreichung (ChatGPT) sollte BCS Kap. 15.10 und 18 ausdrücklich prüfen.
- **Hinweis auf Interplane Paper 68, geklärt:** GDR nennt **Interplane.io, Library Paper 68** (2026, nicht begutachtet) mit beanspruchten Untergrenzen R_K(⟨3,3,m⟩) ≥ 6m + 1 und R_K(⟨n,l,m⟩) ≥ (n+l)m + n − 2. Laut der Bibliotheksseite (am 19.12. abgerufen) ist M. Drake Stapleton der Autor des Archivs. Das ist die Stapleton-Schranke, auf der B-044 aufbaut („Stapleton + 1“). Sie wird dort bereits als Vorarbeit genannt. Eine neue Abgrenzungsfrage für B-044 ergibt sich daraus nicht. Ob die zweite Formel genau Stapletons Satz ist, sollte die maßgebliche Literaturwache bestätigen.
- GDR hat das Repo selbst gefunden (`lean/palomar328/formalization.yaml`, Palomar-Einträge). Seine Aussagen zu Yang und Palomar sind deshalb teils Selbstbezug.
- Die Zahlenvergleiche in Frage 2b (etwa q > 20 bei ⟨4,2⟩ gegen Hopcroft–Kerr) beziehen sich auf die t-Fassung h/(q−h+1), nicht auf die projektive h/(q−h+2).
