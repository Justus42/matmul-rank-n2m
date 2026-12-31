# Quellen und Datenursprung
- Khoruzhii, Moosbauer, Wood: The Rank of 3×3 Matrix Multiplication over F₂ and F₃ Is 23 (30.12.2026), https://lemmata.iol.berlin/matmul-rank23/
- Zugehöriger Lean-Quellstand: https://github.com/ZIB-IOL/lemmata/tree/91469a4c455c5bf852893118d439e0bc5cf2dc97/lean/Lemmata/MatmulRank23
- s0, s2, s3, s4, s5: fünf bereits in Dots N2M-Rangsättigungs-Prüfpaket verwendete binäre 79er. Die vollständige Brent-Identität wird hier erneut ausgewertet. Ursprünglicher N2M-Stand: https://github.com/Justus42/matmul-rank-n2m/tree/d6feea36eaad850896195f712340290c5ec2a504/erkundung/moonshots/3215-binaer/pruefer ; Nachrechnung chatgpt-moonshot-rangsaettigung.md. Die fünf Blob-SHAs sind nachfolgend festgehalten.
- coupled246.json: der echte, aber nichtminimale gekoppelte 246er aus Dots Frobenius-Kanalpreis-Pilot. Auch hier wird die vollständige Brent-Identität geprüft.
- basics.py: selbst verwendete elementare Bitvektor-Arithmetik aus der Rangsättigungs-Nachrechnung, gekürzt.
- pilot.py: neue, eigenständige exakte Tests; kein Lean und keine externe Bibliothek.
s0.json: d11fda0ab29af2264f8b2361064c70ce4c5de541
s2.json: 70d911a1a88d1dc555943a707006b3f3c11188bb
s3.json: 1790384fdbaaf38adf9d6909f74e5ee4766b56bf
s4.json: 956cdb2e888ad7c49ebc1c13434d9ed5906ccf13
s5.json: 36c06e7eed7c2fc63f5d5a8b9f5301417585677f

## Nachtangriff 31.12.2026
Read-only N2M main ca24f1ec7fc8f78acf7150b8b17f6c2525ec384c. 
- https://github.com/Justus42/matmul-rank-n2m/blob/ca24f1ec7fc8f78acf7150b8b17f6c2525ec384c/erkundung/a10-a12/fable-beweisarchitektur.md §§1–2 (W0–W3, Rangbilanz), §§3–5.
- https://github.com/Justus42/matmul-rank-n2m/blob/ca24f1ec7fc8f78acf7150b8b17f6c2525ec384c/erkundung/moonshots/claude/fable-sechzehner-satz.md §§1–8.
- https://github.com/Justus42/matmul-rank-n2m/blob/ca24f1ec7fc8f78acf7150b8b17f6c2525ec384c/erkundung/moonshots/claude/opus-sechzehner-theta-karte.md T1, T8, §4.2.
- https://github.com/Justus42/matmul-rank-n2m/blob/ca24f1ec7fc8f78acf7150b8b17f6c2525ec384c/erkundung/moonshots/claude/opus-vh-ersparnis-eins.md (Definitions und Testzeuge); `zeuge-verdreht.json` aus dem gleichnamigen Unterordner.
- https://github.com/Justus42/matmul-rank-n2m/blob/ca24f1ec7fc8f78acf7150b8b17f6c2525ec384c/erkundung/char2-allgemein/opus-vh-14-8-injektiv.md: Normalformen und 987er Eingangsregister. `h2-input.txt` = gleichnamiger Unterordner ref/ueberlebende.txt. `h2-reference-source.txt` = ref/ausgabe.txt. Kodierung nach lage.py. Die Vollständigkeit des ursprünglichen Eingangsregisters ist übernommen, nicht neu gerechnet. 
- Alle übrigen Python-Programme dieses Pakets sind eigene Prüfprogramme. Rechnen exakt mit Standardbibliothek; kein SAT-Solver, kein Lean.
