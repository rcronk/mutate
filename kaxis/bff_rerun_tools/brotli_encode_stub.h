#pragma once
#include <cstddef>
#include <cstdint>
#define BROTLI_MODE_GENERIC 0
#define BROTLI_BOOL int
#define BROTLI_TRUE 1
static inline int BrotliEncoderCompress(int, int, int, size_t n, const uint8_t*, size_t* out, uint8_t*) { *out = n; return 1; }
static inline size_t BrotliEncoderMaxCompressedSize(size_t n) { return n + 1024; }
