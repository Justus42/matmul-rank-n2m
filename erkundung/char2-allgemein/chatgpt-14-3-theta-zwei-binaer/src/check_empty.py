from pathlib import Path
import sys
n=sum(bool(s.strip()) for s in Path(sys.argv[1]).read_text().splitlines())
print(Path(sys.argv[1]).name, 'rows', n)
if n:sys.exit(7)
