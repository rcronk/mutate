""" fct.py - Behe's own categories, read at source at last, and what they admit.

THE PAPER. Behe, "Experimental Evolution, Loss-of-Function Mutations, and 'The
First Rule of Adaptive Evolution'", Quarterly Review of Biology 85(4):419-445
(2010). Unobtainable through every route tried here - the Lehigh path his own
site names now redirects to a department page, discovery.org returns 403,
ResearchGate and Academia are gated. THE USER BOUGHT IT and supplied the PDF,
which was read in full. Every quotation below is from that text.

Until this point the repository represented his position only through
quotations Lenski makes of the later book. That was not good enough, and two
things it led to were wrong.

HIS DEFINITION, verbatim. "An FCT is a discrete but not necessarily contiguous
region of a gene that, by means of its nucleotide sequence, influences the
production, processing, or biological activity of a particular nucleic acid or
protein, or its specific binding to another molecule." His listed examples
include promoters, enhancers, insulators, Shine-Dalgarno sequences, tRNA genes,
miRNA genes, protein coding sequences, targeting signals, splice sites, and
codons specifying a binding or processing site.

HIS THREE CATEGORIES, verbatim on the two that matter:

  gain-of-FCT   "a mutation that produces a specific, new, functional coded
                element while adapting an organism to its environment. The
                construction by mutation of a new promoter, intron/exon splice
                site, or protein processing site are gain-of-FCT mutations.
                Also included in this category is the divergence by mutation of
                the activity of a previously duplicated coded element."

  modification  defined by a negative - it "does not lead to the loss or gain of
                a specific FCT"; expressly includes "the simple duplication of
                features, without divergence of activity, such as a gene or
                regulatory region, since this process does not by itself produce
                a new functional element", and "rearranging gene order, or
                changing the distance or orientation between two interacting
                elements".

HIS TALLY, verbatim, and this is the number the repository could not state
before: "leaving out those experiments with viruses in which specific genetic
elements were intentionally deleted and then restored by subsequent evolution,
only two gain-of-FCT events have been reported: the development of the ability
of a fucose regulatory protein to respond to d-arabinose (Lin and Wu 1984), and
the antibiotic gene capture by f1 (Sachs and Bull 2005)."

Note the exclusion. Cases where an element was deliberately deleted and then
restored by evolution are set aside. That is a defensible choice - they are
reversions toward a state the experimenter built - but it is a choice, and it
removes a class of observed restorations from the count.

FIRST CORRECTION, AND IT IS A CORRECTION TO THIS REPOSITORY. devolve.py used to
say Lenski was right that Behe's bar is one no observable event can satisfy, and
conceded the point. That was written while the paper was unobtainable and it is
wrong. Lenski's "poofs into existence" does not describe these definitions:
divergence after duplication, construction of a new promoter, and the gain of a
new binding site are all ordinary observable events, and Behe counts two
reported cases as having cleared the bar. A bar that two events clear is not
unsatisfiable.

What survives of the objection is narrower and is recorded as such: his scoring
of the citrate result follows from his own categories, because duplication
without divergence and rearrangement sit under modification-of-function by
definition. One may think that line is drawn in the wrong place. It is still a
drawn line.

SECOND, AND THIS CUTS THE OTHER WAY. Behe wrote the following about the citrate
result in 2010, BEFORE its mechanism was known: "If the phenotype is due to one
or more mutations that result in, for example, the addition of a novel genetic
regulatory element, gene-duplication with sequence divergence, or the gain of a
new binding site, then it will be a noteworthy gain-of-FCT mutation." He named
his own falsification conditions in advance. That is good practice and it should
be said plainly.

THIRD, AND IT IS THE SHARPEST RESULT HERE. By Behe's own 2010 definition, "the
construction by mutation of a new promoter" is a gain-of-FCT. Yona, Alm and Gore
2018 constructed working promoters from random 103-bp sequences - 4 of 40 active
with no mutation at all, 38 of 40 after single additive steps. That is a
gain-of-FCT under his own rule, measured, peer reviewed, and published eight
years after the rule was stated. It is not in his count because it did not exist
yet, and nothing in his definitions excludes it.

HIS OWN STATED STRENGTH OF CLAIM, which is weaker than how the rule travels in
the debate: "It is called a 'rule' in the sense of being a rule of thumb. It is
a heuristic, useful generalization, rather than a strict law; other
circumstances being equal, this is what is usually to be expected in adaptive
evolution."

WHY THE RATE ARGUMENT IS SOUND AS FAR AS IT GOES. His mechanism is simple and
this repository agrees with it: "the rate of appearance of loss-of-FCT mutations
is much greater than the rate of construction of new functional coded elements",
because a 1000-nucleotide gene offers numerous targets for breakage and few for
construction. That is an argument about relative target sizes, and tally.py's
systematic screens confirm the prediction it makes.

A CROSS-REFERENCE WORTH RECORDING. For the claim that most amino acid
substitutions reduce activity he cites Reidhaar-Olson and Sauer and Axe among
others - the same primary sources threshold.py already carries. The two
literatures are not independent of each other at that point.
"""

import collections


GAIN = 'gain-of-FCT'
LOSS = 'loss-of-FCT'
MODIFICATION = 'modification-of-function'
CATEGORIES = (GAIN, LOSS, MODIFICATION)

Admits = collections.namedtuple('Admits', 'event category quote')

# What his definitions expressly place where. Quotations from the 2010 paper.
PLACEMENTS = (
    Admits('construction of a new promoter', GAIN,
           '"The construction by mutation of a new promoter, intron/exon splice site, or '
           'protein processing site are gain-of-FCT mutations."'),
    Admits('divergence of a duplicated element', GAIN,
           '"Also included in this category is the divergence by mutation of the activity of '
           'a previously duplicated coded element."'),
    Admits('gain of a new binding site', GAIN,
           'named as a condition that would make the citrate result "a noteworthy gain-of-FCT '
           'mutation", written before its mechanism was known'),
    Admits('duplication without divergence', MODIFICATION,
           '"the simple duplication of features, without divergence of activity ... does not '
           'by itself produce a new functional element"'),
    Admits('rearranging gene order or spacing', MODIFICATION,
           '"rearranging gene order, or changing the distance or orientation between two '
           'interacting elements"'),
)

# His count, verbatim from the paper.
GAIN_EVENTS = (
    'a fucose regulatory protein responding to d-arabinose (Lin and Wu 1984)',
    'antibiotic gene capture by f1 (Sachs and Bull 2005)',
)
GAIN_COUNT = 2
EXCLUSION = ('experiments with viruses in which specific genetic elements were intentionally '
             'deleted and then restored by subsequent evolution')

RULE = 'Break or blunt any functional coded element whose loss would yield a net fitness gain.'
RULE_STRENGTH = ('"a rule of thumb ... a heuristic, useful generalization, rather than a strict '
                 'law; other circumstances being equal"')

# Published after the rule, and gain-of-FCT under the rule's own definition.
LATER_GAIN = ('Yona, Alm and Gore 2018: working promoters constructed from random 103-bp '
              'sequences, 4 of 40 active unmutated and 38 of 40 after single additive steps')

LaterCase = collections.namedtuple('LaterCase', 'case year clears_his_bar our_rung note')

# Cases published after 2010 that his own categories admit. Read at source here.
LATER_CASES = (
    LaterCase(
        'promoters built from random sequence (Yona 2018)', 2018, True, 'new part',
        'He lists "the construction by mutation of a new promoter" as gain-of-FCT. This is '
        'that, measured, and it clears our ladder too.'),
    LaterCase(
        'hisA specialised after amplification (Nasvall 2012)', 2012, True, 'redeploy',
        'He lists "the divergence by mutation of the activity of a previously duplicated '
        'coded element" as gain-of-FCT. This is exactly that. But OUR ladder scores it lower, '
        'because the activity preexisted weakly in the parent and the two enzymes run the '
        'same chemistry on different substrates. On this case our rule is STRICTER than his.'),
)


def placements(category=None):
    """What his definitions put in each category, with his words."""
    if category is None:
        return PLACEMENTS
    return tuple(p for p in PLACEMENTS if p.category == category)


def gain_count():
    """His own tally of gain-of-FCT events, and what it leaves out."""
    return GAIN_COUNT, EXCLUSION


def bar_is_satisfiable():
    """Against the 'poofs into existence' characterisation.

    Satisfiable on two independent grounds: his definitions admit ordinary
    observable events, and he records two reported cases that cleared it.
    """
    return len(placements(GAIN)) > 0 and GAIN_COUNT > 0


def stated_falsification_conditions():
    """Conditions he named in advance for the citrate result."""
    return tuple(p.event for p in placements(GAIN))


def yona_is_a_gain_under_his_own_rule():
    """Constructing a promoter is gain-of-FCT by his definition; Yona did it."""
    promoter = [p for p in placements(GAIN) if 'promoter' in p.event]
    return bool(promoter), LATER_GAIN


def later_cases():
    """Post-2010 cases his own categories admit, with how our ladder scores them."""
    return LATER_CASES


def cases_clearing_his_bar_after_the_rule():
    """How many, and how many of those our own stricter ladder also promotes."""
    clearing = [c for c in LATER_CASES if c.clears_his_bar]
    ours = [c for c in clearing if c.our_rung == 'new part']
    return len(clearing), len(ours)


def rate_argument():
    """His mechanism, which this repository accepts and tally.py confirms."""
    return ('breakage has far more targets than construction: a 1000-nucleotide gene can be '
            'broken at almost any position and constructed at almost none')


def main():
    """Print his categories, his count, and the three things reading it settled."""
    print('Behe 2010, QRB 85:419-445 - read at source from the copy the user bought')
    print()
    print(f'The rule: {RULE}')
    print(f'Stated strength: {RULE_STRENGTH}')
    print()
    for category in (GAIN, MODIFICATION):
        print(f'{category}:')
        for placed in placements(category):
            print(f'    {placed.event}')
    print()
    count, exclusion = gain_count()
    print(f'His tally of gain-of-FCT events: {count}')
    for event in GAIN_EVENTS:
        print(f'    {event}')
    print(f'  excluding: {exclusion}')
    print()
    print(f'Is the bar satisfiable? {bar_is_satisfiable()} - so "poofs into existence" is wrong')
    clears, case = yona_is_a_gain_under_his_own_rule()
    print(f'Clears his own bar, published after it: {clears}')
    print(f'    {case}')
    his, ours = cases_clearing_his_bar_after_the_rule()
    print(f'Post-2010 cases clearing HIS bar: {his}; also clearing OURS: {ours}')
    for later in later_cases():
        print(f'    {later.year}  {later.case}  -> our rung: {later.our_rung}')
    print()
    print(f'His rate argument, accepted here: {rate_argument()}')


if __name__ == '__main__':
    main()
