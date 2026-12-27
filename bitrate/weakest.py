""" weakest.py - the chain argument, in the one form that survives a critic.

THE PROMPT (user, 2026-12-27). "Couldn't we add up everything that is needed to
build a human and just run the math on how long it would take? I guess that
would assume a lot, but if any tiny part of that chain exhausts the limits of
the time we have, then the whole molecules-to-man evolution theory no longer
matches the data, right?"

The second sentence is sound. The first one is a trap. They are not the same
argument and only one of them survives contact with someone who wants it to
fail, so this module keeps them apart and runs only the one that survives.

THE PRODUCT FORM - adding it all up - FAILS FOR THREE REASONS, and all three
counters are already sitting in this repository rather than in anyone's opinion:

  1. INDEPENDENCE. A product assumes each step's probability is unconditioned by
     the steps before it. waiting.py holds a worked example of what conditioning
     does: Durrett and Schmidt's square root exists because the first mutation is
     not sitting in one individual waiting for the second - there are of order
     1/sqrt(u2) carriers by then. They name multiplication as the error in print
     ("Behe's naive calculations, which assume that the two mutations must occur
     almost simultaneously"). A product-of-improbabilities for a human would make
     that same error about 20,000 times over.

  2. NO TARGET. A product needs its target fixed in advance. Evolution fixes
     none, so the measure has to run over every viable outcome, not over this
     one. waiting.py holds the cleanest statement of the objection: Evelyn
     Adams's two New Jersey lottery wins were quoted at 17.1 trillion to one, and
     the chance that SOMEBODY wins twice in a year is about 1 in 200.

  3. NO PARTS LIST. Nobody has a complete functional dependency graph for a
     human. scale.py's 178 fits for the smallest known bacterium is itself a
     floor from one screen cut at 80% accuracy with membrane proteins omitted.

THE SERIAL FORM - the weakest link - IS IMMUNE TO ALL THREE. Find ONE step whose
own cost exceeds the whole budget. No product, so no independence assumption. No
target over the organism, because the step has to happen on any route to it. No
parts list, because one part is enough. This is the user's second sentence, and
it is the strongest available form of the argument. It is also falsifiable in one
direction only, which is the right shape: it cannot be confirmed by accumulating
small results, and it can be settled by a single measurement.

WHAT THE SCAN FINDS, AND IT GOES AGAINST THE ARGUMENT THIS REPOSITORY IS TESTING.
No measured step comes within 79 bits of the budget. The largest figure anyone
has ever counted in a pool of random sequences is about 42 bits, against a
corrected budget near 121. The chain does not break at any step that has been
measured, and saying otherwise would require numbers this repository does not
have.

WHERE EXCEEDANCE DOES APPEAR, it appears in exactly two places and neither is a
measurement:
  - when a GROUP SIZE above one is assumed - g fits required before anything is
    useful (scale.py); and
  - when a tolerance measured at some positions is RAISED TO FULL LENGTH
    (scaling.py's EXTRAPOLATED rows, Axe's 256 bits among them).

THREE ROUTES, ONE UNKNOWN. That is the finding worth having. scale.py arrives at
g, the fits that must appear together. waiting.py arrives at k, the mutations
that must appear before there is anything to select. levels.py arrives at the
absence of any assay for a system of coordinated parts. Three independent routes
through this repository converge on one quantity, and nobody has measured it.
The honest statement of the whole project is therefore not "the math rules it
out" - it is "the math reduces the question to one unmeasured number, and the
experiment that would measure it has not been run."

Run: python3 -m bitrate.weakest
"""

import sys

from bitrate import scale
from bitrate import scaling
from bitrate import threshold
from bitrate import trials
from bitrate import waiting

# The forms of the argument, and why only one of them is run here.
PRODUCT_FORM = 'multiply the improbability of every part needed'
SERIAL_FORM = 'find one part whose own cost exceeds the whole budget'
FORM_USED = SERIAL_FORM

PRODUCT_OBJECTIONS = (
    ('independence',
     'a product assumes each step is unconditioned by the ones before; '
     'waiting.py holds the published counter-example'),
    ('no target',
     'a product needs a target fixed in advance, and evolution fixes none; '
     'the lottery case is 17.1 trillion to one quoted against about 1 in 200 actual'),
    ('no parts list',
     'no complete functional dependency graph for a human exists, and the 178 fits '
     'for the smallest known bacterium is a floor from one screen'),
)

SERIAL_IMMUNITIES = (
    ('independence', 'one step is not a product, so nothing is assumed about conditioning'),
    ('no target', 'the step has to occur on any route, so no organism-wide target is specified'),
    ('no parts list', 'one measured part is sufficient; the rest of the list is not needed'),
)

# A step enters the scan only if its cost was COUNTED in a pool of random sequences.
# Everything else is in scaling.py and deliberately stays out of the verdict.
ADMITTED_KINDS = scaling.DIRECT


def budget_bits(cells=None):
    """ :return: log2 of the distinct variants ever available, corrected for mutation rate.

    threshold.jump_limit counts CELLS, and most cells are genetically identical to
    their parent. trials.py's correction converts that to distinct variants using
    Drake's measured per-genome rate, read at source and re-extracted independently.
    The correction is negative whenever that rate is below one, which it is.
    """
    cells = threshold.CELLS_EVER[0] if cells is None else cells
    return threshold.jump_limit(cells) + trials.correction_bits(trials.DRAKE_MU)


def admitted_steps():
    """ :return: ((name, bits, note), ...) for every step whose rarity was counted. """
    return tuple((name, row[0], row[2]) for name, row in sorted(scaling.TARGETS.items())
                 if row[1] in ADMITTED_KINDS)


def scan(cells=None):
    """ :return: ((name, bits, margin), ...) cheapest margin first.

    The margin is budget minus cost. A negative margin is a broken link: a single
    step that the whole history of life could not have searched blind.
    """
    budget = budget_bits(cells)
    rows = tuple((name, bits, budget - bits) for name, bits, _ in admitted_steps())
    return tuple(sorted(rows, key=lambda row: row[2]))


def the_chain_breaks_at(cells=None):
    """ :return: The measured steps whose own cost exceeds the budget.

    Empty, and that is the result. Reported this way so that the day a step is
    counted above the budget, this function stops returning nothing and the
    argument is made by the data rather than by anybody's framing.
    """
    return tuple(row for row in scan(cells) if row[2] < 0)


def narrowest_margin(cells=None):
    """ :return: (name, bits, margin) of the measured step that comes closest. """
    return scan(cells)[0]


def the_product_form_is_not_used():
    """ :return: True while this module refuses to multiply improbabilities.

    Asserted as a test rather than left as an intention, because the product form
    is the single most common way this argument is made and the single most
    common reason it is dismissed.
    """
    return FORM_USED == SERIAL_FORM


def group_size_that_would_break_it(fits=None, bits_per_fit=None, cells=None):
    """ :return: The smallest number of simultaneous fits that exceeds the budget.

    The serial form with g > 1. If g fits must appear before anything is
    selectable, the step costs g * bits_per_fit, and this is the g at which that
    step alone breaks the chain. Nobody has measured g; this says what it would
    have to be.
    """
    fits = scale.FITS[1][1] if fits is None else fits
    bits_per_fit = scale.BITS_PER_FIT[0] if bits_per_fit is None else bits_per_fit
    budget = budget_bits(cells)
    return next((g for g in range(1, fits + 1)
                 if scale.cost_bits(fits, bits_per_fit, g) > budget), None)


def group_size_range(fits=None, cells=None):
    """ :return: ((bits_per_fit, g), ...) - the breaking group size at each measured cost.

    THE SHARPEST NUMBER IN THIS MODULE, and the real answer to the prompt. The
    question was whether a human has to be added up. It does not. At the CHEAPEST
    per-fit cost binderdensity.py measured, a mere handful of fits required
    simultaneously exhausts every trial the history of life affords - out of the
    178 that one small bacterium needs. Adding up a human is unnecessary because
    the budget is gone long before a bacterium is finished.

    What this is NOT: a demonstration that any such group exists. g is unmeasured
    (three_routes_to_one_unknown). This states the size at which the argument
    would be over, not that the argument is over.
    """
    fits = scale.FITS[1][1] if fits is None else fits
    return tuple((bits, group_size_that_would_break_it(fits, bits, cells))
                 for bits in scale.BITS_PER_FIT)


def three_routes_to_one_unknown():
    """ :return: ((module, symbol, what it is), ...) - the convergence, named.

    Recorded because it is the most defensible thing the repository has found and
    it was not designed in. Three lines of work started from different sources and
    ended at the same missing measurement.
    """
    return (('scale.py', 'g', 'fits that must appear together before anything is useful'),
            ('waiting.py', 'k', 'mutations needed before there is anything to select'),
            ('levels.py', 'no assay', 'no experiment exists for a system of coordinated parts'))


def the_answer_to_the_prompt(cells=None):
    """ :return: A one-line verdict on whether any measured step exhausts the budget.

    The user's logic is accepted and the data does not currently support the
    conclusion. Both halves are in the sentence on purpose.
    """
    broken = the_chain_breaks_at(cells)
    if broken:
        return f'the chain breaks at {len(broken)} measured step(s): {broken[0][0]}'
    name, bits, margin = narrowest_margin(cells)
    return (f'no measured step breaks the chain; the closest is {name} at {bits:.1f} bits, '
            f'still {margin:.1f} bits inside the budget')


def what_would_break_it(cells=None):
    """ :return: ((what, threshold), ...) - the measurements that would flip the verdict.

    Written as thresholds rather than hopes. Each one is a number some experiment
    could return, and if it did, the verdict above changes without anything here
    being rewritten.
    """
    budget = budget_bits(cells)
    group = group_size_that_would_break_it(cells=cells)
    return ((f'one function counted in a random pool at more than {budget:.0f} bits',
             'no counted figure is above about 42 bits, and the largest buildable '
             'library reaches only about 50, so this cannot be measured directly'),
            (f'a demonstration that {group} or more fits must appear together',
             'this is g, and it is unmeasured; the omission experiments that would '
             'bear on it are listed in TRACKING.md and have not been run'),
            ('a per-genome mutation rate far below Drake\'s 0.0033',
             'the correction is log2 of that rate, so a hundredfold lower rate '
             'moves the budget by under 7 bits - this route is nearly exhausted'))


def what_this_does_not_touch():
    """ :return: The scope limits, stated in the module that is most tempting to overread. """
    return ('This scans ONE part at a time, which is level 1 of the six in TRACKING.md. '
            'Levels 2 to 6 - parts per cell, differentiated cells, organs, dependencies '
            'between them, signalling - are not scanned, because no step at those levels '
            'has a counted cost to scan. Their absence from the table is an absence of '
            'measurement and must never be read as a low value.',
            'The budget is deliberately generous: every variant that ever existed is '
            'granted one independent try at the same target, with no cost for the tries '
            'that were spent on something else.',
            'A margin is not a route. A step inside the budget is searchable in '
            'principle; whether any population actually took that route is a different '
            'question, and paths.py rather than this module.')


def _print_forms(out):
    """ Prints why one form of the argument is run and the other is not. """
    out.write(f'Form used: {FORM_USED}\n')
    out.write(f'Form refused: {PRODUCT_FORM}\n\n')
    out.write('Why the product form is refused:\n')
    for name, why in PRODUCT_OBJECTIONS:
        out.write(f'  {name:<16} {why}\n')
    out.write('\nWhy the serial form survives each one:\n')
    for name, why in SERIAL_IMMUNITIES:
        out.write(f'  {name:<16} {why}\n')


def _print_scan(out, cells):
    """ Prints every counted step against the budget. """
    out.write(f'\nBudget: {budget_bits(cells):.1f} bits '
              f'(log2 of {cells:.0e} cells, corrected by log2 of Drake\'s {trials.DRAKE_MU})\n\n')
    out.write(f'{"counted step":<38}{"bits":>8}{"margin":>10}\n')
    for name, bits, margin in scan(cells):
        out.write(f'{name:<38}{bits:>8.1f}{margin:>10.1f}\n')
    out.write(f'\nBroken links: {len(the_chain_breaks_at(cells))}\n')
    out.write(f'{the_answer_to_the_prompt(cells)}\n')


def _print_unknown(out, cells):
    """ Prints the convergence and what would settle it. """
    fits = scale.FITS[1][1]
    out.write(f'\nHow much simultaneity the budget affords, over {fits} fits:\n')
    out.write(f'{"bits per fit":>14}{"fits required at once to break the chain":>44}\n')
    for bits, group in group_size_range(cells=cells):
        out.write(f'{bits:>14.1f}{group:>44}\n')
    out.write('  Whether any such group exists is NOT established here. g is unmeasured.\n')
    out.write('\nThree routes, one unknown:\n')
    for module, symbol, what in three_routes_to_one_unknown():
        out.write(f'  {module:<12} {symbol:<10} {what}\n')
    out.write('\nWhat would break the chain:\n')
    for what, why in what_would_break_it(cells):
        out.write(f'  {what}\n      {why}\n')


def main():
    """ Prints the two forms, the scan, and the one unmeasured number. """
    out = sys.stdout
    cells = threshold.CELLS_EVER[0]
    _print_forms(out)
    _print_scan(out, cells)
    _print_unknown(out, cells)
    out.write('\nScope:\n')
    for line in what_this_does_not_touch():
        out.write(f'  - {line}\n')
    if waiting.answer_lives_in_k() and waiting.k_is_unmeasured_for_a_machine()[0]:
        out.write('\nwaiting.py reaches the same place from the mutation side: the answer '
                  'lives in k,\nand k is unmeasured for a machine.\n')


if __name__ == '__main__':
    main()
