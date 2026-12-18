#!/bin/bash
# six blocks of 30 min, 4 cores each: (m10,GF2) (m10,GF3) (m12,GF2) (m12,GF3) per block
cd "$(dirname "$0")"
S=1790
FGOPTS="-R 200000000" ./lauf.sh b1 $S 2:m10-gf2-5p5:101:49 3:m10-gf3-5p5:102:49 2:m12-gf2-3x4:103:59 3:m12-gf3-3x4:104:59
FGOPTS="-R 200000000" ./lauf.sh b2 $S 2:m10-gf2-3p3p4:201:49 3:m10-gf3-3p3p4:202:49 2:m12-gf2-4x3:203:59 3:m12-gf3-4x3:204:59
FGOPTS="-R 200000000 -E 6" ./lauf.sh b3 $S 2:m10-gf2-4p3p3:301:49 3:m10-gf3-4p3p3:302:49 2:m12-gf2-5p4p3:303:59 3:m12-gf3-5p4p3:304:59
FGOPTS="-R 200000000 -E 6" ./lauf.sh b4 $S 2:m10-gf2-5p5:401:49 3:m10-gf3-5p5:402:49 2:m12-gf2-4p5p3:403:59 3:m12-gf3-4p5p3:404:59
FGOPTS="-R 20000000" ./lauf.sh b5 $S 2:m10-gf2-3p3p4:501:49 3:m10-gf3-3p3p4:502:49 2:m12-gf2-3x4:503:59 3:m12-gf3-3x4:504:59
FGOPTS="-R 20000000 -E 6" ./lauf.sh b6 $S 2:m10-gf2-4p3p3:601:49 3:m10-gf3-4p3p3:602:49 2:m12-gf2-4x3:603:59 3:m12-gf3-4x3:604:59
