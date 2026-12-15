""" extrapolation.py - testing the mutate-and-extrapolate method on known answers.

Axe (2004) and Reidhaar-Olson and Sauer (1990) estimated how rare functional
protein sequences are by the same route: take a working protein, measure what
fraction of substitutions it tolerates at some positions, and multiply those
fractions together as if positions were independent. Axe's 1 in 1e64 is 0.38
raised to the 153rd power. Nobody can check that against the truth for a whole
protein, because nobody can test 20**153 sequences.

For four sites the truth is known. The GB1, TrpB and steroid-receptor datasets
measure (nearly) every one of the 160000 combinations. So here the method can be
run exactly as designed and then compared with the real count:

  - TRUE: the fraction of all measured four-site variants that are functional.
  - SITE BY SITE: from the working reference, the fraction of the twenty amino
    acids tolerated at each site alone, multiplied across the four sites.
  - IN PAIRS: sites randomised two at a time (closer to Axe's clusters of ten),
    the tolerated fraction of each pair multiplied together.

If the estimate is far below the truth, the method misses functional sequences
that are not near the reference (Hunt's objection). If it is far above, the
method is too generous (positions interfere, so tolerated single changes do not
combine). "Functional" is fitness at or above a stated fraction of the
reference's, and several bars are reported, since Axe's critics and Axe dispute
what the bar should be.

Limits, stated: four sites, not 153; the sites were chosen by the original
authors, in GB1's case because they interact strongly; unmeasured variants are
left out of both counts.
"""

import itertools

AMINO_ACIDS = 'ACDEFGHIKLMNPQRSTVWY'


def _fraction(values, variants, threshold):
    """ :return: Fraction of the measured `variants` at or above `threshold`. """
    measured = [values[variant] for variant in variants if variant in values]
    return sum(score >= threshold for score in measured) / len(measured)


def _substituted(reference, sites):
    """ Yields the reference with every amino-acid combination at `sites`. """
    for combo in itertools.product(AMINO_ACIDS, repeat=len(sites)):
        chars = list(reference)
        for site, amino in zip(sites, combo):
            chars[site] = amino
        yield ''.join(chars)


def compare(values, reference, bar_fraction):
    """ Runs the three counts for one landscape and one functional bar.

    :param values: Dict from four-letter variant to fitness
    :param reference: The working variant the method starts from
    :param bar_fraction: A variant is functional at this fraction of the
        reference's fitness or better
    :return: Dict with 'true', 'site_by_site' and 'in_pairs' fractions
    """
    threshold = values[reference] * bar_fraction
    site_by_site = 1.0
    for site in range(len(reference)):
        site_by_site *= _fraction(values, _substituted(reference, (site,)), threshold)
    in_pairs = (_fraction(values, _substituted(reference, (0, 1)), threshold)
                * _fraction(values, _substituted(reference, (2, 3)), threshold))
    return {
        'true': _fraction(values, values, threshold),
        'site_by_site': site_by_site,
        'in_pairs': in_pairs,
    }
