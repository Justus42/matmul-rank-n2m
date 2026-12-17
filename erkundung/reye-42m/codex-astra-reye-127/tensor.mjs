// Clear all denominators at once, then contract by output coordinate.
import { readFileSync } from 'node:fs';
import assert from 'node:assert/strict';

function gcd(a, b) {
    while (b) [a, b] = [b, a % b];
    return a;
}

for (const path of process.argv.slice(2)) {
    const { n, p, m, rank, terms } = JSON.parse(readFileSync(path, 'utf8'));
    const field = BigInt(path.match(/_gf(\d+)\.json$/)?.[1] ?? 0);
    assert.deepEqual([n, p, rank, terms.length], [4, 2, 8*m - ({12:20,17:28,20:33})[m], rank]);
    let den = 1n;
    function parse(x) {
        assert(typeof x === 'string' && /^-?\d+(\/\d+)?$/.test(x));
        const [a, b = 1n] = x.split('/').map(BigInt);
        assert(b > 0n && (!field || b === 1n));
        den = den / gcd(den, b) * b;
        return [a, b];
    }
    const factors = terms.map(t => [t.alpha, t.beta, t.gamma].map((matrix, k) => {
        assert.equal(matrix.length, [n,p,n][k]);
        assert(matrix.every(row => row.length === [p,m,m][k]));
        return matrix.flat().map(parse);
    }));
    const scaled = factors.map(t => t.map(v => v.map(([a,b]) => a * (den/b))));
    let bad = 0;
    for (let out = 0; out < n*m; ++out) {
        const slice = Array.from({length:n*p}, () => Array(p*m).fill(0n));
        for (const [a,b,c] of scaled) {
            if (!c[out]) continue;
            for (let x = 0; x < n*p; ++x) {
                if (!a[x]) continue;
                for (let y = 0; y < p*m; ++y) slice[x][y] += a[x]*b[y]*c[out];
            }
        }
        for (let h = 0; h < p; ++h)
            slice[Math.floor(out/m)*p+h][h*m+out%m] -= den**3n;
        for (const value of slice.flat()) if (field ? value % field : value) ++bad;
    }
    console.log(path, 'violations', bad, '/', n*p*p*m*n*m);
    assert.equal(bad, 0);
}
