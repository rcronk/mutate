// Analysis harness. Includes the authors' unmodified BFF and CheckSelfRep (patched build dir).
#define BFF_HEADS
#include "bff.inc.h"
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <string>
#include <algorithm>
#include <thread>
#include <cstring>
#include <cmath>

namespace { const char *Bff::name() { return "bff"; } }
static std::vector<size_t> Scores(const std::vector<uint8_t>& progs, size_t n, size_t seed) {
  std::vector<size_t> res(n, 0);
  RUN(1, n, CheckSelfRep<Bff>, (uint8_t*)progs.data(), seed, n, res.data(), false);
  return res;
}
static std::string Show(const uint8_t* p) {
  std::string s; char mem[32];
  for (int i = 0; i < 64; i++) s += Bff::MapChar(p[i], mem);
  return s;
}
static std::string Cmds(const uint8_t* p) {  // commands only, others as '.'? use '_' for non-command
  std::string s;
  for (int i = 0; i < 64; i++) {
    BffOp k = Bff::GetOpKind(p[i]);
    s += (k < kNull) ? std::string(1, Bff::CommandRepr()[k]) : (k == kNull ? "0" : "_");
  }
  return s;
}
int main(int argc, char** argv) {
  std::string mode = argv[1];
  if (mode == "scan") {
    FILE* f = fopen(argv[2], "rb");
    size_t reset_index, n, epoch;
    if (fread(&reset_index, 8, 1, f) != 1 || fread(&n, 8, 1, f) != 1 || fread(&epoch, 8, 1, f) != 1) return 1;
    std::vector<uint8_t> soup(n * 64);
    if (fread(soup.data(), 1, soup.size(), f) != soup.size()) return 1;
    fclose(f);
    auto sc = Scores(soup, n, 777);
    size_t bins[8] = {0};
    for (size_t s : sc) {
      int b = s == 0 ? 0 : s < 5 ? 1 : s < 16 ? 2 : s < 32 ? 3 : s < 48 ? 4 : s < 64 ? 5 : 6;
      bins[b]++;
    }
    size_t mx = *std::max_element(sc.begin(), sc.end());
    printf("epoch %zu  s0:%zu s1-4:%zu s5-15:%zu s16-31:%zu s32-47:%zu s48-63:%zu s64:%zu  ge5:%zu max:%zu\n",
           epoch, bins[0], bins[1], bins[2], bins[3], bins[4], bins[5], bins[6],
           bins[2]+bins[3]+bins[4]+bins[5]+bins[6], mx);
    int shown = 0;
    int want = argc > 3 ? atoi(argv[3]) : 0;
    for (size_t i = 0; i < n && shown < want; i++)
      if (sc[i] >= 5) {
        printf("  prog %zu score %zu : %s\n     cmds %s\n", i, sc[i], Show(&soup[i*64]).c_str(), Cmds(&soup[i*64]).c_str());
        shown++;
      }
  } else if (mode == "pairfind") {  // pairfind <dat_before> <slot> <dat_after>
    auto loadf = [&](const char* path, std::vector<uint8_t>& soup) {
      FILE* f = fopen(path, "rb"); size_t a, n, e;
      if (fread(&a, 8, 1, f) != 1 || fread(&n, 8, 1, f) != 1 || fread(&e, 8, 1, f) != 1) exit(1);
      soup.resize(n * 64);
      if (fread(soup.data(), 1, soup.size(), f) != soup.size()) exit(1);
      fclose(f); return n; };
    std::vector<uint8_t> before, after;
    size_t n = loadf(argv[2], before); loadf(argv[4], after);
    size_t slot = atoi(argv[3]);
    int body = 46;
    std::vector<int> hit(2 * n, 99);
    std::vector<size_t> idx(n);
    std::vector<std::thread> th; size_t nt = 24;
    for (size_t t = 0; t < nt; t++) th.emplace_back([&, t]() {
      for (size_t j = t; j < n; j += nt) {
        for (int order = 0; order < 2; order++) {
          uint8_t tape[128];
          if (order == 0) { memcpy(tape, &before[slot*64], 64); memcpy(tape+64, &before[j*64], 64); }
          else { memcpy(tape, &before[j*64], 64); memcpy(tape+64, &before[slot*64], 64); }
          Bff::Evaluate(tape, 8192, false);
          const uint8_t* out = order == 0 ? tape : tape + 64;
          int mism = 0;
          for (int k = 0; k < body; k++) mism += out[k] != after[slot*64+k];
          int changed = 0;
          for (int k = 0; k < body; k++) changed += out[k] != before[slot*64+k];
          hit[2*j+order] = changed > 0 ? mism : 99;
        }
      }
    });
    for (auto& x : th) x.join();
    for (size_t j = 0; j < n; j++) for (int o = 0; o < 2; o++)
      if (hit[2*j+o] <= 4) printf("partner %zu order %s: %d mismatches in first %d bytes; partner prog: %s\n", j, o==0?"slot-first":"slot-second", hit[2*j+o], body, Cmds(&before[j*64]).c_str());
    printf("slot before: %s\n", Cmds(&before[slot*64]).c_str());
  } else if (mode == "rate") {  // rate <dat> <npairs> <rngseed> : replicators formed per random pair
    FILE* f = fopen(argv[2], "rb"); size_t a, n, e;
    if (fread(&a, 8, 1, f) != 1 || fread(&n, 8, 1, f) != 1 || fread(&e, 8, 1, f) != 1) return 1;
    std::vector<uint8_t> soup(n * 64);
    if (fread(soup.data(), 1, soup.size(), f) != soup.size()) return 1;
    fclose(f);
    size_t npairs = (size_t)atof(argv[3]); uint64_t rs = atoll(argv[4]);
    size_t nt = 24;
    std::vector<std::vector<uint8_t>> cand(nt);
    std::vector<size_t> evald(nt, 0);
    std::vector<std::thread> th;
    for (size_t t = 0; t < nt; t++) th.emplace_back([&, t]() {
      uint64_t st = SplitMix64(rs * 1000003 + t);
      for (size_t k = t; k < npairs; k += nt) {
        st = SplitMix64(st); size_t i = st % n;
        st = SplitMix64(st); size_t j = st % n;
        if (i == j) continue;
        uint8_t tape[128];
        memcpy(tape, &soup[i*64], 64); memcpy(tape+64, &soup[j*64], 64);
        Bff::Evaluate(tape, 8192, false);
        evald[t]++;
        for (int h = 0; h < 2; h++) {
          const uint8_t* o = tape + 64*h;
          bool lo = false, hi = false, cp = false;
          for (int q = 0; q < 64; q++) { BffOp kd = Bff::GetOpKind(o[q]); lo |= kd == kLoopStart; hi |= kd == kLoopEnd; cp |= kd == kCopy01 || kd == kCopy10; }
          if (lo && hi && cp) cand[t].insert(cand[t].end(), o, o + 64);
        }
      }
    });
    for (auto& x : th) x.join();
    std::vector<uint8_t> all; size_t total = 0;
    for (size_t t = 0; t < nt; t++) { all.insert(all.end(), cand[t].begin(), cand[t].end()); total += evald[t]; }
    size_t nc = all.size() / 64;
    size_t hits = 0, shown = 0;
    // score in chunks
    for (size_t off = 0; off < nc; off += 200000) {
      size_t m = std::min<size_t>(200000, nc - off);
      std::vector<uint8_t> chunk(all.begin() + off*64, all.begin() + (off+m)*64);
      auto sc = Scores(chunk, m, 777);
      for (size_t q = 0; q < m; q++) if (sc[q] >= 5) { hits++; if (shown < 3) { printf("  example score %zu cmds %s\n", sc[q], Cmds(&chunk[q*64]).c_str()); shown++; } }
    }
    printf("soup epoch-file %s: pairs executed %zu, candidates %zu, outputs scoring >=5: %zu (rate per pair %.3e)\n", argv[2], total, nc, hits, (double)hits / (double)total);
  } else if (mode == "ablate") {  // ablate <dat> <index>
    FILE* f = fopen(argv[2], "rb");
    size_t reset_index, n, epoch;
    if (fread(&reset_index, 8, 1, f) != 1 || fread(&n, 8, 1, f) != 1 || fread(&epoch, 8, 1, f) != 1) return 1;
    std::vector<uint8_t> soup(n * 64);
    if (fread(soup.data(), 1, soup.size(), f) != soup.size()) return 1;
    fclose(f);
    size_t idx = atoi(argv[3]);
    uint8_t orig[64]; memcpy(orig, &soup[idx*64], 64);
    std::vector<uint8_t> v(64*256*64);   // variants: pos*256+val
    for (int i = 0; i < 64; i++) for (int a = 0; a < 256; a++) {
      memcpy(&v[(i*256+a)*64], orig, 64); v[(i*256+a)*64+i] = a;
    }
    auto sc = Scores(v, 64*256, 777);
    size_t base = Scores(std::vector<uint8_t>(orig, orig+64), 1, 777)[0];
    printf("program: %s\nbase score %zu\n", Show(orig).c_str(), base);
    double bits = 0; int essential = 0;
    for (int i = 0; i < 64; i++) {
      int tol = 0;   // values (incl. original) keeping score >= base
      for (int a = 0; a < 256; a++) if (sc[i*256+a] >= base) tol++;
      double b = 8.0 - std::log2((double)tol);
      bits += b; if (tol < 128) essential++;
      printf("pos %2d byte %3d tolerated %3d  bits %.2f\n", i, orig[i], tol, b);
    }
    printf("TOTAL position-wise specified bits %.1f over 64 positions; positions tolerating <half of values: %d\n", bits, essential);
  }
  return 0;
}
