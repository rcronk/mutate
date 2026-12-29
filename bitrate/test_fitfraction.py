""" Tests for fitfraction.py. """

import contextlib
import io
import math
import os
import tempfile
import unittest

from bitrate import fitfraction as ff
from bitrate import modularity

REAL_DATA = '/tmp/claude-1000/s/743833438206/scratchpad/rbd/single_mut_effects.csv'

HEADER = ('"site_RBD","site_SARS2","wildtype","mutant","mutation",'
          '"mutation_RBD","bind_lib1","bind_lib2","bind_avg","expr_lib1",'
          '"expr_lib2","expr_avg"\n')


def _row(site, bind, expr):
    """ One CSV row with only the two columns that matter filled in. """
    return f'1,{site},"N","A","N{site}A","N1A",0,0,{bind},0,0,{expr}\n'


def _write(rows):
    """ :return: Path to a temporary CSV holding these (site, bind, expr) rows. """
    fd, path = tempfile.mkstemp(suffix='.csv')
    with os.fdopen(fd, 'w', encoding='utf-8') as handle:
        handle.write(HEADER)
        for site, bind, expr in rows:
            handle.write(_row(site, bind, expr))
    return path


class ParseTest(unittest.TestCase):
    """ Reading the deposited table. """

    def test_rows_group_by_site(self):
        path = _write([(1, -0.1, -0.1), (1, -2.0, -0.1), (2, -0.1, -3.0)])
        try:
            by_site = ff.parse(path)
            self.assertEqual(sorted(by_site), [1, 2])
            self.assertEqual(len(by_site[1]), 2)
        finally:
            os.unlink(path)

    def test_missing_values_are_dropped(self):
        path = _write([(1, -0.1, -0.1)])
        try:
            with open(path, 'a', encoding='utf-8') as handle:
                handle.write(_row(1, 'NA', -0.1))
                handle.write(_row(1, -0.1, ''))
            self.assertEqual(len(ff.parse(path)[1]), 1)
        finally:
            os.unlink(path)


class SiteBitsTest(unittest.TestCase):
    """ The fold/partner decomposition at one site. """

    def test_a_tolerant_site_costs_nothing(self):
        fold, partner = ff.site_bits([(-0.1, -0.1)] * 4)
        self.assertEqual(fold, 0.0)
        self.assertEqual(partner, 0.0)

    def test_losing_expression_is_charged_to_the_fold(self):
        # two of four substitutions keep the protein expressed
        fold, partner = ff.site_bits([(-0.1, -0.1), (-0.1, -0.1),
                                      (-0.1, -3.0), (-0.1, -3.0)])
        self.assertAlmostEqual(fold, 1.0)
        self.assertEqual(partner, 0.0)

    def test_losing_only_binding_is_charged_to_the_partner(self):
        # all four fold; two of those four also bind
        fold, partner = ff.site_bits([(-0.1, -0.1), (-0.1, -0.1),
                                      (-3.0, -0.1), (-3.0, -0.1)])
        self.assertEqual(fold, 0.0)
        self.assertAlmostEqual(partner, 1.0)

    def test_the_two_terms_add_to_the_total_constraint(self):
        muts = [(-0.1, -0.1), (-3.0, -0.1), (-0.1, -3.0), (-3.0, -3.0)]
        fold, partner = ff.site_bits(muts)
        self.assertAlmostEqual(fold + partner, math.log2(4 / 1))

    def test_a_fully_dead_site_does_not_divide_by_zero(self):
        fold, partner = ff.site_bits([(-3.0, -3.0)] * 4)
        self.assertAlmostEqual(fold, 2.0)
        self.assertEqual(partner, 0.0)


class MeasureTest(unittest.TestCase):
    """ Summing over sites. """

    def test_a_synthetic_half_and_half_gives_f_of_one_half(self):
        rows = ([(1, -0.1, -0.1)] * 5 + [(1, -0.1, -3.0)] * 5
                + [(2, -0.1, -0.1)] * 5 + [(2, -3.0, -0.1)] * 5)
        path = _write(rows)
        try:
            fold, partner, f = ff.measure(path)
            self.assertAlmostEqual(fold, 1.0)
            self.assertAlmostEqual(partner, 1.0)
            self.assertAlmostEqual(f, 0.5)
        finally:
            os.unlink(path)

    def test_sites_with_too_few_substitutions_are_skipped(self):
        path = _write([(1, -0.1, -3.0)] * 3)
        try:
            fold, partner, f = ff.measure(path)
            self.assertEqual((fold, partner), (0.0, 0.0))
            self.assertTrue(math.isnan(f))
        finally:
            os.unlink(path)


class ConsequenceTest(unittest.TestCase):
    """ What the measured f does to the modularity speedup. """

    def test_the_objection_fails_for_the_three_part_train(self):
        self.assertTrue(ff.the_objection_fails_at_small_scale())
        gain, best, share = ff.retained(modularity.ENGINE_TRAIN_PARTS)
        self.assertGreater(gain, best)
        self.assertGreater(share, 1.0)

    def test_the_objection_holds_for_a_densely_joined_machine(self):
        self.assertTrue(ff.the_objection_holds_at_machine_scale())
        gain, _, _ = ff.retained(modularity.FLAGELLUM_CORE_PARTS,
                                 modularity.CLIQUE)
        self.assertLess(gain, 1.0)

    def test_the_advantage_decays_as_parts_are_added(self):
        shares = [ff.retained(n)[2] for n in (12, 24)]
        self.assertLess(shares[1], shares[0])

    def test_a_twelve_part_chain_keeps_most_of_its_advantage(self):
        _, _, share = ff.retained(12)
        self.assertGreater(share, 0.7)
        self.assertLess(share, 0.85)


class HonestyTest(unittest.TestCase):
    """ The module must lead with what it measured against itself. """

    def test_the_small_value_is_stated_first_and_points_at_the_replication(self):
        first = ff.this_cuts_against_us()[0]
        self.assertIn('f = 0.12 HERE, NOT 1.0', first)
        self.assertIn('fitreplication.py', first)
        self.assertIn('third-lowest of eleven', first)
        self.assertIn('eight higher', first)
        self.assertIn('wrong as stated', first.lower())

    def test_the_docstring_marks_itself_superseded_in_part(self):
        self.assertIn('SUPERSEDED IN PART', ff.__doc__)
        self.assertIn('THIRD-LOWEST OF THE ELEVEN', ff.__doc__)
        self.assertNotIn('THE LOWEST OF THE', ff.__doc__)
        self.assertIn('not a constant', ff.__doc__.lower())

    def test_the_bit_weighting_check_is_reported_as_going_against_us(self):
        joined = ' '.join(ff.this_cuts_against_us())
        self.assertIn('WRONG WAY for us', joined)

    def test_the_threshold_stability_is_shown(self):
        values = [value for _, value in ff.F_BY_TOLERANCE]
        self.assertEqual(values, sorted(values))
        self.assertLess(max(values), 0.2)
        self.assertGreater(min(values), 0.1)

    def test_mechanical_fit_is_excluded_explicitly(self):
        first = ff.what_this_does_not_settle()[0]
        self.assertIn('NOT MECHANICAL FIT', first)
        self.assertIn('transmits no', first)
        self.assertFalse(ff.MEASURED_IN_A_MOVING_MACHINE)

    def test_the_partner_having_existed_is_named_as_a_limit(self):
        joined = ' '.join(ff.what_this_does_not_settle())
        self.assertIn('THE PARTNER ALREADY EXISTED', joined)
        self.assertIn('TESTABLE case', joined)

    def test_the_viral_tolerance_caveat_admits_it_cuts_our_way(self):
        joined = ' '.join(ff.what_this_does_not_settle())
        self.assertIn('cuts our way', joined)

    def test_the_level_one_of_six_caveat_is_present(self):
        self.assertIn('LEVEL 1 OF 6', ' '.join(ff.what_this_does_not_settle()))

    def test_the_rbd_paper_is_marked_unread_and_not_quoted(self):
        self.assertFalse(ff.RBD_PAPER_READ)
        for quote in ff.GB1_QUOTES:
            self.assertNotIn('Starr', quote.source)

    def test_every_recorded_quote_is_marked_verified(self):
        self.assertEqual(len(ff.GB1_QUOTES), 7)
        for quote in ff.GB1_QUOTES:
            self.assertTrue(quote.verified)
            self.assertTrue(quote.url.startswith('https://arxiv.org/'))
            self.assertTrue(quote.locator)

    def test_the_hedge_against_the_corroborating_paper_is_kept(self):
        hedges = [q for q in ff.GB1_QUOTES if 'similarly well' in q.text]
        self.assertEqual(len(hedges), 1)
        self.assertIn('AGAINST the paper', hedges[0].locator)

    def test_the_data_is_identified_by_hash(self):
        self.assertEqual(len(ff.DATA_OID), 64)
        self.assertEqual(ff.DATA_BYTES, 269319)
        self.assertIn('BSD', ff.DATA_LICENCE)


class RealDataTest(unittest.TestCase):
    """ Reproduces the recorded figures when the deposited file is present. """

    @unittest.skipUnless(os.path.exists(REAL_DATA),
                         'deposited table not in scratch; see module docstring')
    def test_the_recorded_numbers_reproduce(self):
        fold, partner, f = ff.measure(REAL_DATA)
        self.assertAlmostEqual(fold, ff.FOLD_BITS, places=1)
        self.assertAlmostEqual(partner, ff.PARTNER_BITS, places=1)
        self.assertAlmostEqual(f, ff.F_BITWEIGHTED, places=3)

    @unittest.skipUnless(os.path.exists(REAL_DATA),
                         'deposited table not in scratch; see module docstring')
    def test_every_recorded_tolerance_reproduces(self):
        for tolerance, recorded in ff.F_BY_TOLERANCE:
            _, _, got = ff.measure(REAL_DATA, tolerance=tolerance)
            self.assertAlmostEqual(got, recorded, places=3)


class MainTest(unittest.TestCase):
    """ The printer runs. """

    def test_main_returns_zero(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(ff.main(), 0)


if __name__ == '__main__':
    unittest.main()
