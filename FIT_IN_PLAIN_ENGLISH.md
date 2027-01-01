# How much of a part is decided by what it bolts onto?

> ## WITHDRAWN — 1 January 2027
>
> **Everything below is withdrawn.** The measure it describes was never tested
> on a case whose answer is known independently of it. That is not the same as
> saying it was tried and failed: no such case was ever constructed, so it was
> written up and shown to the user without the one check that could have
> refuted it.
>
> When a case was finally applied, it failed. A turbofan engine has thousands of
> parts that must fit precisely. On the model below, more parts and tighter fit
> make assembly *easier* — so a randomly printed part ought to find a place in
> one. It does not. The model says otherwise and is therefore wrong, whatever
> its arithmetic.
>
> **Two specific defects.** First, `f` is not what this document says it is. It
> is the split of a *working* protein's mutational intolerance into a folding
> share and a binding share — the partner-dependence of a part that already
> fits. It is not a measure of how rare a part that fits would be. Second, the
> rarity of a working part was set to a placeholder (100 bits) and cancels out
> of every number reported, so none of these figures was ever about findability.
>
> **What is not withdrawn.** The measured numbers are real properties of the
> data they came from; only the claim about what they mean is void. And the
> negative results here — that a single `f` does not exist, that "building
> separately is worse than together" is not robust — are not reversed by the
> withdrawal. Withdrawing a measure does not turn its negatives into positives.
>
> Kept rather than deleted so the withdrawal can be checked. See
> `bitrate/groundcase.py` for the rule, and TRACKING.md update 73.


A plain-language summary of updates 55–61. No code, no biology jargon.
Written 2026-12-29. The code behind it is `bitrate/modularity.py`,
`fitfraction.py`, `fitreplication.py`, `coupling.py` and `fverdict.py`.

## The question

Build a machine out of parts. How much of each part is decided by the part
itself, and how much is decided by **what it has to bolt onto?**

Call that second share **f**.

It matters because of a standard argument: don't search for a whole engine at
once, search for a piston, then a rod, then a crank, and keep each one when you
get it. That turns an impossible search into an easy one.

**But that argument quietly assumes the parts are generic** — that *a* piston is
what you need, rather than *the* piston that matches that bore, that rod
journal, that stroke. If the parts have to be specific to each other, the
information specifying the fit hasn't been eliminated. It's been **moved**.

So: if f is small, building parts separately is a huge shortcut. If f is large,
the shortcut mostly vanishes, because the matching still has to be paid for.

## What we did

We measured f in real protein parts, using experiments that test **every single
change to a part, twice over**: once for whether the part still works at all,
and once for whether it still joins its partner. Two separate measurements is
what lets you split the two causes apart.

Eleven part-and-partner pairs across four different proteins. We wrote the
inclusion rules down and **committed them before looking at any of the numbers**,
so the record shows the rules weren't chosen to produce an answer.

## What came back

**Between 7% and 33%. No sign of settling on one number.**

Worse: one pair was tested under twelve different conditions, and gave anything
from 7% to 26% **depending on the condition** — same part, same partner, same
method. So f is not purely a property of a pair of parts. It's partly a property
of how you measured.

We'd set a threshold in advance: if the spread across systems exceeded three
times, we'd conclude there is no single number. **The spread was 4.6 times.**

## The bigger problem

Every one of these experiments needs a part that **can exist on its own**, so
you can ask "does it still work?" separately from "does it still join?"

But the parts this whole argument is about are the ones that **cannot exist on
their own** — so tightly matched to their partner that they fall apart without
it. Those are exactly the parts the method cannot see.

We tried a second method designed to get around that. It needs a part with two
or more *different* partners — which a tightly matched part also doesn't have.
**Both methods are blind in the same spot.**

## What this means for the argument

**Not refuted.** The numbers are low, which on its face favours the other side.
But every one came from a part that can stand alone, because that's what the
measurement requires. Low numbers from the parts we *can* measure tell us
nothing about the parts we *can't* — and the argument is about the ones we
can't.

**Not confirmed either.** Nobody has shown f is high for tightly matched parts.
The reason to expect it is an *argument* — such a part has little of its own to
specify, so nearly all of it is about the partner. It's a decent argument. It is
not a measurement, and we're not dressing it up as one.

## What we did establish

**The shortcut from building parts separately shrinks as you add parts** — and
this holds no matter what f turns out to be, anywhere in the measured range.

| parts in a chain | advantage retained |
|---|---|
| 3 | 108%–148% — fully intact |
| 12 | 108% down to 28% |
| 24 | 61% down to 13% |

At three parts, building separately works fine at any f we measured. The
piston-rod-crank really can be built one piece at a time. By twenty-four parts
it has lost most of its value. **That conclusion doesn't require pinning f down,
which is why it's the part worth keeping.**

## What we did not establish

That building separately becomes actively **worse** than building everything at
once. That happens only when every part must match every other part, and never
for parts joined in a simple chain. An earlier write-up leaned on that case more
than it should have.

## Honest bottom line

We set out to replace an assumption with a number. We finished with a reason to
think **the number may not exist**, and with one result that doesn't need it.

That's a smaller conclusion than we wanted. It's the one the evidence supports.

## One thing worth knowing about how this went

Three times during this work, a number or a claim came out wrong and was caught
and corrected: a rank stated wrong in five places; a dataset dropped for a
reason the frozen rules didn't contain; and a new statistic that turned out to
manufacture 72% of its own value out of nothing. The third was caught by testing
the statistic against a null **before** reporting it.

Two of those three errors, uncorrected, would have favoured the position this
project is arguing *against*. One would have favoured it. The corrections aren't
running in one direction, and that's deliberate.
