import json,sys
R=json.load(open(sys.argv[1]));assert len(R)==51
for nr,u,eps in ((23,3,1),(14,1,3),(20,2,2)):
    x=R[nr] # Antigravity's numbering is zero-based
    assert (x['profile'],x['kh'],x['u'],x['do'],x['q'],x['D'],x['l0'],x['b'],x['eps'])==('15.10',14,u,2,2,4,4-u,25,eps)
    jU={1:0,2:0,3:1}[u]
    print(nr,u,eps,"h<=8, Y-rank>=h-5-jU",jU,"target B",25)
