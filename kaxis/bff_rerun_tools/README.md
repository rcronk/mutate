# Re-running Computational Life (slice 16)

Tools for `kaxis/bff_rerun.py`. The simulator is the authors' CuBFF
(github.com/paradigms-of-intelligence/cubff, Apache 2.0), downloaded by `build.sh`, not
copied here. Treat the download as untrusted data: `build.sh` takes an empty work directory.

## Two changes to the authors' code (nothing else)

1. `common_language.h.patch`: the CPU `RUN` macro used `#pragma omp parallel for`; this
   machine has no OpenMP runtime, so it runs the same per-program function over
   `std::thread` workers instead. The per-program work is untouched.
2. `brotli_encode_stub.h`: brotli is not installed, so its compressed-size call is a
   stub. The authors' compressed-size 'higher entropy' column is therefore meaningless in
   this build. Replicators are counted with the authors' own `CheckSelfRep`, which does
   not use it. The compiler is zig from the `ziglang` PyPI wheel, via `uv`.

## Slice 17 control (`readonly_partner.patch`, `build/main_ro`)

`build.sh` also builds `main_ro` from a copy of the source with one block added to the
authors' `MutateAndRunPrograms`: the second half of the joined tape is saved before the first
runs and restored after, so nothing the first program wrote there persists (mutation still
applies to both halves first). The authors' `CheckSelfRep` is unchanged and still tests the
full rule. Reproduce a run: `main_ro --lang bff --seed 1 --max_epochs 10000 --eval_selfrep
--print_interval 16 --disable_output --log log.csv`. A rebuild from scratch reproduces the
control log of the recorded run exactly (checked for seed 1 over 1,400 epochs).

## Slice 18 variant (`partial_write.patch`, `build/main_pw16`, `main_pw32`, `main_pw48`)

Writes into the partner's tape persist only for its first N bytes. N = 64 reproduced the
normal rule's seed 3 log exactly. Runs: the slice 17 command with `--max_epochs 10000
--stopping_selfrep_count 2000`, seeds 1-5.

## Reproducing what the module records

```
build.sh WORK                                    # builds WORK/build/main and WORK/build/an
main --lang bff --seed 3 --max_epochs 560 --print_interval 16 --save_interval 16 \
     --disable_output --eval_selfrep --checkpoint_dir CK --log log.csv
main ... --load CK/0000000480.dat --max_epochs 520 --print_interval 1 --save_interval 1 \
     --checkpoint_dir CKF --eval_selfrep --log fine.csv      # resume at one-epoch resolution
an scan FILE [N]            # graded scores, and N example replicators
an ablate FILE SLOT         # every byte x 255 substitutions, position-wise specified bits
an pairfind BEFORE SLOT AFTER   # which partner's execution produced the slot's new content
an rate FILE NPAIRS RNGSEED     # replicators per random pair (prefiltered, see an.cc)
```

Runs are deterministic for a seed (the resumed run reproduced the original log). A file
`CK/00000000NNN.dat` holds the soup that the log prints as epoch NNN+1. `trace.py`,
`near.py` and `accum.py` read those files with plain Python.

## Limits of the tools

`an` evaluates pairs with 8192 steps, and so does the simulator's soup: the hardcoded
`8 * 1024` at `common_language.h:196`. An earlier version of this line said the
simulator's default is 32768, which is the `--run_steps` flag and reaches only the
interactive one-program runner, not the soup. The two match. `an rate`
scores only outputs that contain a loop and a copy command, a necessary condition
for the authors' test but still a prefilter. `an ablate` tries single-byte
changes only and treats positions as independent.
