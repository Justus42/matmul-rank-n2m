# Quellen (nur gelesen)

Lesestand https://github.com/Justus42/matmul-rank-n2m/commit/d6feea36eaad850896195f712340290c5ec2a504 (Merge #2220). 
Mathematische Anschlüsse:
- erkundung/a10-a12/opus-binaerer-schritt-m10-12.md, Blob 6fe7a0061d956b873b9da2d895b34e892085d852
- erkundung/char2-allgemein/chatgpt-f2-kopplungspreis-44-9.md, Blob ebe8a87d4990dbbeaf4e35f691e877ed3506f581
- erkundung/char2-allgemein/chatgpt-f2-architektur.md, Blob f796bcb5d53f4ac5fde027e6e3e24f2d8c4a5dc4
- erkundung/char2-allgemein/chatgpt-quadrikpreis-allgemein.md, Blob 85170ccafc0785b772992a81eb3d455b84705a85
- erkundung/char2-allgemein/opus-gegenlesung-quadrikpreis.md, Blob 0fbc6223a8ab526b1ee3e98f9ca72621731d7d1e
- erkundung/moonshots/claude/fable-randtyp-steigung.md, Blob 761b75159a52ce9f9ebd06b2035ce5df86b5938f
- fable/lib.py und raeume.py aus Fables Unterordner fable-randtyp-steigung, unveränderte Prüfhilfen (GF(2^16), Frame).
- s0,s2,s3,s4,s5: binäre 79er-Zeugen aus der vorigen Rangsättigungs-Nachrechnung; nur s0, s2 werden hier benutzt. Beide werden vor Verwendung direkt mit Brent geprüft.
- check.py: aus der vorherigen Rangsättigungs-Nachrechnung; Bitvektoralgebra und Brent-Auswertung. Keine externe Bibliothek dafür.
- universal.py, moving_universal.py, moving_subspace.py, quadratic_univ.py, verify.py, cert.py: in dieser Sitzung verwendete Generatoren und Prüfer.
- subspace_hits.json: zwei festgehaltene tatsächliche Zeugen aus einer Stichprobensuche; keine vollständige Aufzählung.
- frobquad.py, frobsupport.py, support_projection.py, support_reduce.py, moving_reduce.py, support_reduce_hit.json: gezielte Frobenius-Gegenproben und die vorgeschalteten Modelltests. Der Referenzlauf reproduziert die zwei positiven Gegenbeispiele und ihre vollständige Brent-Prüfung. Das explorative support_projection.py ist ein exakter GF2(s)-Test der reduzierten Ausgabebedingung, kein Ausschluss beliebiger Verfahren.
