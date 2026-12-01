import importlib.util, sys
spec=importlib.util.spec_from_file_location('dk',sys.argv[1]); dk=importlib.util.module_from_spec(spec); spec.loader.exec_module(dk)
dk.MODULE.append(('E0/E1', lambda a: (a['eD']!=0 or 3*a['n']<=a['m']) and (a['eD']!=1 or a['s']<=1)))
for m,r in [(12,59),(13,64)]:
    rows=list(dk.enumerate_cases(m,r,'normal'))
    cores={tuple(a[k] for k in dk.KEY) for a in rows}
    print(m,r,'Kerntupel',len(cores),'erweitert',len(rows),'eD-Werte',sorted({a['eD'] for a in rows})[:6])
