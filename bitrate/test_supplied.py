""" Tests for supplied.py: the copier experiments against the do-nothing test."""

import unittest

from bitrate import supplied


class TestSupplied(unittest.TestCase):
    """The ledger's structure, and the split it reports."""

    def test_every_row_is_scored_on_the_stated_scale(self):
        for row in supplied.LEDGER:
            self.assertIn(row.verdict, supplied.VERDICTS)
            self.assertTrue(row.note.strip(), row.item)
            self.assertGreater(len(row.note), 20, row.item)

    def test_every_experiment_has_rows(self):
        for paper in supplied.PAPERS:
            self.assertGreater(len(supplied.rows(paper)), 3, paper)

    def test_tallies_add_up_to_the_rows(self):
        self.assertEqual(sum(supplied.tally().values()), len(supplied.LEDGER))
        counted = sum(sum(c.values()) for c in supplied.by_paper().values())
        self.assertEqual(counted, len(supplied.LEDGER))

    def test_every_ribozyme_experiment_supplies_its_catalyst(self):
        for paper in (supplied.TC9Y, supplied.QT45, supplied.TPR):
            catalyst = [row for row in supplied.rows(paper) if row.item == 'the catalyst']
            self.assertEqual(len(catalyst), 1, paper)
            self.assertEqual(catalyst[0].verdict, supplied.SUPPLIED, paper)

    def test_the_molecules_are_supplied_and_the_cycling_mostly_is_not(self):
        """The finding the section rests on, and the one robust to how rows were cut."""
        cat = supplied.catalyst_rows()
        phys = supplied.physical_rows()
        cat_supplied = sum(1 for row in cat if row.verdict == supplied.SUPPLIED)
        phys_supplied = sum(1 for row in phys if row.verdict == supplied.SUPPLIED)
        self.assertGreater(cat_supplied / len(cat), 0.7)
        self.assertLess(phys_supplied / len(phys), 0.5)

    def test_no_physical_process_was_merely_invented(self):
        """Nothing is scored SHOWN unless the experiment used the process itself."""
        for row in supplied.LEDGER:
            if row.verdict == supplied.SHOWN:
                self.assertTrue(any(word in row.item for word in ('ice', 'freez', 'catalyst')),
                                row.item)

    def test_the_nonenzymatic_system_is_the_least_supplied(self):
        shares = {paper: supplied.fraction_supplied(paper) for paper in supplied.PAPERS}
        self.assertEqual(min(shares, key=shares.get), supplied.NONENZ)

    def test_fractions_are_fractions(self):
        for paper in list(supplied.PAPERS) + [None]:
            self.assertGreaterEqual(supplied.fraction_supplied(paper), 0.0)
            self.assertLessEqual(supplied.fraction_supplied(paper), 1.0)

    def test_most_theory_parameters_were_chosen_not_measured(self):
        got, out_of = supplied.measured_parameters()
        self.assertEqual(out_of, len(supplied.PARAMETERS))
        self.assertLess(got / out_of, 0.5)
        for paper in (supplied.KUN, supplied.HUBAI):
            measured, total = supplied.measured_parameters(paper)
            self.assertGreaterEqual(measured, 1, paper)
            self.assertLess(measured, total, paper)

    def test_the_closed_cycle_is_credited_where_it_cites_a_natural_process(self):
        """Attwater 2025 is the only paper that argues natural counterparts for its cycling."""
        cited = [row for row in supplied.rows(supplied.TPR) if row.verdict == supplied.CITED]
        self.assertGreaterEqual(len(cited), 2)

    def test_main_runs(self):
        supplied.main()


if __name__ == '__main__':
    unittest.main()
