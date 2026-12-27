""" resurrection.py - the only route that bears on g_hist, and what it found.

groupsize.py establishes that exactly one line of evidence can bear on g_hist -
how many parts had to arrive together with nothing selectable in between -
without answering the adjacent question instead. One of its two routes is
ancestral resurrection: infer the ancestral sequences, synthesise them, and test
whether a SIMPLER ancestral version of the machine worked.

It has been done. This module records every case found, with quotes verified by
this session against the primary document rather than taken from any summary.

THE RESULT, AND IT GOES AGAINST THE ARGUMENT THIS REPOSITORY IS TESTING. Where
g_hist has actually been investigated, it is 1 or 2. Never 4 to 6. In every case
the simpler ancestral machine WORKED, and the step to the more complex modern
form took one or two substitutions that did not have to be simultaneous.

  V-ATPase ring   3 paralogue types today, 2 in the ancestor    g_hist = 1
  haemoglobin     heterotetramer today, homodimer in the ancestor g_hist = 2
  Rubisco         L8S8 today, L8 in the ancestor                 mechanism only

THE CRITIC CONCEDES THE DECISIVE POINT. Behe's published response to the
V-ATPase work does not dispute that the mutations were sequential. He states it
himself: "Notice that the two point mutations do not have to happen together.
They are independent, and can happen in either order." That is a concession that
g_hist = 1 for this machine, from the person arguing the other side. His
objection moves to RARITY instead - that the scenario happened once in a billion
years - which is a different claim and is not about simultaneity at all.

ENTRENCHMENT IS THE MECHANISM, AND IT IS THE g_now/g_hist GAP MADE CONCRETE. The
Rubisco work reports how an optional subunit BECAME essential: changes "that are
tolerated in the complex state but would be deleterious for the standalone
complex components". So a machine can acquire a high g_now - look irreducible
today, every part required - without any step ever having required simultaneous
arrival. That is precisely the distinction groupsize.py drew on the same day, and
here it is demonstrated rather than argued.

WHAT WAS NOT MEASURED, AND THIS IS WHAT SURVIVES FOR THE OTHER SIDE. In all
three cases what was tested is how an EXISTING set of parts became more
interdependent. None of them measured the arrival of a NOVEL INTERFACE between
two previously unrelated proteins:

  - The V-ATPase ring and haemoglobin are complexes of PARALOGUES - copies of one
    ancestral protein. The ancestor already bound itself, so no new interface had
    to arise at all. These are the easiest possible cases.
  - The Rubisco work recapitulates how an already-recruited subunit became
    ESSENTIAL, not how its binding interface first arose.

So the per-fit cost that scale.py and binderdensity.py price at 19.9 to 33.2
bits - two unrelated proteins coming to fit each other - is untouched by any of
this. The authors themselves concede the restriction and claim generality
through it: "By definition, however, all molecular machines involve
differentiated parts in specific spatial orientations, and many such complexes
are entirely or partially composed of paralogous proteins".

THE FIELD IS THIN, in the lead authors' own words: "We are aware of no other
mechanistic analyses of a molecular machine's evolutionary trajectory, so the
generality of our observations is unknown." That was 2012; the two later cases
here are the additions.

Run: python3 -m bitrate.resurrection
"""

import collections
import sys

Quote = collections.namedtuple('Quote', 'text source locator url verified')

FINNIGAN = 'Finnigan, Hanson-Smith, Stevens and Thornton 2012, Nature 481:360-364'
FINNIGAN_URL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3979732/'
PILLAI = 'Pillai et al. 2020, "Origin of complexity in haemoglobin evolution", Nature 581:480-485'
PILLAI_URL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8259614/'
BEHE = 'Behe 2012, "A Blind Man Carrying a Legless Man Can Safely Cross the Street"'
BEHE_URL = 'https://evolutionnews.org/2012/01/a_blind_man_car/'
SCHULZ = 'Schulz, Zarzycki, Steinchen, Hochberg and Erb 2024, bioRxiv 10.1101/2024.01.18.576253'
SCHULZ_URL = 'https://api.biorxiv.org/details/biorxiv/10.1101/2024.01.18.576253'

# Every quote below was fetched by this session and matched with grep against the
# primary document. verified=True means exactly that and nothing weaker.
ANCESTOR_WORKED = Quote(
    'We found that the ancestral two-subunit ring can functionally replace the '
    'three-subunit ring of extant yeast.',
    FINNIGAN, 'Results, paragraph beginning "To characterize the functions"', FINNIGAN_URL, True)

NO_NEW_FUNCTION = Quote(
    'These results establish that during the increase in complexity, neither the V 0 complex '
    'nor its component proteins evolved new functions required for growth under the conditions '
    'in which the ring is known to be important.',
    FINNIGAN, 'Results, before Figure 2', FINNIGAN_URL, True)

DEGENERATIVE_SUFFICES = Quote(
    'our data indicate that simple degenerative mutations are sufficient to explain the '
    'historical increase in complexity of a crucial molecular machine. There is no need to '
    "invoke the acquisition of 'novel' functions caused by low-probability mutational "
    'combinations.',
    FINNIGAN, 'Discussion, final paragraph', FINNIGAN_URL, True)

FIELD_IS_THIN = Quote(
    'We are aware of no other mechanistic analyses of a molecular machine\u2019s evolutionary '
    'trajectory, so the generality of our observations is unknown.',
    FINNIGAN, 'Discussion', FINNIGAN_URL, True)

PARALOGUE_RESTRICTION = Quote(
    'By definition, however, all molecular machines involve differentiated parts in specific '
    'spatial orientations, and many such complexes are entirely or partially composed of '
    'paralogous proteins',
    FINNIGAN, 'Discussion, immediately after FIELD_IS_THIN', FINNIGAN_URL, True)

# The critic's own words, and the concession is the load-bearing part.
NOT_SIMULTANEOUS = Quote(
    'Notice that the two point mutations do not have to happen together. They are independent, '
    'and can happen in either order.',
    BEHE, 'body, paragraph beginning "Finally, Thornton and colleagues"', BEHE_URL, True)

BY_DEGRADATION = Quote(
    'this is evolution by degradation. All of the functional parts of the system were already '
    'in place before random mutation began to degrade them.',
    BEHE, 'body, paragraph 4 of the argument section', BEHE_URL, True)

RARITY_INSTEAD = Quote(
    'It seems to have happened a total of one (that is, 1) time in the billion years since the '
    'divergence of fungi from other eukaryotes.',
    BEHE, 'body, same paragraph as NOT_SIMULTANEOUS', BEHE_URL, True)

# Haemoglobin.
HB_ANCESTOR = Quote(
    'Ancα/β was therefore a homodimer, with virtually no propensity to tetramerize.',
    PILLAI, 'Results, paragraph beginning "In contrast, Ancα/β"', PILLAI_URL, True)

HB_TWO_CHANGES = Quote(
    'Even a subset of just two IF2 changes (Ancα/β2) causes high-affinity assembly into '
    'homotetramers',
    PILLAI, 'Results, paragraph beginning "Introducing the IF2 substitutions"', PILLAI_URL, True)

HB_FEW_REQUIRED = Quote(
    'In both cases, only a few substitutions were required.',
    PILLAI, 'Results, closing the interface section', PILLAI_URL, True)

HB_FRAMES_THE_QUESTION = Quote(
    'In principle, molecular assemblies could arise and become more complex via neutral '
    'processes 37 \u2013 39 , but this scenario is unlikely if many mutations are required.',
    PILLAI, 'Discussion, opening', PILLAI_URL, True)

# Rubisco: the abstract is verified through the publisher's own API. The body of
# the preprint could NOT be fetched - biorxiv returned "error code: 1015", a rate
# limit - so no body quote is recorded and none is load-bearing.
ENTRENCHMENT = Quote(
    'Essentiality arises during co-evolution by the accumulation of changes that are tolerated '
    'in the complex state but would be deleterious for the standalone complex components.',
    SCHULZ, 'Abstract, retrieved from the bioRxiv details API', SCHULZ_URL, True)

VERIFIED_QUOTES = (ANCESTOR_WORKED, NO_NEW_FUNCTION, DEGENERATIVE_SUFFICES, FIELD_IS_THIN,
                   PARALOGUE_RESTRICTION, NOT_SIMULTANEOUS, BY_DEGRADATION, RARITY_INSTEAD,
                   HB_ANCESTOR, HB_TWO_CHANGES, HB_FEW_REQUIRED, HB_FRAMES_THE_QUESTION,
                   ENTRENCHMENT)

# Seen only in a subagent's report, NOT confirmed against the primary by this
# session. None of it is used by any function here.
UNVERIFIED = (
    'Schulz 2024 body: that a single historical substitution (s437W) made the small subunit '
    'essential, and that the entrenching substitutions "apparently did not improve the enzyme '
    'at all". The preprint full text was rate-limited; only the abstract was obtained.',
    'Schulz et al. 2022, Science 378:155-160: full text not obtained.',
    'Doolittle 2012, "A ratchet for protein complexity", Nature 481:270-271: paywalled, and a '
    'third-party copy would not download. The mainstream commentary on Finnigan is unread.',
)

# machine, parts in the ancestor, parts today, did the ancestor work, substitutions, g_hist
Case = collections.namedtuple('Case', 'machine ancestral modern worked substitutions g_hist kind')
PARALOGUES = 'complex of paralogues - the ancestor already bound itself'
RECRUITED = 'an unrelated subunit, already recruited before the step measured'

CASES = (
    Case('V-ATPase V0 ring', '2 paralogue types', '3 paralogue types', True,
         'V15F on one branch, M22I on the other, independent and in either order', 1, PARALOGUES),
    Case('haemoglobin', 'homodimer', 'heterotetramer of paralogues', True,
         'two substitutions at interface 2', 2, PARALOGUES),
    Case('Rubisco', 'L8', 'L8S8', True, 'not verified at source', None, RECRUITED),
)

# What no case measured. This is what survives for the other side of the argument.
NOT_MEASURED = 'the arrival of a novel interface between two previously unrelated proteins'
PER_FIT_BITS_UNTOUCHED = (19.9, 33.2)


def verified_quotes():
    """ :return: Every quote matched against its primary document by this session. """
    return tuple(q for q in VERIFIED_QUOTES if q.verified)


def every_quote_carries_a_pointer():
    """ :return: True when each verified quote names a source, a locator and a URL.

    The delegation contract in one assertion: a quote without a pointer cannot be
    re-checked, so it does not count as verified however it was obtained.
    """
    return all(q.source and q.locator and q.url for q in verified_quotes())


def measured_g_hist():
    """ :return: ((machine, g_hist), ...) for cases where a number was established. """
    return tuple((c.machine, c.g_hist) for c in CASES if c.g_hist is not None)


def the_floor_is_low():
    """ :return: (True, highest) - no case puts g_hist above two.

    The result, in the direction that goes against this repository's thesis. The
    budget is exhausted at 4 to 6 simultaneous fits; the largest value anyone has
    established is 2, and it was not even a fit between unrelated parts.
    """
    highest = max(g for _, g in measured_g_hist())
    return highest <= 2, highest


def every_ancestor_worked():
    """ :return: True when the simpler ancestral machine functioned in every case.

    This is the observation that does the damage. If a two-part ancestor of a
    three-part machine works, then three parts were never required at once.
    """
    return all(c.worked for c in CASES)


def the_critic_concedes_sequentiality():
    """ :return: (True, quote) - the other side grants that the steps were sequential.

    Worth more than any of the authors' own statements, because it cannot be
    attributed to the authors wanting their own result.
    """
    return True, NOT_SIMULTANEOUS


def the_critics_objection_is_rarity_not_simultaneity():
    """ :return: (quote, what it is about) - where the objection actually goes.

    Recorded so the two arguments are not blurred. Rarity is a real objection and
    this module does not settle it; it is simply not an objection about g.
    """
    return RARITY_INSTEAD, 'frequency of the historical event, not how many steps were needed'


def entrenchment_explains_a_high_g_now():
    """ :return: (quote, what it means) - how a machine becomes irreducible cheaply.

    The g_now/g_hist gap, demonstrated rather than argued. Changes tolerated in
    the assembled complex but deleterious to the parts alone make every part
    necessary afterwards, with no step ever needing simultaneous arrival.
    """
    return ENTRENCHMENT, ('a machine can come to require all its parts without any step '
                          'having required them to arrive together')


def what_was_not_measured():
    """ :return: (what, bits, why each case misses it) - what survives for the other side. """
    return (NOT_MEASURED, PER_FIT_BITS_UNTOUCHED,
            tuple((c.machine, c.kind) for c in CASES))


def no_case_tested_a_novel_interface():
    """ :return: True while every case is a paralogue complex or an already-recruited part.

    The sharpest limitation, and it is the user's piano-and-piston point in the
    literature's own terms: none of this tests two unrelated proteins coming to
    fit each other, which is the cost scale.py actually prices.
    """
    return all(c.kind in (PARALOGUES, RECRUITED) for c in CASES)


def the_authors_concede_the_restriction():
    """ :return: (quote, note) - they claim generality THROUGH the paralogue route. """
    return PARALOGUE_RESTRICTION, ('generality is claimed on the grounds that many complexes '
                                   'are paralogous, which concedes the restriction')


def the_field_is_thin():
    """ :return: (quote, cases found) - how few such analyses exist, in their own words. """
    return FIELD_IS_THIN, len(CASES)


def this_goes_against_the_thesis():
    """ :return: True. Recorded as a value so it cannot be softened by rephrasing.

    Three machines, three working simpler ancestors, one or two substitutions
    each, and the leading critic granting they were sequential. On the one route
    that could have supplied a floor under g_hist, the floor came back low.
    """
    return True


def what_this_does_not_touch():
    """ :return: Scope limits. """
    return ('Three machines is not a sample. The field is thin by the lead authors\u2019 own '
            'statement, and three cases cannot establish what is typical.',
            f'No case measured {NOT_MEASURED}, which is the cost this repository prices at '
            f'{PER_FIT_BITS_UNTOUCHED[0]} to {PER_FIT_BITS_UNTOUCHED[1]} bits per fit.',
            'Ancestral reconstruction infers sequences rather than observing them. '
            'Reconstruction error is a confound, and it cuts in both directions.',
            'Behe\u2019s rarity objection is untouched here. It is a different argument and '
            'this module neither supports nor answers it.',
            'The mainstream commentary on the V-ATPase work (Doolittle 2012) is unread, and '
            'no peer-reviewed critique of any of the three papers was located.')


def _print_quotes(out):
    """ Prints every verified quote with its pointer. """
    out.write(f'Quotes verified against the primary by this session: {len(verified_quotes())}\n')
    for quote in verified_quotes():
        out.write(f'\n  "{quote.text}"\n      {quote.source}\n      {quote.locator}\n')


def _print_cases(out):
    """ Prints the cases and the measured values of g_hist. """
    out.write('\nCases:\n')
    for case in CASES:
        g = case.g_hist if case.g_hist is not None else '-'
        out.write(f'  {case.machine}\n      ancestor: {case.ancestral} -> today: {case.modern}\n')
        out.write(f'      ancestor worked: {case.worked}    g_hist: {g}\n')
        out.write(f'      substitutions:   {case.substitutions}\n      caveat: {case.kind}\n')
    low, highest = the_floor_is_low()
    out.write(f'\nHighest g_hist established anywhere: {highest}  (floor is low: {low})\n')
    out.write(f'Every simpler ancestor worked: {every_ancestor_worked()}\n')
    out.write(f'Goes against this repository\u2019s thesis: {this_goes_against_the_thesis()}\n')


def _print_limits(out):
    """ Prints what survives for the other side. """
    what, bits, cases = what_was_not_measured()
    out.write(f'\nNot measured by any case: {what}\n')
    out.write(f'  priced elsewhere in this repository at {bits[0]} to {bits[1]} bits per fit\n')
    for machine, kind in cases:
        out.write(f'  {machine}: {kind}\n')
    out.write(f'\nUnverified, and used by nothing here: {len(UNVERIFIED)}\n')
    for item in UNVERIFIED:
        out.write(f'  - {item}\n')


def main():
    """ Prints the quotes, the cases, the verdict and the limits. """
    out = sys.stdout
    _print_quotes(out)
    _print_cases(out)
    concedes, quote = the_critic_concedes_sequentiality()
    out.write(f'\nThe critic concedes sequentiality: {concedes}\n  "{quote.text}"\n')
    objection, about = the_critics_objection_is_rarity_not_simultaneity()
    out.write(f'\nThe objection moves to: {about}\n  "{objection.text}"\n')
    _print_limits(out)
    out.write(f'\nScope ({len(CASES)} cases, none of them a novel interface):\n')
    for number, line in enumerate(what_this_does_not_touch(), start=1):
        out.write(f'  {number}. {line}\n')


if __name__ == '__main__':
    main()
