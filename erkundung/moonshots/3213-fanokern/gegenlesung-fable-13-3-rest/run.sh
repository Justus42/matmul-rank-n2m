#!/bin/sh
# Own runs of the cross-reading (Python 3, standard library only).  Reads the
# known algorithms in verfahren/, the 65er, the rest register and the report's
# output file.  Writes lauf.txt.
cd "$(dirname "$0")"
{
  echo "=== run U: Satz U on spans the report did not use"
  python3 pruefe_u.py 100
  echo "=== run P: Satz 1 to 3, Hilfssatz K, Satz U with two packets"
  python3 pruefe_pakete.py 40
  echo "=== run R: recount of section 5.2"
  python3 register.py
} > lauf.txt 2>&1
echo "wrote lauf.txt"
