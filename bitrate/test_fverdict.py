""" Tests for fverdict.py. """

import contextlib
import io
import unittest

from bitrate import fverdict as fv
from bitrate import modularity


class ConditionTest(unittest.TestCase):
    """ The five conditions for a single f to exist. """

    def test_there_are_five_conditions(self):
        self.assertEqual(len(fv.CONDITIONS), 5)
        self.assertEqual([c.number for c in fv.CONDITIONS], [1, 2, 3, 4, 5])

    def test_four_fail_outright_or_partially(self):
        self.assertEqual(len(fv.failures()), 3)
        self.assertEqual(len(fv.partial_failures()), 2)
        self.assertEqual(len(fv.failures()) + len(fv.partial_failures()), 5)

    def test_none_of_them_simply_holds(self):
        self.assertNotIn(fv.HOLDS, [c.verdict for c in fv.CONDITIONS])

    def test_every_condition_cites_evidence(self):
        for item in fv.CONDITIONS:
            self.assertTrue(item.requirement)
            self.assertGreater(len(item.evidence), 40)

    def test_the_worst_failure_is_definedness(self):
        worst = [c for c in fv.CONDITIONS if c.number == 4][0]
        self.assertEqual(worst.verdict, fv.FAILS)
        self.assertIn('blind in the', worst.evidence)
        self.assertIn('the argument is about', worst.evidence)

    def test_the_condition_dependence_failure_names_the_dose_range(self):
        item = [c for c in fv.CONDITIONS if c.number == 2][0]
        self.assertIn('0.261', item.evidence)
        self.assertIn('0.066', item.evidence)
        self.assertIn('3.95x', item.evidence)


class VerdictTest(unittest.TestCase):
    """ The headline verdict. """

    def test_no_single_f_exists(self):
        self.assertFalse(fv.A_SINGLE_F_EXISTS)
        self.assertTrue(fv.F_IS_A_DECLARED_UNMEASURED_PARAMETER)

    def test_the_objection_is_neither_confirmed_nor_refuted(self):
        self.assertFalse(fv.OBJECTION_REFUTED)
        self.assertFalse(fv.OBJECTION_CONFIRMED)

    def test_both_halves_appear_in_the_docstring(self):
        self.assertIn('NOT REFUTED', fv.__doc__)
        self.assertIn('NOT CONFIRMED', fv.__doc__)
        self.assertIn('is not data and this project will not', fv.__doc__)

    def test_the_measured_band_is_recorded_as_one_corner(self):
        self.assertEqual(fv.SYSTEMS_MEASURED, 11)
        self.assertEqual(fv.PROTEINS_MEASURED, 4)
        self.assertLess(fv.MEASURED_LOW, fv.MEASURED_MEDIAN)
        self.assertLess(fv.MEASURED_MEDIAN, fv.MEASURED_HIGH)
        self.assertIn('a sample of one corner', fv.__doc__)


class RobustnessTest(unittest.TestCase):
    """ What survives not knowing f, checked rather than asserted. """

    def test_the_scale_result_holds_across_the_whole_band(self):
        self.assertTrue(fv.the_scale_result_is_robust())

    def test_three_parts_keep_the_advantage_at_every_measured_f(self):
        for fraction in (fv.MEASURED_LOW, fv.MEASURED_MEDIAN, fv.MEASURED_HIGH):
            self.assertGreaterEqual(
                fv.retention(modularity.ENGINE_TRAIN_PARTS,
                             modularity.CHAIN, fraction), 1.0)

    def test_twenty_four_parts_lose_most_of_it_at_every_measured_f(self):
        for fraction in (fv.MEASURED_LOW, fv.MEASURED_MEDIAN, fv.MEASURED_HIGH):
            self.assertLess(fv.retention(24, modularity.CHAIN, fraction), 0.65)

    def test_the_worse_than_together_claim_is_admitted_not_robust(self):
        self.assertTrue(fv.the_worse_than_together_claim_is_not_robust())

    def test_the_earlier_overreach_is_owned(self):
        self.assertIn('leaned on the clique case', fv.__doc__)
        joined = ' '.join(fv.plain_english())
        self.assertIn('leaned on that case more', joined)


class PlainEnglishTest(unittest.TestCase):
    """ The summary a non-biologist can read. """

    def test_it_states_both_halves_for_the_user(self):
        joined = ' '.join(fv.plain_english())
        self.assertIn('NOT REFUTED', joined)
        self.assertIn('NOT CONFIRMED EITHER', joined)

    def test_it_avoids_the_jargon_the_modules_use(self):
        joined = ' '.join(fv.plain_english()).lower()
        for word in ('mutual information', 'deep mutational',
                     'entropy', 'log2', 'topology', 'obligate'):
            self.assertNotIn(word, joined)

    def test_it_does_not_oversell_the_outcome(self):
        last = fv.plain_english()[-1]
        self.assertIn('smaller conclusion than we wanted', last)
        self.assertIn('may not exist', last)

    def test_it_names_what_survives(self):
        joined = ' '.join(fv.plain_english())
        self.assertIn('SHRINKS as you add parts', joined)
        self.assertIn('does not depend on pinning f down', joined)


class MainTest(unittest.TestCase):
    """ The printer runs. """

    def test_main_returns_zero(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(fv.main(), 0)


if __name__ == '__main__':
    unittest.main()
