from twist_construct import build
from twist import calc
T=build([11430838,3243688,5578607],8,True)
assert len(T)==77
assert calc(T,8,'reconstructed77')[:4]==(3,0,3,8)
import json
assert json.load(open('twist_counter.json'))==[list(x)for x in T]
