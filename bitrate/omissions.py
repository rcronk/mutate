""" omissions.py - the ceiling route, and why its own primary data cannot be read.

groupsize.py establishes that knockout and omission experiments bound g_now, not
g_hist, and so cannot break the chain whatever they return. They are still worth
having, because a ceiling is a real result and this one came back LOW. Every
quote here was fetched and grep-matched against the primary by this session.

THE CEILING IS MUCH LOWER THAN THE IRREDUCIBLE FRAMING ASSUMES. Parts routinely
described as required turn out to be individually removable:

    30S ribosomal protein genes, individually deletable     6 of 21
    all ribosomal protein genes, individually deletable      22 of 54
    flagellar ATPase complex (FliHIJ)                        dispensable
    flagellar C-ring (FliG/FliM/FliN)                        bypassable

THE REAL FINDING IS A METHODOLOGICAL HAZARD, AND IT IS THE KIND OF THING THIS
PROJECT EXISTS TO CATCH. In vitro omission data systematically OVERSTATES
indispensability relative to living cells, and the literature says so in its own
words. Protein S15 is the sole primary binding protein of its assembly branch in
vitro, and deleting its gene gives a viable strain - "contrary to expectations
based on much in vitro data". Worse, the SAME protein gives opposite verdicts by
reconstitution route: omitting S9 from subunits rebuilt from purified components
gave particles "defective in functional tests", while omitting it from
core-particle reconstitutions gave particles "fully active in in vitro protein
synthesis". Any argument that counts parts as individually indispensable has to
survive both sentences.

AND THE FOUNDATIONAL DATA COULD NOT BE READ AT ALL. The per-protein
omission-versus-activity tables that the whole 30S assembly map rests on are in
Held et al. 1974, Mizushima and Nomura 1970, and Buck and Cooperman 1990/1991.
Every one was gated: HTTP 403, HTTP 503, a JavaScript proof-of-work download
challenge, and a paywall respectively. No gate was circumvented. So the numbers
everyone cites are, here, unread - and everything above is a later paper's
characterisation of them. That is recorded as a gap, not filled from memory.

A DEFINITION THAT MATTERS. "Essential" in the systematic screens means required
for colony formation under the stated conditions, NOT zero ribosome activity.
The paper says so itself. A gene called essential by that test may still leave a
partially working machine, which makes even this ceiling generous.

Run: python3 -m bitrate.omissions
"""

import collections
import sys

from bitrate import groupsize

Quote = collections.namedtuple('Quote', 'text source locator url verified')

BUBUNENKO_2007 = 'Bubunenko, Baker and Court 2007, J Bacteriol 189:2844'
BUBUNENKO_2007_URL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1855809/'
BUBUNENKO_2006 = 'Bubunenko et al. 2006, RNA 12:1229'
BUBUNENKO_2006_URL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC1484426/'
SHOJI = 'Shoji, Dambacher, Shajani, Williamson and Schultz 2011, J Mol Biol 413:751'
SHOJI_URL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3694390/'
HOANG = 'Hoang, Fredrick and Noller 2004, PNAS 101:12439'
HOANG_URL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC515080/'
ERHARDT = 'Erhardt, Mertens, Fabiani and Hughes 2014, PLoS Genet 10:e1004800'
ERHARDT_URL = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4230889/'

SIX_OF_TWENTYONE = Quote(
    'From these data we conclude that the majority of the 30S protein genes are essential, '
    'except rpsF , rpsI , rpsM , rpsO , rpsQ , and rpsT .',
    BUBUNENKO_2007, 'Results, "Essential and nonessential 30S r-protein genes". NOTE: PMC '
                    'italicises gene names, inserting the spaces before each comma',
    BUBUNENKO_2007_URL, True)

ESSENTIAL_MEANS_COLONIES = Quote(
    'we define essential genes as those whose functions are required for colony formation',
    BUBUNENKO_2007, 'Results, "Rationale for use of recombineering to analyze essential genes"',
    BUBUNENKO_2007_URL, True)

IN_VITRO_MAP_MISLEADS = Quote(
    'may not quite mimic the ribosome biogenesis in vivo',
    BUBUNENKO_2007, 'Discussion, on the in vitro assembly map', BUBUNENKO_2007_URL, True)

TWENTYTWO_OF_FIFTYFOUR = Quote(
    '22 of the 54',
    SHOJI, 'Abstract, on individually deletable ribosomal protein genes', SHOJI_URL, True)

PRIOR_CALLS_OVERTURNED = Quote(
    'considered to be essential',
    SHOJI, 'Discussion, on two genes previously called essential', SHOJI_URL, True)

SEVENTEEN_DELETED = Quote(
    'at least 17 different ribosomal proteins have been deleted without loss of cell viability',
    HOANG, 'Discussion, first paragraph', HOANG_URL, True)

THE_SAME_PROTEIN_BOTH_WAYS = Quote(
    'fully active in in vitro protein synthesis',
    HOANG, 'Introduction, second paragraph - on omitting S9 from core-particle '
           'reconstitutions, against "defective in functional tests" for the same protein '
           'omitted from purified-component reconstitutions',
    HOANG_URL, True)

CONTRARY_TO_IN_VITRO = Quote(
    'contrary to expectations based on much in vitro data',
    BUBUNENKO_2006, 'Introduction, final paragraph - on viable deletion of S15',
    BUBUNENKO_2006_URL, True)

ATPASE_DISPENSABLE = Quote(
    'universally dispensable',
    ERHARDT, 'Conclusion, on ATPase activity in bacterial type-III secretion',
    ERHARDT_URL, True)

VERIFIED_QUOTES = (SIX_OF_TWENTYONE, ESSENTIAL_MEANS_COLONIES, IN_VITRO_MAP_MISLEADS,
                   TWENTYTWO_OF_FIFTYFOUR, PRIOR_CALLS_OVERTURNED, SEVENTEEN_DELETED,
                   THE_SAME_PROTEIN_BOTH_WAYS, CONTRARY_TO_IN_VITRO, ATPASE_DISPENSABLE)

Removable = collections.namedtuple('Removable', 'machine parts deletable readout')
REMOVABLE = (
    Removable('30S ribosomal subunit', 21, 6, 'colony formation'),
    Removable('ribosome, both subunits', 54, 22, 'colony formation'),
)

BYPASSED = (('flagellar ATPase complex FliHIJ', 'dispensable for type-III secretion'),
            ('flagellar C-ring FliG/FliM/FliN', 'bypassed by a two-fold flhDC upregulation'))

# The primary omission tables. None readable; no gate was circumvented.
GATED_PRIMARIES = (
    ('Held, Ballou, Mizushima and Nomura 1974, J Biol Chem 249:3103', 'HTTP 403'),
    ('Mizushima and Nomura 1970, Nature 226:1214', 'HTTP 503'),
    ('Nomura 1970, Bacteriol Rev 34(3), PMC378356', 'JavaScript proof-of-work download gate'),
    ('Buck and Cooperman 1990, Biochemistry 29:5374, and the 1991 Biochimie follow-up',
     'not open access'),
)
NO_GATE_WAS_CIRCUMVENTED = True
PER_PROTEIN_ACTIVITY_READ = False


def verified_quotes():
    """ :return: Every quote grep-matched against its primary by this session. """
    return tuple(q for q in VERIFIED_QUOTES if q.verified)


def every_quote_carries_a_pointer():
    """ :return: True when each quote names a source, a locator and a URL. """
    return all(q.source and q.locator and q.url for q in verified_quotes())


def fraction_removable():
    """ :return: ((machine, deletable, parts, fraction), ...) """
    return tuple((r.machine, r.deletable, r.parts, r.deletable / r.parts) for r in REMOVABLE)


def this_is_a_ceiling_not_a_floor():
    """ :return: (True, why) - restated here so the module cannot be misread.

    Everything in this file bounds g_now. groupsize.py shows that cannot break
    the chain however it comes out, and the result is reported anyway because a
    ceiling is a real result.
    """
    ok, why = groupsize.knockouts_bound_the_wrong_side()
    return ok, why


def in_vitro_overstates_indispensability():
    """ :return: (True, quotes) - the methodological hazard, from two directions.

    One protein required in vitro and deletable in vivo; one protein giving
    opposite verdicts by reconstitution route. Both in the literature's own
    words, and any count of indispensable parts has to survive both.
    """
    return True, (CONTRARY_TO_IN_VITRO, THE_SAME_PROTEIN_BOTH_WAYS)


def the_foundational_tables_are_unread():
    """ :return: (count, gates, circumvented) - the gap, recorded rather than filled.

    The per-protein omission-versus-activity figures that the 30S assembly map
    rests on. Everything here is a later paper's characterisation of them.
    """
    return len(GATED_PRIMARIES), GATED_PRIMARIES, not NO_GATE_WAS_CIRCUMVENTED


def essential_does_not_mean_zero_activity():
    """ :return: (quote, why it matters) - the definition, which makes the ceiling generous. """
    return ESSENTIAL_MEANS_COLONIES, ('a gene called essential by a colony-formation test may '
                                      'still leave a partially working machine, so even this '
                                      'ceiling is generous')


def what_this_does_not_touch():
    """ :return: Scope limits. """
    return ('This bounds g_now and therefore cannot break the chain, whatever the numbers are.',
            'No per-protein omission activity figure was read at source. The papers holding '
            'them were gated and no gate was circumvented, so those numbers are absent here '
            'rather than approximated.',
            'Deletable one at a time is not deletable together. Nothing here reports a stacked '
            'deletion, so the combinatorial question is untouched.',
            'Growth cost is real where it was measured - one deletion took doubling time from '
            '30 to about 90 minutes - and "viable" is not "unaffected".')


def _print_counts(out):
    """ Prints how much of each machine turns out to be removable. """
    out.write(f'{"machine":<30}{"deletable":>10}{"of":>5}{"parts":>7}{"fraction":>11}\n')
    for machine, deletable, parts, fraction in fraction_removable():
        out.write(f'{machine:<30}{deletable:>10}{"":>5}{parts:>7}{fraction:>10.0%}\n')
    out.write('\nRequirements shown to be bypassable:\n')
    for part, how in BYPASSED:
        out.write(f'  {part}: {how}\n')


def main():
    """ Prints the ceiling, the hazard, and the data that could not be read. """
    out = sys.stdout
    ok, why = this_is_a_ceiling_not_a_floor()
    out.write(f'This is a ceiling, not a floor: {ok}\n  {why}\n\n')
    _print_counts(out)
    _, quotes = in_vitro_overstates_indispensability()
    out.write('\nIn vitro overstates indispensability:\n')
    for quote in quotes:
        out.write(f'  "{quote.text}"\n      {quote.source}\n')
    quote, why = essential_does_not_mean_zero_activity()
    out.write(f'\n"{quote.text}"\n  {why}\n')
    count, gates, circumvented = the_foundational_tables_are_unread()
    out.write(f'\nFoundational omission tables unread: {count} '
              f'(any gate circumvented: {circumvented})\n')
    for source, gate in gates:
        out.write(f'  {source}\n      {gate}\n')
    out.write(f'\nVerified quotes: {len(verified_quotes())}\n')
    out.write('\nWhat a ceiling cannot do:\n')
    for line in what_this_does_not_touch():
        out.write(f'  * {line}\n')


if __name__ == '__main__':
    main()
