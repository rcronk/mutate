""" test_complementarity.py - tests for the measured shape-fit evidence. """

import unittest

from bitrate import complementarity as comp


class QuoteTest(unittest.TestCase):
    """ Every quote carries its pointer. """

    def test_every_quote_is_verified(self):
        """ Nothing here rests on a subagent summary. """
        self.assertEqual(len(comp.QUOTES), len(comp.verified_quotes()))

    def test_every_quote_has_a_url_and_a_locator(self):
        """ The pointer is the point. """
        for quote in comp.QUOTES:
            self.assertTrue(quote.url.startswith('https://'), quote.source)
            self.assertTrue(quote.locator, quote.source)
            self.assertTrue(quote.text, quote.source)

    def test_the_en_dash_artifact_is_recorded(self):
        """ The third grep false negative of the session is documented in place. """
        self.assertIn('en dash', comp.CRYSTAL_INTERFACES_ARE_SMALLER.locator)

    def test_the_one_step_removed_figures_say_so(self):
        """ A review citing its own reference is flagged in the locator. """
        self.assertIn('one step removed', comp.HOT_SPOT_FRACTION.locator)


class DiscriminationTest(unittest.TestCase):
    """ The central result: accident fits as well as selection. """

    def test_an_unselected_contact_out_fits_a_real_interface(self):
        """ The lattice dimer beats the ribosome. """
        beats, (accident, real) = comp.the_accident_fits_as_well()
        self.assertTrue(beats)
        self.assertFalse(accident.selected)
        self.assertTrue(real.selected)

    def test_the_lattice_dimer_beats_the_signalling_interface(self):
        """ 0.73 against 0.64, in the same paper. """
        self.assertGreater(comp.LATTICE_DIMER_FITS_BETTER.text.count('0.73'), 0)
        self.assertGreater(comp.THE_REAL_ONE_FITS_WORSE.text.count('0.64'), 0)

    def test_every_accident_reaches_the_biological_range(self):
        """ 0.69, 0.73 and 0.64 against a measured range starting at 0.64. """
        floor = min(low for _, low, _ in comp.LAWRENCE_COLMAN_RANGES)
        for item in comp.unselected_scores():
            self.assertGreaterEqual(item.score, floor, item.what)
        self.assertEqual(3, len(comp.unselected_scores()))

    def test_one_accident_is_in_the_founding_table_itself(self):
        """ Same authors, same statistic, same table as the real complexes. """
        score, area, quote, ties = comp.an_accident_sits_in_their_own_table()
        self.assertEqual(0.64, score)
        self.assertGreater(area, 1400.0)
        self.assertIn('Lawrence', quote.source)
        self.assertIn('ties the bottom', ties)

    def test_the_coevolution_premium_is_small(self):
        """ Co-evolved against never-met, by the founders' own classes. """
        coevolved, never_met, gap, quote = comp.the_coevolution_premium()
        self.assertIn('oligomeric', coevolved[0])
        self.assertIn('antibody', never_met[0])
        self.assertAlmostEqual(0.07, gap, places=2)
        self.assertLess(gap, 0.1)
        self.assertIn('not been seen previously', quote.text)

    def test_the_ribosome_is_the_worst_fitting_real_interface(self):
        """ Permanent machine interfaces are not the tightest. """
        worst = min(comp.selected_scores(), key=lambda m: m.score)
        self.assertIn('ribosomal', worst.what)

    def test_obligate_and_transient_barely_differ(self):
        """ 0.686 against 0.649, p > 0.4. """
        obligate, transient, quote = comp.the_classes_are_indistinguishable()
        self.assertLess(abs(obligate - transient), 0.05)
        self.assertIn('0.649', quote.text)

    def test_geometry_is_a_weak_classifier(self):
        """ 72% accuracy is barely better than a coin on a two-class problem. """
        accuracy, auc, tested, _ = comp.geometry_alone_is_a_weak_classifier()
        self.assertLess(accuracy, 0.8)
        self.assertLess(auc, 0.9)
        self.assertEqual(4600, tested)

    def test_the_counterweight_is_kept(self):
        """ Crystal contacts do pack less tightly, and that quote is retained. """
        self.assertIn('less than 100', comp.PACKING_IS_LOOSER_THOUGH.text)

    def test_selected_and_unselected_partition_the_table(self):
        """ No row is left out of either list. """
        self.assertEqual(len(comp.SC_VALUES),
                         len(comp.selected_scores()) + len(comp.unselected_scores()))


class HotSpotTest(unittest.TestCase):
    """ The interface is not specified residue by residue. """

    def test_the_hot_spot_fraction_is_about_a_tenth(self):
        """ 9.5% of interface residues. """
        fraction, _, _ = comp.the_interface_is_not_specified_residue_by_residue()
        self.assertAlmostEqual(0.095, fraction)

    def test_every_counted_case_is_a_small_minority(self):
        """ 4 of 29 and 7 of 19. """
        _, cases, _ = comp.the_interface_is_not_specified_residue_by_residue()
        for what, few, many in cases:
            self.assertLess(few / many, 0.5, what)

    def test_the_founding_case_is_quoted_with_its_denominator(self):
        """ Nineteen buried side chains, seven carrying the energy. """
        self.assertIn('19 hGH side chains', comp.NINETEEN_BURIED.text)
        self.assertIn('seven side chains', comp.SEVEN_OF_NINETEEN.locator)

    def test_three_quotes_back_the_hot_spot_claim(self):
        """ Not one source carrying the whole weight. """
        _, _, quotes = comp.the_interface_is_not_specified_residue_by_residue()
        self.assertEqual(3, len(quotes))


class SurvivalTest(unittest.TestCase):
    """ What is left for the objection. """

    def test_binding_mode_is_separately_failed(self):
        """ Right epitope, wrong orientation, recorded as a failure. """
        quote, survives = comp.binding_mode_is_a_separate_test()
        self.assertIn('design failure', quote.text)
        self.assertIn('right way round', survives)

    def test_the_register_term_has_an_observed_failure(self):
        """ fitgeometry's register term is not hypothetical. """
        self.assertIn('binding mode deviated', comp.RIGHT_EPITOPE_WRONG_MODE.locator)

    def test_the_design_denominator_is_recorded(self):
        """ 15,000 to 100,000 designs per target site. """
        self.assertIn('15,000-100,000', comp.DESIGNS_PER_SITE.locator)


class HonestyTest(unittest.TestCase):
    """ What the module admits. """

    def test_the_module_states_it_goes_against_the_thesis(self):
        """ Reported, not buried. """
        self.assertTrue(comp.this_goes_against_the_thesis())

    def test_the_founding_paper_is_now_read_at_source(self):
        """ Second-hand until 2026-12-27; the numbers did not move. """
        ranges, at_source, gate = comp.the_founding_numbers_are_second_hand()
        self.assertTrue(at_source)
        self.assertEqual(2, len(ranges))
        self.assertNotIn('Lawrence', gate[0])
        self.assertEqual(comp.LAWRENCE_COLMAN_RANGES,
                         comp.LAWRENCE_COLMAN_SECOND_HAND)

    def test_the_ocr_route_is_disclosed(self):
        """ OCR of a 1993 scan is not a text layer and the file says so. """
        joined = ' '.join(comp.what_this_does_not_settle())
        self.assertIn('read by OCR', joined)
        for quote in (comp.THE_PER_CLASS_RANGES, comp.ANTIBODIES_HAVE_NOT_CO_EVOLVED,
                      comp.THE_CRYSTAL_ROW):
            self.assertIn('VERIFIED 2026-12-27', quote.locator)

    def test_the_interpunct_artifact_is_recorded(self):
        """ 1993 house style sets decimals as interpuncts; OCR gives hyphens. """
        self.assertIn('0-70', comp.THE_PER_CLASS_RANGES.locator)

    def test_no_gate_was_circumvented(self):
        """ Two gated sources remain, neither worked around. """
        self.assertTrue(comp.NO_GATE_WAS_CIRCUMVENTED)
        self.assertEqual(2, len(comp.GATED))

    def test_the_unsettled_list_names_the_unread_primary_first(self):
        """ The weakest link in the evidence is stated first. """
        self.assertIn('Bahadur et al. 2004', comp.what_this_does_not_settle()[0])
        self.assertIn('not a distribution', comp.what_this_does_not_settle()[0])

    def test_the_moving_contact_is_admitted_unmeasured(self):
        """ The flagellum's actual case is not covered. """
        joined = ' '.join(comp.what_this_does_not_settle())
        self.assertIn('MOVING', joined)

    def test_a_high_score_is_not_claimed_to_mean_binding(self):
        """ The module refuses the inference its own result could invite. """
        joined = ' '.join(comp.what_this_does_not_settle())
        self.assertIn('does not mean a contact binds', joined)


if __name__ == '__main__':
    unittest.main()
