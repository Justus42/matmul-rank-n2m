#include <algorithm>
#include <array>
#include <chrono>
#include <cstdlib>
#include <iostream>
#include <random>
#include <set>
#include <vector>

// Projective VQ2 filter. Exhaustive through GF(8), sampled over GF(16).
// A marked triple of concurrent primal lines gives three collinear dual points.
using Point = std::array<int, 3>;
using Six = std::array<int, 6>;
using Four = std::array<int, 4>;
int q, mul[16][16], inv[16];
std::vector<Point> plane;
int line[273][273], value[273][273], cubic[273][10];
std::array<long long, 4> counts{};
using Marks = std::array<int,3>;
Marks marked[6][4096];
std::array<int,13> path_ranks{};
int dependent_bases=0;

Point cross(const Point& a, const Point& b) {
    Point c{};
    for (int i = 0; i < 3; ++i) {
        int j = (i+1)%3, k = (i+2)%3;
        c[i] = mul[a[j]][b[k]] ^ mul[a[k]][b[j]];
    }
    return c;
}

int index(Point p) {
    int pivot = 0;
    for (int x : p) if (x) { pivot = x; break; }
    if (!pivot) std::abort();
    for (int& x : p) x = mul[x][inv[pivot]];
    return std::find(plane.begin(), plane.end(), p) - plane.begin();
}

void setup(int modulus) {
    for (int i=0; i<q; ++i) for (int j=0; j<q; ++j) {
        int a=i, b=j, product=0;
        while (b) {
            if (b&1) product ^= a;
            b >>= 1;
            a <<= 1;
            if (a&q) a ^= modulus;
        }
        mul[i][j] = product;
        if (product==1) inv[i]=j;
    }
    for (int i=0; i<q; ++i) for (int j=0; j<q; ++j)
        plane.push_back({1,i,j});
    for (int i=0; i<q; ++i) plane.push_back({0,1,i});
    plane.push_back({0,0,1});
    for (int i=0; i<(int)plane.size(); ++i) {
        const auto& p=plane[i];
        int t=0;
        for (int a=0; a<3; ++a) for (int b=a; b<3; ++b)
            for (int c=b; c<3; ++c) cubic[i][t++]=mul[mul[p[a]][p[b]]][p[c]];
        for (int j=0; j<(int)plane.size(); ++j) {
            auto r=plane[j];
            value[i][j]=mul[p[0]][r[0]]^mul[p[1]][r[1]]^mul[p[2]][r[2]];
            if (i!=j) line[i][j]=index(cross(p,r));
        }
    }
}

bool unisolvent(const Six& L, const Four& H) {
    int m[10][10];
    for (int i=0; i<10; ++i) std::copy_n(cubic[i<6?L[i]:H[i-6]],10,m[i]);
    for (int j=0; j<10; ++j) {
        int p=j;
        while (p<10 && !m[p][j]) ++p;
        if (p==10) return false;
        if (p!=j) std::swap(m[p],m[j]);
        for (int i=j+1; i<10; ++i) {
            int s=mul[m[i][j]][inv[m[j][j]]];
            for (int k=j; k<10; ++k) m[i][k]^=mul[s][m[j][k]];
        }
    }
    return true;
}

using Matrix = std::vector<std::vector<int>>;

int reduce(Matrix& a, int columns) {
    int rank=0;
    for (int j=0; j<columns && rank<(int)a.size(); ++j) {
        int p=rank;
        while (p<(int)a.size() && !a[p][j]) ++p;
        if (p==(int)a.size()) continue;
        std::swap(a[p],a[rank]);
        int scale=inv[a[rank][j]];
        for (int& x : a[rank]) x=mul[x][scale];
        for (int i=0; i<(int)a.size(); ++i) if (i!=rank && a[i][j]) {
            int m=a[i][j];
            for (int k=j; k<(int)a[i].size(); ++k) a[i][k]^=mul[m][a[rank][k]];
        }
        ++rank;
    }
    return rank;
}

std::vector<int> square_tensor(int p, int l) {
    std::vector<int> out;
    for (int i=0; i<3; ++i) for (int j=i; j<3; ++j) for (int x : plane[l])
        out.push_back(mul[mul[plane[p][i]][plane[p][j]]][mul[x][x]]);
    return out;
}

// Exactly one triple among the six lines: the marked directions fill V.
// A different scaling of each point multiplies all four images by the
// same invertible block diagonal matrix and preserves their joint rank.
void count_path_rank(const Six& L, const Four& H, int key) {
    std::vector<std::vector<int>> columns;
    std::vector<int> block_points;
    int star=index({0,0,1});
    for (int l=0; l<6; ++l) for (int p : marked[l][key]) {
        if (l==2 && p==star) continue;
        columns.push_back(square_tensor(p,L[l]));
        block_points.push_back(p);
    }
    for (int h : H) {
        int count=0;
        for (int p=0; p<(int)plane.size() && count<3; ++p) if (!value[h][p]) {
            columns.push_back(square_tensor(p,h));
            ++count;
        }
    }
    Matrix coords(17,std::vector<int>(29));
    for (int i=0; i<17; ++i) for (int j=0; j<29; ++j) coords[i][j]=columns[j][i];
    if (reduce(coords,17)!=17) {
        ++dependent_bases;
        return;
    }
    Matrix images(17,std::vector<int>(12));
    for (int i=0; i<17; ++i) for (int j=0; j<12; ++j)
        images[i][j]=mul[coords[i][17+j]][value[block_points[i]][H[j/3]]];
    ++path_ranks[reduce(images,12)];
}

bool common_weights(const Six& L, const Four& H) {
    // At fixed L, using normalized secant representatives scales D_L by
    // a constant independent of H. Projectivizing D_L/G_L cancels it.
    std::array<bool,4096> allowed{};
    allowed.fill(true);
    int star_point=index({0,0,1});
    for (int slot=0; slot<6; ++slot) {
        int l=L[slot];
        Four d{1,1,1,1};
        for (int m : L) if (m!=l)
            for (int h=0; h<4; ++h) d[h]=mul[d[h]][value[line[l][m]][H[h]]];
        std::vector<int> possible;
        for (int p=0; p<(int)plane.size(); ++p)
            if (!value[l][p] && std::all_of(H.begin(),H.end(),
                    [p](int h){return value[h][p]!=0;})) possible.push_back(p);
        std::array<bool,4096> next{};
        bool found=false;
        for (int i=0; i<(int)possible.size(); ++i)
            for (int j=0; j<i; ++j) for (int k=0; k<j; ++k) {
                int a=possible[i], b=possible[j], c=possible[k];
                if (!value[l][star_point] && a!=star_point && b!=star_point && c!=star_point)
                    continue; // the marked star is a two-dimensional block
                Four t{};
                for (int h=0; h<4; ++h) {
                    int g=mul[mul[value[H[h]][a]][value[H[h]][b]]][value[H[h]][c]];
                    t[h]=mul[d[h]][inv[g]];
                }
                int key=0;
                for (int h=1; h<4; ++h) key=q*key+mul[t[h]][inv[t[0]]];
                if (allowed[key]) {
                    next[key]=true;
                    found=true;
                    if (q==16) marked[slot][key]={a,b,c};
                }
            }
        if (!found) return false;
        allowed=next;
    }
    if (q==16) for (int key=0; key<q*q*q; ++key) if (allowed[key]) {
        count_path_rank(L,H,key);
    }
    return true;
}

void search(const Six& L) {
    ++counts[0];
    std::set<int> secants;
    for (int i=0; i<6; ++i) for (int j=0; j<i; ++j) secants.insert(line[L[i]][L[j]]);
    std::vector<int> outer;
    for (int p=0; p<(int)plane.size(); ++p)
        if (std::all_of(secants.begin(),secants.end(),[p](int s){return value[p][s]!=0;}))
            outer.push_back(p);
    for (int i=0; i<(int)outer.size(); ++i) for (int j=0; j<i; ++j)
        for (int k=0; k<j; ++k) for (int u=0; u<k; ++u) {
            Four H{outer[u],outer[k],outer[j],outer[i]};
            ++counts[1];
            if (!unisolvent(L,H)) continue;
            ++counts[2];
            if (common_weights(L,H)) ++counts[3];
        }
}

void sample(const Six& fixed) {
    std::mt19937 rng(20261210);
    int size=plane.size();
    while (counts[0]<1000000) {
        Six L=fixed;
        L[4]=rng()%size;
        L[5]=rng()%size;
        if (std::set<int>(L.begin(),L.end()).size()!=6) continue;
        std::set<int> secants;
        for (int i=0; i<6; ++i) for (int j=0; j<i; ++j) secants.insert(line[L[i]][L[j]]);
        if (secants.size()!=13) continue;  // exactly one triple, the fixed star
        ++counts[0];
        std::vector<int> available;
        for (int p=0; p<size; ++p)
            if (std::all_of(secants.begin(),secants.end(),[p](int s){return value[p][s]!=0;}))
                available.push_back(p);
        // Keep the four projections distinct for each L. This makes its
        // marked cubic unique up to scale for every projective weight key.
        Four H{};
        bool complete=true;
        for (int& h : H) {
            if (available.empty()) { complete=false; break; }
            h=available[rng()%available.size()];
            available.erase(std::remove_if(available.begin(),available.end(),[&](int p) {
                if (p==h) return true;
                return std::any_of(L.begin(),L.end(),[&](int l){return !value[p][line[l][h]];});
            }),available.end());
        }
        if (!complete) continue;
        ++counts[1];
        if (!unisolvent(L,H)) continue;
        ++counts[2];
        if (common_weights(L,H)) ++counts[3];
    }
}

int main(int argc, char** argv) {
    if (argc!=2) return 2;
    q=std::atoi(argv[1]);
    if (q!=2 && q!=4 && q!=8 && q!=16) return 2;
    auto start=std::chrono::steady_clock::now();
    setup(q==2?3:q==4?7:q==8?11:19);
    // Map the marked dual star to z=0 with directions 0, infinity, 1.
    // Send an outside point to the origin and use the residual homothety
    // to normalize the displacement of a second outside point.
    Six L{index({1,0,0}),index({0,1,0}),index({1,1,0}),index({0,0,1}),0,0};
    if (q==16) sample(L);
    else for (int b=0; b<(int)plane.size(); ++b) {
        auto [x,y,z]=plane[b];
        if (!z || (!x&&!y) || (x?x:y)!=z) continue;
        L[4]=b;
        for (int c=0; c<(int)plane.size(); ++c) {
            if (std::find(L.begin(),L.begin()+5,c)!=L.begin()+5) continue;
            L[5]=c;
            search(L);
        }
    }
    std::cout << "q=" << q << " normalized_L=" << counts[0] << " outer_quads=" << counts[1]
              << " cubic_rank_ten=" << counts[2] << " common_VQ2=" << counts[3]
              << " dependent_bases=" << dependent_bases
              << " seconds=" << std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count()
              << '\n';
    for (int r=0; r<=12; ++r) if (path_ranks[r])
        std::cout << "joint_path_rank=" << r << " weight_keys=" << path_ranks[r] << '\n';
}
