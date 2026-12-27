""" groupsize.py - what g is, and which experiments can actually measure it.

WHAT g IS, IN PLAIN ENGLISH. How much of the machine do you have to build before
it does anything that survival can notice?

That is the whole definition. The reason it decides everything is one sentence:
SELECTION CAN ONLY KEEP WHAT IT CAN SEE. A part that does not yet do anything is
invisible to selection - nothing preserves it, so it drifts away again. Any parts
that do not pay their own way therefore have to turn up TOGETHER, by chance, in
one go. g is the size of that "in one go".

  g = 1  Every part pays its own way. Add them one at a time; selection keeps
         each one as it arrives. The costs ADD, and addition is cheap: going from
         23 parts to 178 costs about 3 extra bits (scale.py).
  g = 6  Five parts do nothing at all; only the sixth makes the machine work. All
         six must arrive together by chance. The costs MULTIPLY: 6 x 19.9 = 119
         bits, which is the entire budget the history of life affords (weakest.py).

So g is not a detail. It is the difference between adding and multiplying, and
nothing else in this repository moves the answer nearly as far.

THERE ARE TWO g's, AND THIS IS THE RESULT OF THIS MODULE.

  g_now   How many parts the machine needs to work TODAY. You measure it by
          taking parts out and seeing when function stops.
  g_hist  How many parts had to arrive TOGETHER, historically, with nothing
          selectable in between. THIS is the one the arithmetic needs.

They are not the same number, and the gap between them is co-option: a part that
was already doing some other job was already paid for, and recruiting it costs
nothing like building it from scratch. If five of six parts were already busy
elsewhere, only one had to arrive de novo, and g_hist = 1 while g_now = 6.

THE DIRECTION OF THE BOUND IS THE BAD NEWS, AND IT LANDS ON AN EXPERIMENT THIS
REPOSITORY WAS RECOMMENDING. Co-option can only ever REDUCE how many parts must
arrive de novo at once, so g_hist <= g_now. Breaking the chain requires a FLOOR
under g_hist - a demonstration that it is large. Knockout and omission
experiments deliver a CEILING on a quantity that needs a floor.

  THEREFORE KNOCKOUTS AND OMISSION EXPERIMENTS CANNOT BREAK THE CHAIN. Not
  because they are badly done, but because they answer the adjacent question. A
  car with a wheel removed does not drive, and that tells you nothing about
  whether cars were built one part at a time.

This corrects a recommendation made in this project on 2026-12-27, before the
two g's were separated: stacked ribosomal-protein deletions, 30S reconstitution
omissions and the flagellar-motor hub test were put forward as the way to
measure g. They measure g_now. They are still worth having - a ceiling is a real
result and TRACKING.md keeps them - but they cannot settle the question, and
saying they could was wrong.

THE ONE ROUTE BY WHICH g_hist COULD EXCEED g_now is scaffolding that was later
discarded: an ancestral machine needing parts the modern one does not. That is a
real possibility and it is also unmeasured, so it is recorded here rather than
used.

WHAT CAN ACTUALLY MEASURE g_hist, ranked by whether it could break the chain even
in principle. This is the useful output of the module:

  1. A MEASURED FITNESS VALLEY. Take a function needing d specific changes, build
     every intermediate, and measure them. If the intermediates are measured
     neutral or deleterious on every ordering, that is a genuine FLOOR under
     g_hist for that step - the only route here that gives a floor. Its own limit
     is reach: you can only measure a valley you can build, so only small d.
  2. ANCESTRAL RESURRECTION. Infer the ancestral sequences, synthesise them, test
     whether a simpler ancestor worked. Bears on g_hist directly. Cuts both ways,
     and reconstruction error is a live confound in both directions.
  3. KNOCKOUTS AND OMISSIONS. Ceiling on g_now only. Cannot break the chain.

Run: python3 -m bitrate.groupsize
"""

import sys

from bitrate import scale
from bitrate import weakest

# The two quantities, kept apart by name so they cannot be conflated again.
G_NOW = 'parts the machine needs to function today'
G_HIST = 'parts that had to arrive together with nothing selectable in between'
THE_ARITHMETIC_NEEDS = G_HIST

# Which direction each kind of evidence bounds g_hist in.
FLOOR = 'floor'      # could break the chain
CEILING = 'ceiling'  # cannot break the chain, whatever it returns
EITHER = 'either'    # informative, direction depends on the result

# route, measures, bound it supplies, reach limit
ROUTES = (
    ('measured fitness valley', G_HIST, FLOOR,
     'only valleys shallow enough that every intermediate can be built and assayed'),
    ('ancestral resurrection', G_HIST, EITHER,
     'reconstruction error is a confound in both directions'),
    ('knockout and omission', G_NOW, CEILING,
     'answers the adjacent question; a ceiling on a quantity that needs a floor'),
)

# Experiments this project recommended before the two g's were separated.
MISRECOMMENDED = ('stacked ribosomal-protein deletions',
                  '30S reconstitution omission experiments',
                  'flagellar-motor hub test')
MISRECOMMENDED_MEASURE = G_NOW
CORRECTION_DATE = '2026-12-27'

# The only way g_hist could exceed g_now. Unmeasured, so recorded rather than used.
SCAFFOLDING_EXCEPTION = ('an ancestral machine requiring parts the modern one does not, '
                         'later discarded')
SCAFFOLDING_IS_MEASURED = False


def plain_definition():
    """ :return: g in one sentence, for a reader who is not a biologist. """
    return ('g is how much of the machine you have to build before it does anything '
            'that survival can notice.')


def why_it_decides_everything():
    """ :return: The one-sentence reason, and the two regimes it produces. """
    return ('selection can only keep what it can see, so parts that do not yet do '
            'anything must arrive together by chance',
            'g = 1: the costs add, and addition is cheap',
            'g > 1: the costs multiply, and multiplication exhausts the budget fast')


def the_two_quantities():
    """ :return: ((name, what it is, how it is measured), ...) """
    return ((G_NOW, 'what the finished machine requires', 'take parts out and see when it stops'),
            (G_HIST, 'what had to arrive at once', 'no routine assay; see ROUTES'))


def co_option_lowers_the_requirement():
    """ :return: True - a part already doing another job was already paid for.

    The direction matters more than the mechanism: whatever co-option does, it
    cannot INCREASE how many parts must arrive from scratch simultaneously.
    """
    return True


def knockouts_bound_the_wrong_side():
    """ :return: (True, why) - the result of this module, stated so it can be tested.

    g_hist <= g_now under co-option, and breaking the chain needs a floor under
    g_hist. A ceiling cannot supply a floor, whatever number it returns.
    """
    return True, ('knockouts measure g_now, co-option puts g_hist at or below it, and '
                  'the argument needs a floor under g_hist rather than a ceiling')


def what_this_corrects():
    """ :return: (date, experiments, what they actually measure, verdict).

    Kept in code rather than only in git history, because the recommendation went
    out in plain English and the correction has to travel with it.
    """
    return (CORRECTION_DATE, MISRECOMMENDED, MISRECOMMENDED_MEASURE,
            'still worth having as a ceiling; cannot settle the question')


def routes_that_could_break_the_chain():
    """ :return: The routes supplying a floor under g_hist. """
    return tuple(row for row in ROUTES if row[2] == FLOOR)


def routes_that_cannot():
    """ :return: The routes that answer the adjacent question, whatever they return. """
    return tuple(row for row in ROUTES if row[2] == CEILING)


def breaking_group(cells=None):
    """ :return: ((bits_per_fit, g), ...) - the g at which the budget is exhausted.

    Delegated to weakest.py so there is one definition of the threshold. Restated
    here because this is the module about g, and a reader who starts here should
    not have to assemble the number from two places.
    """
    return weakest.group_size_range(cells=cells)


def the_question_is_still_open():
    """ :return: True while no measured value of g_hist is recorded here.

    Flips when a floor is read at source. Until then this module describes what
    would answer the question and does not answer it.
    """
    return not MEASURED_FLOORS


def what_this_does_not_touch():
    """ :return: Scope limits for the module most likely to be overread. """
    return ('No measured value of g_hist is recorded here. This module says which '
            'experiments could supply one and which cannot; it supplies none.',
            'g is defined per machine. There is no reason one value of g should hold '
            'across machines, and nothing here assumes one does.',
            f'The scaffolding exception - {SCAFFOLDING_EXCEPTION} - would let g_hist '
            'exceed g_now. It is unmeasured, so it is recorded and not used.',
            'All of this is level 1 of the six in TRACKING.md: one machine, one part '
            'at a time. Levels 2 to 6 have no counted cost for any step.')


# Measured floors under g_hist, read at source. Empty until a quote is verified
# in the primary document by this session, not by a search summary.
MEASURED_FLOORS = ()


def _print_definition(out):
    """ Prints what g is and why it matters. """
    out.write(f'g: {plain_definition()}\n\n')
    for line in why_it_decides_everything():
        out.write(f'  {line}\n')
    out.write('\nThe two quantities:\n')
    for name, what, how in the_two_quantities():
        out.write(f'  {name}\n      is:  {what}\n      by:  {how}\n')
    out.write(f'\nThe arithmetic needs: {THE_ARITHMETIC_NEEDS}\n')


def _print_routes(out):
    """ Prints each route and the direction of the bound it supplies. """
    out.write('\nRoutes to g, and whether they could break the chain:\n')
    for route, measures, bound, limit in ROUTES:
        verdict = {FLOOR: 'a floor -> CAN break the chain',
                   CEILING: 'a ceiling -> CANNOT break the chain',
                   EITHER: 'either bound -> informative, direction depends on the result'}[bound]
        out.write(f'  {route}\n      measures: {measures}\n')
        out.write(f'      supplies: {verdict}\n      limit:    {limit}\n')
    ok, why = knockouts_bound_the_wrong_side()
    out.write(f'\nKnockouts bound the wrong side: {ok}\n  {why}\n')


def _print_correction(out):
    """ Prints the recommendation this module corrects. """
    date, experiments, measures, verdict = what_this_corrects()
    out.write(f'\nCorrects a recommendation of {date}:\n')
    for name in experiments:
        out.write(f'  {name}\n')
    out.write(f'  These measure: {measures}\n  Verdict: {verdict}\n')


def main():
    """ Prints the definition, the two g's, the routes, and the correction. """
    out = sys.stdout
    _print_definition(out)
    _print_routes(out)
    _print_correction(out)
    out.write('\nWhere the budget runs out, over '
              f'{scale.FITS[1][1]} fits:\n')
    for bits, group in breaking_group():
        out.write(f'  {bits:>5.1f} bits per fit -> {group} fits required at once\n')
    out.write(f'\nMeasured floors under g_hist: {len(MEASURED_FLOORS)}\n')
    out.write(f'Question still open: {the_question_is_still_open()}\n')
    out.write('\nScope:\n')
    for line in what_this_does_not_touch():
        out.write(f'  - {line}\n')


if __name__ == '__main__':
    main()
