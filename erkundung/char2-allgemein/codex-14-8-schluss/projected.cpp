#include <array>
#include <cstdint>
#include <iostream>
#include <map>
#include <string>
#include <unordered_map>
#include <vector>

using Word = std::uint64_t;

class Basis {
public:
    bool add(Word value) {
        while (value) {
            const int pivot = high_bit(value);
            if (!pivots[pivot]) {
                pivots[pivot] = value;
                occupied |= Word{1} << pivot;
                return true;
            }
            value ^= pivots[pivot];
        }
        return false;
    }

    Word reduce(Word& value) const {
        Word position = occupied;
        Word coordinates = 0;
        while (position) {
            const int pivot = high_bit(position);
            const Word bit = Word{1} << pivot;
            position ^= bit;
            if (value & bit) {
                value ^= pivots[pivot];
                coordinates |= bit;
            }
        }
        return coordinates;
    }

    int rank() const { return __builtin_popcountll(occupied); }

private:
    static int high_bit(Word value) { return 63 - __builtin_clzll(value); }
    std::array<Word, 64> pivots{};
    Word occupied = 0;
};

struct Row {
    Word product = 0;
    Word error = 0;
    int normal = 0;
    int left = 0;
};

struct Block {
    std::vector<Word> products;
    std::vector<Word> errors;
};

struct Group {
    bool occupied = false;
    Word reference = 0;
    Basis differences;
    std::vector<Word> independent_differences;
    unsigned normals = 0;
    Word left_slices = 0;
};

struct Counts {
    long block_sets = 0;
    long passing = 0;
    long pencils = 0;
    long passing_pencils = 0;

    void add(const Counts& other) {
        block_sets += other.block_sets;
        passing += other.passing;
        pencils += other.pencils;
        passing_pencils += other.passing_pencils;
    }

    void print() const {
        std::cout << block_sets << ' ' << passing << ' ' << pencils << ' '
                  << passing_pencils << '\n';
    }
};

using Groups = std::unordered_map<Word, Group>;

int field_product(int a, int b) {
    int value = 0;
    while (b) {
        if (b & 1) {
            value ^= a;
        }
        b >>= 1;
        a <<= 1;
        if (a & 128) {
            a ^= 131;
        }
    }
    return value;
}

class Field {
public:
    Field() {
        for (int a = 0; a < 128; ++a) {
            for (int b = 0; b < 128; ++b) {
                product[a][b] = field_product(a, b);
                if (product[a][b] == 1) {
                    inverse[a] = b;
                }
            }
        }
    }
    std::array<std::array<unsigned char, 128>, 128> product{};
    std::array<unsigned char, 128> inverse{};
};

bool generic_full_rank(const std::array<Word, 4>& left_slices, int key_count) {
    const int width = key_count == 4 ? 6 : key_count == 2 ? 3 : 0;
    if (!width) {
        return true;
    }
    static const Field field;
    std::array<std::array<int, 6>, 6> pivots{};
    int rank = 0;
    for (int i = 1; i < key_count; ++i) {
        Word remaining = left_slices[i];
        while (remaining) {
            const int a = __builtin_ctzll(remaining);
            remaining &= remaining - 1;
            std::array<int, 6> row{};
            for (int j = 0; j < width / 3; ++j) {
                if (i & (1 << j)) {
                    for (int k = 0; k < 3; ++k) {
                        row[3 * j + k] = ((a >> k) & 1) | (((a >> (k + 3)) & 1) << 1);
                    }
                }
            }
            for (int col = 0; col < width; ++col) {
                const int value = row[col];
                if (!value) {
                    continue;
                }
                if (!pivots[col][col]) {
                    for (int k = col; k < width; ++k) {
                        pivots[col][k] = field.product[field.inverse[value]][row[k]];
                    }
                    if (++rank == width) {
                        return true;
                    }
                    break;
                }
                for (int k = col; k < width; ++k) {
                    row[k] ^= field.product[value][pivots[col][k]];
                }
            }
        }
    }
    return false;
}


bool joint_rank(int target_rank, const Groups& groups, const std::vector<Word>& keys) {
    Basis joined, labels;
    std::array<unsigned, 4> normal_sets{};
    std::array<Word, 4> left_slices{};
    for (unsigned i = 0; i < keys.size(); ++i) {
        const auto group = groups.find(keys[i]);
        if (group == groups.end()) {
            continue;
        }
        labels.add(i);
        normal_sets[i] = group->second.normals;
        left_slices[i] = group->second.left_slices;
        joined.add(group->second.reference | (Word{i} << 36));
        for (Word difference : group->second.independent_differences) {
            joined.add(difference);
        }
    }
    for (unsigned f = 1; f < keys.size(); ++f) {
        unsigned normal_support = 0;
        for (unsigned i = 1; i < keys.size(); ++i) {
            if (__builtin_parity(f & i)) {
                normal_support |= normal_sets[i];
            }
        }
        if (__builtin_popcount(normal_support) == 1) {
            return false;
        }
    }
    return joined.rank() - labels.rank() == target_rank &&
           generic_full_rank(left_slices, keys.size());
}

void test_blocks(const std::vector<Row>& rows, const std::vector<Word>& targets,
                 const std::vector<const Block*>& blocks, int right_dim,
                 Counts& dim_one, Counts& dim_two) {
    Basis yr, er, profiles;
    for (const Block* block : blocks) {
        for (Word value : block->products) {
            yr.add(value);
        }
        for (Word value : block->errors) {
            er.add(value);
            for (int i = 0; i < 6; ++i) {
                profiles.add(((value >> i) & 1) | (((value >> (6 + i)) & 1) << 1));
            }
        }
    }
    if (profiles.rank() < 2) {
        return;
    }
    ++dim_one.block_sets;
    if (blocks.size() <= 2) {
        ++dim_two.block_sets;
    }

    Basis tr;
    for (Word value : targets) {
        yr.reduce(value);
        tr.add(value);
    }
    Groups groups;
    Basis reachable;
    for (Row row : rows) {
        yr.reduce(row.product);
        const Word coords = tr.reduce(row.product);
        er.reduce(row.error);
        auto& group = groups[row.product | (row.error << (12 * right_dim))];
        group.normals |= 1U << row.normal;
        group.left_slices |= Word{1} << row.left;
        if (!group.occupied) {
            group.occupied = true;
            group.reference = coords;
        }
        const Word difference = coords ^ group.reference;
        if (group.differences.add(difference)) {
            group.independent_differences.push_back(difference);
        }
        reachable.add(coords);
    }
    if (reachable.rank() != tr.rank()) {
        return;
    }
    bool one = joint_rank(tr.rank(), groups, {0});
    std::vector<Word> nonzero;
    for (const auto& entry : groups) {
        if (entry.first) {
            nonzero.push_back(entry.first);
            if (!one && joint_rank(tr.rank(), groups, {0, entry.first})) {
                one = true;
            }
        }
    }
    if (one) {
        ++dim_one.passing;
        if (blocks.size() <= 2) {
            ++dim_two.passing;
        }
        return;
    }
    if (blocks.size() > 2) {
        return;
    }
    for (std::size_t i = 0; i < nonzero.size(); ++i) {
        for (std::size_t j = i + 1; j < nonzero.size(); ++j) {
            if (joint_rank(tr.rank(), groups, {0, nonzero[i], nonzero[j],
                                              nonzero[i] ^ nonzero[j]})) {
                ++dim_two.passing;
                return;
            }
        }
    }
}

int main() {
    std::string model;
    int first, second, right_dim, block_count, row_count, target_count;
    std::map<std::string, std::array<Counts, 2>> totals;
    std::cout << "model u pencil-first pencil-second block-options omega-rows "
                 "block-sets passing-block-sets pencils passing-pencils\n";
    while (std::cin >> model >> first >> second >> right_dim >> block_count
                   >> row_count >> target_count) {
        std::vector<Block> blocks(block_count);
        for (Block& block : blocks) {
            int size;
            std::cin >> size;
            block.products.resize(size);
            block.errors.resize(size);
            for (Word& value : block.products) {
                std::cin >> value;
            }
            for (Word& value : block.errors) {
                std::cin >> value;
            }
        }
        std::vector<Row> rows(row_count);
        for (Row& row : rows) {
            std::cin >> row.product >> row.error >> row.normal >> row.left;
        }
        std::vector<Word> targets(target_count);
        for (Word& value : targets) {
            std::cin >> value;
        }

        Counts one, two;
        for (int i = 0; i < block_count; ++i) {
            test_blocks(rows, targets, {&blocks[i]}, right_dim, one, two);
            for (int j = i + 1; j < block_count; ++j) {
                test_blocks(rows, targets, {&blocks[i], &blocks[j]}, right_dim, one, two);
                for (int k = j + 1; k < block_count; ++k) {
                    test_blocks(rows, targets, {&blocks[i], &blocks[j], &blocks[k]},
                                right_dim, one, two);
                }
            }
        }
        for (int u : {2, 1}) {
            Counts& counts = u == 1 ? one : two;
            counts.pencils = counts.block_sets != 0;
            counts.passing_pencils = counts.passing != 0;
            totals[model][u - 1].add(counts);
            if (counts.pencils) {
                std::cout << model << ' ' << u << ' ' << first << ' ' << second
                          << ' ' << block_count << ' ' << row_count << ' ';
                counts.print();
            }
        }
        std::cout << std::flush;
    }
    for (const auto& entry : totals) {
        for (int u : {1, 2}) {
            std::cout << entry.first << ' ' << u << " total ";
            entry.second[u - 1].print();
        }
    }
}
