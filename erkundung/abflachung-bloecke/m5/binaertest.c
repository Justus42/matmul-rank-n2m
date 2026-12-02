/* Binary version of Solver.compatible, reducing prefix equations only once. */
#include <stdint.h>

enum { WIDTH = 18, HALF = 9, CHUNK = 1 << HALF };
typedef uint32_t Row;

static void insert(Row basis[WIDTH], Row row)
{
    while (row) {
        unsigned pivot = 31 - __builtin_clz(row);
        if (!basis[pivot]) {
            basis[pivot] = row;
            return;
        }
        row ^= basis[pivot];
    }
}

static Row reduce(const Row basis[WIDTH], Row row)
{
    for (int i = WIDTH - 1; i >= 0; --i) {
        if (row & (1u << i))
            row ^= basis[i];
    }
    return row;
}

typedef struct {
    Row lower[CHUNK], upper[CHUNK];
    Row own[4];
} Prefix;

static Row prefix_remainder(const Prefix *prefix, Row row)
{
    return prefix->lower[row & (CHUNK - 1)] ^ prefix->upper[row >> HALF];
}

static void prepare(Prefix *out, const Row *forms, const unsigned *ids,
                    unsigned count, unsigned omit)
{
    Row basis[WIDTH] = {0};
    for (unsigned j = 0; j < count; ++j) {
        if (j != omit) {
            for (unsigned k = 0; k < 4; ++k)
                insert(basis, forms[4 * ids[j] + k]);
        }
    }

    Row units[WIDTH];
    for (unsigned i = 0; i < WIDTH; ++i)
        units[i] = reduce(basis, 1u << i);
    out->lower[0] = out->upper[0] = 0;
    for (unsigned i = 1; i < CHUNK; ++i) {
        unsigned bit = __builtin_ctz(i), rest = i & (i - 1);
        out->lower[i] = out->lower[rest] ^ units[bit];
        out->upper[i] = out->upper[rest] ^ units[bit + HALF];
    }
    if (omit < count) {
        for (unsigned k = 0; k < 4; ++k)
            out->own[k] = prefix_remainder(out, forms[4 * ids[omit] + k]);
    }
}

static int invertible(unsigned block)
{
    unsigned ad = (block & (block >> 3)) & 1;
    unsigned bc = ((block >> 1) & (block >> 2)) & 1;
    return ad != bc;
}

static int has_invertible_block(const Row own[4])
{
    if ((own[0] & own[3]) ^ (own[1] & own[2]))
        return 1;

    Row occupied = own[0] | own[1] | own[2] | own[3];
    unsigned seen = 0;
    while (occupied) {
        unsigned bit = __builtin_ctz(occupied);
        occupied &= occupied - 1;
        unsigned block = ((own[0] >> bit) & 1) | (((own[1] >> bit) & 1) << 1)
                       | (((own[2] >> bit) & 1) << 2) | (((own[3] >> bit) & 1) << 3);
        if (seen & (1u << block))
            continue;
        for (unsigned other = seen; other; other &= other - 1) {
            if (invertible(block ^ __builtin_ctz(other)))
                return 1;
        }
        seen |= 1u << block;
    }
    return 0;
}

static int extends(const Prefix *prefixes, unsigned size, const Row new[4])
{
    Row own[4];
    for (unsigned k = 0; k < 4; ++k)
        own[k] = prefix_remainder(&prefixes[size], new[k]);
    if (!has_invertible_block(own))
        return 0;

    for (unsigned t = 0; t < size; ++t) {
        const Prefix *prefix = &prefixes[t];
        Row basis[WIDTH] = {0};
        for (unsigned k = 0; k < 4; ++k)
            insert(basis, prefix_remainder(prefix, new[k]));
        for (unsigned k = 0; k < 4; ++k)
            own[k] = reduce(basis, prefix->own[k]);
        if (!has_invertible_block(own))
            return 0;
    }
    return 1;
}

/* Return a flag for each candidate in the input order. */
void compatible_batch(const Row *forms, const unsigned *prefix, unsigned size,
                      const unsigned *candidates, unsigned count, uint8_t *flags)
{
    Prefix prefixes[7];
    for (unsigned t = 0; t <= size; ++t)
        prepare(&prefixes[t], forms, prefix, size, t);
    for (unsigned i = 0; i < count; ++i)
        flags[i] = extends(prefixes, size, forms + 4 * candidates[i]);
}
