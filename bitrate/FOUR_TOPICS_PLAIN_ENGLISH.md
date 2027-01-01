# Four topics, in plain English

Written for the repository's author, who is a software engineer and not a
biologist. No jargon is used that is not explained where it appears. Every
number here is recomputed by a test in this package, so if a number drifts, the
test suite fails.

## Where this sits

**Scale.** Everything below is **level 1 of 6**: one functional part, or one
interface between two parts. The levels are (1) one part, (2) the hundreds to
thousands of parts in one cell, (3) trillions of differentiated cells, (4)
organs with distinct functions, (5) dependencies between organs, (6) signalling
systems that coordinate them. Levels 2 to 6 are untouched by any result here.
One full protein is a toy in that context, and the window of time available is
not large. Nothing below should be read as speaking to the whole problem.

**Direction.** Four of the seven errors caught in this line of work went
*against* the position this repository argues. They are all still in the files.
That is the only reason the rest is worth reading.

## The question you actually asked

You asked whether the argument "building parts separately is much faster" takes
something for granted in the other direction: that the parts you build
separately are the *specific* parts that fit, rather than any three parts thrown
together. A piston does not help you build a piano.

**The answer is yes in one place, and no in another, and both were measured.**

**Yes, and provably so, for recombination.** Recombination is the standard
answer to the cost of building a part: do not search for a new domain, take one
that exists and move it. We priced the best dataset available - 6,561 chimeras
built from three natural cytochrome P450 enzymes, cut at seven crossover points.
Every junction in every one of those 6,561 chimeras is a join between blocks
that were *already present in the parents*. The count of novel junctions is
**zero, by construction**. The experiment cannot test whether a new interface
is findable, because it never makes one. So when that literature says
recombination makes the search cheap, it is reporting the cost of reassembling
parts that already fit. Your objection is exactly right there, and it is not a
matter of interpretation - it is a property of how the library was built.

We also found that the design model those libraries were built on is refuted
both ways by their own data: 297 of 548 chimeras above the model's cutoff fold
when it predicted none would, and 84 of 407 below it fail to fold when it
predicted all would. Both of those are statements about sequences that exist,
so sampling cannot explain either away.

**No, for the one test we could run on real machines.** Here is the test that
speaks most directly to the piano-and-piston point. Take a real molecular
machine, map every contact between its parts, then shuffle *only the labels* -
which part is which - keeping every atom and every contact exactly where it is.
If the machine needs *specific* partners, the real arrangement should have more
same-type contacts than the shuffles do.

We ran that on 30 real structures. **No structure sits above its own shuffle
null. Five sit more than three standard deviations below it.** And the test is
undefined for 17 of the 30, because every part in them is a single copy and
there is nothing to shuffle. At level 1, in the one place we could measure it,
real machines do not show more specific partnering than chance.

That result also cost this project its strongest headline. An earlier pass
found specific partnering rising sharply with machine size - and it was wrong,
because it counted every magnesium ion, zinc ion, sugar and water molecule as a
"machine part". A ribosome contains hundreds of magnesium ions sharing one
identifier, each sitting within 5 angstroms of nearly everything, which turns
that identifier into a hub and manufactures the signal. Restricting to actual
polymer chains reverses the sign of the result. The corrected version is what
you read above.

## What the four topics found

### 1. Real machines: how connected are they?

Thirty structures, selected by a rule fixed before any of them was downloaded,
then mapped atom by atom. The number of interfaces per part grows with the
number of parts as a power law with exponent **0.30** (and 0.27 counting chains
rather than part types). That is the middle one of the three outcomes we
committed to in advance.

What it means in plain terms: when a machine gets bigger, each part does *not*
have to touch every other part (that would be an exponent of 1), and it also is
not stuck at a fixed small number of partners (exponent 0). Past 20 parts, 12 of
13 machines use only **7 to 18 per cent** of the connections they could have.
Real machines are sparse.

> **WITHDRAWN 2027-01-01.** The sparsity measurements above stand - they have a
> label-shuffle null, and that null already cost this project a headline in its
> own favour. Everything from here to the end of section 2 is withdrawn with
> `modularity.py` under `groundcase.RULE`: the cost model was never tested on a
> case whose answer is known independently of it, and the first such case applied
> to it - a turbofan engine - refutes it. The speedup figures below are kept so
> the withdrawal can be checked and may not be cited.

Feeding those measurements back into the cost model gave a speedup of **3.2x to
67x** for building parts separately, median 17x. That figure is withdrawn.

### 2. The one number everything depends on

The cost model reduces to: `speedup = n / max(1 - f, u * f)` where `n` is the
number of parts, `f` is the share of a part's specification that is interface
rather than fold, and `u` is **how many interfaces have to be found with nothing
testable along the way**. Part size cancels out exactly - it does not matter.

`n` is measured (3 to 56 in real machines). `f` is measured (0.071 to 0.326
across eleven systems). **`u` has never been measured in any system**, and
topic 2 showed that chimera libraries cannot measure it even in principle, for
the reason given above. It is the whole argument, and it is empty.

Your point lands here precisely: `u` is the formal name for "the parts have to
be the specific ones that fit". The model has a slot for your objection. Nobody
has put a number in it, in either direction.

> **That last paragraph was wrong, and it is the reason the whole model went.**
> `u` is a *count of untestable interfaces*, not a rarity. The quantity the
> objection is actually about - how rare a part that fits and functions would be
> among possible parts - is `part_bits`, which the model sets to a placeholder
> and which, as the line above proudly says, **cancels out exactly**. A cost
> model in which the rarity of a working part does not matter is not a model of
> finding a working part. The objection never had a slot; it had a cancellation.
> This repository measures rarity elsewhere and nothing connected the two.

### 3. The copying-error threshold

The claim: copy a genome too sloppily and the information is lost. The standard
formula has always been derived on a landscape with one good sequence and
nothing else - a single peak - which is an assumption, not a measurement. We ran
it on a real, completely measured landscape instead (all 8,192 combinations of
13 sites between two working fluorescent proteins), under four different ways of
turning the measured phenotype into fitness, with a control arm the solver had
to pass first.

**The control arm found two defects in our own frozen criteria**, one of which
would have scored a point *against* this project on a test that the hypothesis
itself cannot pass at any genome length in the grid. Both were amended before
the real data was touched, and the commit order proves it.

Three results:

- **The collapse is real, and sharp.** The best sequence loses its majority over
  0.71 decades of mutation rate, which is inside the 0.69-to-0.84 band a true
  single peak gives at the same length. Our pre-registered guess that the
  sharpness would turn out to be an artifact of the single-peak assumption was
  **wrong**. Across all three landscapes six transitions resolved a full width;
  five sit inside that band and one sits just above it, at 0.893 - broader, so
  less sharp than the textbook, on the one landscape we had already flagged as
  compromised.
- **It arrives earlier than the formula allows** - at 0.019 to 0.139 of the
  predicted rate, against 0.163 to 0.432 for a true single peak. The two ranges
  do not overlap anywhere. In fold terms that is between 1.2 and 23 times less
  tolerance of copying error than the textbook gives, depending which ends you
  compare; both are given here because picking one would mean picking the
  flattering one. That counts for this project.
- **But the population does not lose its function when the best sequence loses
  its majority.** Average function still holds half of peak at about eight times
  that mutation rate. And this is not a mean propped up by a lucky few: the
  *median* copy crosses half function at a mutation rate of 0.1233, and half the
  population crosses it at 0.1236 - a difference of 0.3 per cent. On the
  strictest reading, that *most* copies must work, the population outlasts the
  best sequence by **tenfold**. That counts against this project, and it is the
  more important of the two.

The distinction is the whole dispute. "The error threshold" names a collapse in
one sequence's share. "Information is lost" names a collapse in function. On a
measured landscape the first happens and the second does not, so an argument
built on the first does not transfer to the second.

**The honest limit on that**, from the same run: at the highest mutation rate
the population is spread randomly over all 8,192 sequences, and a random
sequence in this landscape *still* retains 12.4 per cent of peak function with
only 0.7 per cent of copies dead. Randomisation is not death here. That is
because the 13 varying sites sit between two working proteins - a benign
neighbourhood, not a general fact. Distort the landscape toward a single peak
and randomisation puts 87.6 per cent of the population at the floor, which is
the check that the benign baseline belongs to this landscape and not to the
method.

**That limit has now been tested, and it split in two.** The whole measurement
was repeated on the two further landscapes - an antibody binding a flu protein
across 65,536 combinations, and the Omicron receptor-binding domain across
32,768. Wherever both the best sequence's collapse and the population's loss of
function can be located, the population outlasts the best sequence: 10.85 and
10.93-fold on the fluorescence data, 8.49-fold on Omicron, 22.81 and 2.93-fold
on the antibody. On the Omicron data read at face value, the population *never*
loses half its function at any mutation rate in the grid, which only gives a
lower bound - more than 659-fold. **So the reversal is a property of real
measured landscapes, not of the one landscape**, and that is the part that
counts against this project.

**But "randomisation is not death" did not survive, and working out why
corrected us.** On the antibody landscape the median copy is dead at the top of
the grid and 89.2 per cent of copies sit at the floor: there, randomisation *is*
death. And the reason the three differ is arithmetic, not biology. At the top of
the range every site is random, so what a random sequence retains is *identical
to the landscape's own average* - 0.124, 0.688 and 0.035 for the three, which I
recomputed straight from the data files and which match the simulation's top row
to four decimals. Quoting 12.4 per cent as a finding about randomisation, as the
earlier version of this report did, credited the simulation with a fact about
*which sites the experimenters chose to vary*. A factor of twenty across three
published datasets.

Which leaves the *size* of the reversal in the same position as the superiority
parameter below: 1.02-fold to more than 658-fold, depending which dataset and
which scale. The direction holds on everything measured here. The magnitude is a
property of the data chosen and supports no quantitative claim in either
direction - ours included.

**And the parameter the whole formula rests on is not a measured quantity.**
"Superiority" - how much better the best sequence is than the average - is fixed
by *choosing what scale to call fitness*. The same Omicron data gives 1.159,
1.454 or 4.486. The same antibody data gives 1.481, 28.696 or 157.746. The
predicted threshold moves by a factor of 28 with it. Convert the data to ranks
and the parameter is exactly 2 for every landscape ever measured - three
unrelated proteins, three genome lengths, one value - which means it is
measuring the arithmetic, not the biology.

### 4. Has anyone measured the advantage of a new function?

This is the number that decides everything: if a cell gets a new working part,
how much better does it do than its siblings that did not? If "measurably
better", selection can see each step. If "no difference", the step is invisible
and has to be found blind - and `u` is the count of invisible steps.

We froze the rules, the queries, the sources and a prediction before searching:
**F3, that the advantage is measured constantly for antibiotic resistance and
gene loss, but never for a function an ancestor did not have.**

**The prediction was wrong, and the claim carried in this repository is
retracted.** It has been measured. The long-term E. coli experiment produced a
strain that could grow on citrate aerobically, which its ancestor could not, and
the advantage was measured by direct competition against matched citrate-minus
strains with 95 per cent confidence limits from six replicates.

**And the measured value cuts for this project.** In their words, the mutation
that produced the new function "would be highly deleterious to fitness if it
evolved in a genetic background without the gltA1 mutation. In contrast, the
citT mutation is neutral or possibly slightly beneficial to fitness when the
gltA1 mutation is present." The advantage of the arrival step itself was
measured, and it is **zero at best**, and negative without a prior enabling
mutation. That is a measured value for exactly the step the model needs, and it
is the value your argument assumes.

**The other finding points the other way.** A 2026 study competed 64 random
sequences - no ancestral gene at all - in E. coli and reported selection
coefficients averaging 0.05 to 0.21 for the consistent positives, which is the
same range as ordinary beneficial mutations in the long-term experiment. If that
holds, something with no history can be visible to selection immediately.

Two measurements, pointing opposite ways, is not a distribution. There is no
general value for the advantage of a new function, in either direction.

**The search broke its own rules and that is in the record**: 502 records
examined against a declared cap of 400, two of four declared sources
contributing nothing, and a first pass sorted by citation count that wrecked
relevance and had to be re-run. Both findings came from inside the cap, so the
overrun did not go looking for more.

One of those two dead sources was not a failure and should not be read as one.
OpenAlex throttles anonymous clients; getting through wants a contact email
address, and the only one available is yours. It was not sent, and it will not
be sent by default. Eight queries is the right price for that, and if that
source matters for a later question it is your call to make, not mine.

## Where the argument is strong, and where it is weak

**Strong.**
- `u` - how many interfaces must be found with nothing testable along the way -
  is unmeasured and has never been measured in any system. The cost model
  reduces to it, and part size cancels out entirely.
- Recombination cannot measure it, and this is provable rather than arguable:
  every junction in all 6,561 chimeras joins blocks already present in the
  parents.
- The arrival step in the one system where it was measured carried **no
  advantage**, and a cost without a prior enabling mutation.
- The copying-error collapse arrives earlier on all three real landscapes than
  the standard formula allows - by somewhere between 1.2-fold and 23-fold, with
  no overlap between the measured range and the textbook's.
- The "superiority" parameter in that formula is a unit convention, not a
  measurement, so any genome-length limit quoted from it inherits a factor of 28
  of pure convention.

**Weak.**
- At level 1, real machines do **not** demand more specific partners than chance
  when you shuffle the labels and keep the geometry.
- The copying-error collapse is real and sharp on a real landscape, contradicting
  our own pre-registered expectation that it was an artifact.
- A collapse in the best sequence's share is not a loss of function: on all
  three measured landscapes the population keeps most of its working copies past
  the mutation rate at which the best sequence is lost - by 2.9 to 22.8-fold
  where both points exist, and without ever losing half its function at all on
  two of the nine scales.
- Sequences with no ancestral history at all have been measured carrying
  selection coefficients in the same range as ordinary beneficial mutations.
- The flat claim that the advantage of a new function has never been measured
  was wrong.

**Unsettled, and worth saying plainly.** Nothing here settles the question you
are actually asking. Removing an argument *for* a conclusion is not an argument
*against* it, and that applies in both directions. The strongest honest summary
is: the central quantity is missing, the standard instruments cannot supply it,
and the one measurement of the arrival step that exists reads zero. That is a
real gap in what is claimed. It is not a demonstration of impossibility, and
this repository should not present it as one.
