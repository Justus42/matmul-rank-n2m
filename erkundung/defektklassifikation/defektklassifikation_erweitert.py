#!/usr/bin/env python3
"""Erweiterte Defektklassifikation d=0; keine Existenzpruefung.
Archivfassung: Basisfilter unveraendert; zusaetzliche Stufen U, E0, E1,
Buendel (neuer Prosabeweis, unter Pruefvorbehalt).
Python >=3.9, nur Standardbibliothek. Quellen: H = hebel-sol.md (GitHub
Blob 6542a3ff4a32c61c15f5e5ce2e387631e97fd25c); A = antwort.md
(Upload, 01.12.2026). Zeilennummern beziehen sich auf diese Fassungen.
F = schranke-familie-3.md (Upload). D = eigene, elementare Herleitung.

Profile: normal = (SC),(FE), mit (T15) wie in H;
generic = (SC),(FE), bewegter Rahmen, char != 2, ohne (T15);
both = Schnitt als zusaetzlicher Test, nur wenn (T15) im selben
Rahmen nachgewiesen ist. Keine Vermutungen werden als Filter benutzt.
"""
import argparse
import csv
from itertools import product
from collections import Counter, defaultdict
from pathlib import Path

# Jede Bedingung hat eine Quellenangabe. Alle Zahlen sind ganze Zahlen.
CORE = [
    ('H 47-51, A 94: k,z,delta,Kpp', lambda a: a['k']==a['r']-3*a['m'] and a['z']==6*a['m']-a['r']+a['g'] and a['delta']==a['g']+a['d'] and a['Kpp']==3*a['m']+a['delta']),
    ('H 55,59,61: e,h,n', lambda a: a['e']==3*a['k']-3*a['m']+a['n']-a['Kpp'] and a['h']==a['z']-3*a['n']+a['s'] and a['n']==15*a['m']-3*a['r']+a['delta']+a['e']),
    ('H 63-64: beide exakten Identitaeten', lambda a: a['x']==a['v']+a['g']+2*a['d']+2*a['e']+a['h'] and 5*a['s']==3*a['m']-8*a['x']+10*a['g']+15*a['d']+15*a['e']+5*a['h']),
    ('H 47,69, A 96; D: Inklusionen und N=V0 P1', lambda a: 0<=a['s']<=a['n']<=a['m'] and a['v']==a['n']-a['s'] and 0<=a['t']<=min(a['v'],2*a['s']) and a['s']+a['t']<=a['n']),
    ('H 49,51; D: 0<=rk L<=dim(Kprime/J), m<=dim(J P1)<=k', lambda a: 0<=a['g']<=a['k']-a['m'] and a['rankL']==a['k']-a['m']-a['g'] and a['JP1']==a['k']-a['g'] and a['z']==3*a['m']-a['JP1']),
    ('H 55-64, A 94; D: Kpp ist Unterraum von K^r', lambda a: a['k']<=a['Kpp']<=a['r']),
    ('H 77, A 58: Fehlerbudget', lambda a: 0<=a['eps']<=3*a['delta']),
]
NORMAL = [
    ('H 70-71: T15, r<5m, g+2d<=x-2', lambda a: a['g']+2*a['d']<=a['x']-2),
    ('H 70: s=0 => v=n>=3; s>0 => v>=t>=2', lambda a: (a['v']>=3 if a['s']==0 else a['t']>=2)),
    ('H 41,70; D: T15 auf J und D_N, a_i D_N in J', lambda a: a['JP1']>=a['m']+2 and (a['n']==0 or a['n']+2<=a['m'])),
    ('H 77: verfeinertes Fehlerbudget fuer s>0', lambda a: a['s']==0 or (a['eps']<=3*(a['x']-a['t']) and a['t']+a['eps']<=3*a['x']-4)),
    ('H 89: kubische Schranke nach Einsetzen des Fehlerbudgets', lambda a: a['s']==0 or 2*a['s']<=4*a['t']**3+3*a['x']*(a['t']**2+a['t'])),
]
GENERIC = [('A 38-62: s<=6 eps (nur char != 2, bewegter Rahmen)', lambda a: a['s']<=6*a['eps'])]
MODULE = [
    ('A 94: |Omega|=6m-r+e_D=2s+3v+h-g+e_D', lambda a: a['Omega']==6*a['m']-a['r']+a['eD']==2*a['s']+3*a['v']+a['h']-a['g']+a['eD']),
    ('A 94, D1; D: 0<=|Y|<=r, e_D=2k-|Y|', lambda a: 0<=a['Y']<=a['r'] and a['Y']+a['Omega']==a['r'] and a['eD']==2*a['k']-a['Y']),
    ('A 94 (K3): s<=2e_D', lambda a: a['s']<=2*a['eD']),
    ('A 94: e_D<=2(delta+eta); D: dim M<=r', lambda a: a['eD']<=2*(a['delta']+a['eta']) and 0<=a['eta']<=a['r']-a['Kpp']),
    ('F 65-70 (K1,K2,K3); D: d=0 => eta=0, s<=4delta', lambda a: a['d']!=0 or (a['eta']==0 and a['s']<=4*a['delta'])),
    ('A 96: Koszul-Bild in Omega, nichtnegative Kodimension', lambda a: 2*a['s']+3*a['t']<=a['Omega'] and a['Omega']-2*a['s']-3*a['t']==a['eD']-a['g']+3*(a['v']-a['t'])+a['h']),
    ('A 96: Kodimension >= s/2-x', lambda a: 2*(a['Omega']-2*a['s']-3*a['t'])>=a['s']-2*a['x']),
]

def ok(a, conditions):
    return all(test(a) for _,test in conditions)

def enumerate_cases(m,r,profile, char2=False):
    x=5*r-24*m
    assert 0<=x and r<5*m
    k=r-3*m
    conditions=CORE+(NORMAL if profile in ('normal','both') else [])+(GENERIC if profile in ('generic','both') else [])
    for g,d,e,h in product(range(x+1),repeat=4):
        # H 63: alle nichtnegativ; daher jeder der vier Parameter <=x.
        v=x-g-2*d-2*e-h
        if v<0: continue
        delta=g+d; n=15*m-3*r+delta+e; s=n-v
        if not 0<=s<=n: continue
        z=6*m-r+g; Kpp=3*m+delta; JP1=k-g; rankL=k-m-g
        for t in range(v+1):
            for eps in range(3*delta+1):
                a=dict(m=m,r=r,x=x,k=k,g=g,d=d,e=e,h=h,v=v,s=s,n=n,z=z,delta=delta,Kpp=Kpp,JP1=JP1,rankL=rankL,t=t,eps=eps)
                if not ok(a,conditions): continue
                for eta in range(1 if d==0 else r-Kpp+1):
                    for eD in range(max((s+1)//2,2*s+3*t-(6*m-r)),min(2*k,2*(delta+eta))+1):
                        Y=2*k-eD; Omega=r-Y
                        b=dict(a,eta=eta,eD=eD,Y=Y,Omega=Omega)
                        if not ok(b,MODULE): continue
                        if char2:
                            # A 82-88: k0>=m/10-28x/5. k0<=m by definition.
                            # Projektion: alle zulaessigen Werte als Intervall.
                            lo=max(0,(m-56*x+9)//10)
                            if lo>m: continue
                            b.update(k0_min=lo,k0_max=m)
                        yield b

KEY=('g','d','e','h','v','s')
FULL=KEY+('t','eps','eta','eD')

def report(m,r,profile,output=None,char2=False):
    rows=list(enumerate_cases(m,r,profile,char2))
    groups=defaultdict(list)
    for a in rows: groups[tuple(a[key] for key in KEY)].append(a)
    cores=sorted(groups)
    triples={tuple(a[key] for key in KEY+('t','eps')) for a in rows}
    print(f'\nm={m} r={r} x={5*r-24*m} Profil={profile} char2={char2}')
    print(f'Kerntupel={len(cores)}; mit t,eps={len(triples)}; mit eta,eD={len(rows)}')
    print('Kerntupel nach s:',dict(sorted(Counter(a[-1] for a in cores).items())))
    print('Kerntupel mit d=0:',sum(a[1]==0 for a in cores))
    print('g d e h v s | t-Bereich eps-Bereich eta-Bereich eD-Bereich | Anzahl')
    for core in cores:
        group=groups[core]
        ranges=' '.join(f'{min(a[key] for a in group)}..{max(a[key] for a in group)}' for key in ('t','eps','eta','eD'))
        print(*core,'|',ranges,'|',len(group))
    if output is not None and rows:
        p=output/f'defekte_m{m}_r{r}_{profile}.csv'
        with p.open('w',newline='',encoding='utf-8') as f:
            w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    return len(cores),len(triples),len(rows)

# Erweiterung fuer d=0. p = eD = dim D, u = dim U = p-g.
# Die neuen Bedingungen werden nur im selben Rahmen angewandt.
# "known": Folgerungen aus vorhandenen Saetzen, siehe Begleitnotiz Abschnitt 2.
# "pencil": zusaetzlich neuer Prosabeweis, nur unter (FB) und (T15).
EXTRA = [
    ('Notiz §2; K1, FE, T8, D1: d=0 => g<=p<=2g (dim U=p-g)',
     lambda a: a['d']!=0 or a['g']<=a['eD']<=2*a['g']),
    ('R328E0.lean, theorem e0; D1: p=0 => 3*n<=m',
     lambda a: a['eD']!=0 or 3*a['n']<=a['m']),
    ('R328E1.lean, theorem e1; D1: p=1 => s<=1',
     lambda a: a['eD']!=1 or a['s']<=1),
    ('Notiz §3, neuer Hilfssatz: d=0,g=1,p=2 => s<=1; (FB),(T15)',
     lambda a: a['d']!=0 or a['g']!=1 or a['eD']!=2 or a['s']<=1),
]
STAGES = [('basis',0),('U',1),('E0',2),('E1',3),('Buendel',4)]

def projections(rows):
    return ({tuple(a[k] for k in KEY) for a in rows},
            {tuple(a[k] for k in KEY+('eD',)) for a in rows})

def report_extension(m,r,output=None):
    # Der normale Rahmen wird von Anfang an mit FB gewaehlt (frame_b0).
    # Keine Annahme der Invarianz von d,g,p,s unter Rahmenwechsel.
    base=[a for a in enumerate_cases(m,r,'normal') if a['d']==0]
    print(f'\nm={m} r={r} x={5*r-24*m}; d=0; Profil normal')
    print('Stufe | Kerntupel | Kerntupel+p | volle numerische Tupel')
    for name,i in STAGES:
        rows=[a for a in base if ok(a,EXTRA[:i])]
        cores,pairs=projections(rows)
        print(f'{name:8} {len(cores):8} {len(pairs):15} {len(rows):22}')
        if output is not None:
            with (output/f'm{m}_r{r}_{name}.csv').open('w',newline='',encoding='utf-8') as f:
                w=csv.writer(f); w.writerow(KEY+('p',)); w.writerows(sorted(pairs))
    before,_=projections(base)
    established,_=projections([a for a in base if ok(a,EXTRA[:3])])
    final,_=projections([a for a in base if ok(a,EXTRA)])
    print('Kerntupel entfernt durch U,E0,E1:', sorted(before-established))
    print('Kerntupel entfernt durch neuen Hilfssatz (vorbehaltlich Pruefung):')
    for c in sorted(established-final): print(*c)
    print('Verbleibende Kerntupel (g d e h v s) und moegliche p:')
    groups=defaultdict(set)
    for a in rows: groups[tuple(a[k] for k in KEY)].add(a['eD'])
    for c,ps in sorted(groups.items()): print(*c,'|',','.join(map(str,sorted(ps))))
    print('Verteilung nach g, Basis -> Buendel:')
    b=Counter(c[0] for c in before); f=Counter(c[0] for c in final)
    for g in sorted(b): print(g,b[g],f[g])
    return (len(before),len(final))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description='Defektklassifikation d=0; normaler Rahmen mit FB fuer den neuen Prosabeweis.')
    parser.add_argument('--conditions',action='store_true',help='Quellen aller Filter ausgeben')
    parser.add_argument('--csv-dir',type=Path,help='CSV der Projektion auf Kerntupel+p je Stufe')
    args=parser.parse_args()
    if args.conditions:
        for name,conds in [('CORE',CORE),('NORMAL',NORMAL),('MODULE',MODULE),('EXTRA',EXTRA)]:
            print(name); print('\n'.join('  '+label for label,_ in conds))
    if args.csv_dir: args.csv_dir.mkdir(parents=True,exist_ok=True)
    print('Buendel-Stufe verwendet einen neuen, noch nicht formalisierten Prosabeweis.')
    for m,r in [(12,59),(13,64)]:
        report_extension(m,r,args.csv_dir)
