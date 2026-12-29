""" test_rq135.py - tests for the RQ135 sequence check.

The lambda tests re-run the comparison against the embedded sequences rather
than asserting the recorded numbers, so an edit to either sequence breaks them.
The 23S tests assert the negative result stays labelled a discrepancy and not a
refutation.
"""

import unittest

from bitrate import rq135 as rq


class SequenceTest(unittest.TestCase):
    """The free primary data."""

    def test_the_sequences_are_the_lengths_they_claim(self):
        """135 and 134, as deposited."""
        self.assertEqual(len(rq.RQ135), rq.RQ135_LENGTH)
        self.assertEqual(len(rq.RQ135_1), rq.RQ135_1_LENGTH)
        self.assertEqual(rq.RQ135_LENGTH, 135)

    def test_the_sequences_are_dna_alphabet_only(self):
        """No stray characters from transcription of the GenBank block."""
        for seq in (rq.RQ135, rq.RQ135_1, rq.LAMBDA_ORI_WINDOW):
            self.assertTrue(set(seq) <= set('ACGT'), sorted(set(seq)))

    def test_the_authors_deposited_them(self):
        """Provenance, so nobody thinks this project typed them from a figure."""
        self.assertTrue(rq.DEPOSITED_BY_THE_AUTHORS)
        self.assertEqual(rq.RQ135_ACCESSION, 'X54509')
        self.assertIn('Pushchino', rq.DEPOSIT_INSTITUTE)

    def test_reverse_complement_round_trips(self):
        """The helper the minus-strand scan depends on."""
        self.assertEqual(rq.reverse_complement(rq.reverse_complement(rq.RQ135)),
                         rq.RQ135)
        self.assertEqual(rq.reverse_complement('ACGT'), 'ACGT')


class MatcherTest(unittest.TestCase):
    """The exact matcher itself, on sequences with known answers."""

    def test_it_finds_a_planted_match(self):
        """A seeded exact match is found and extended to full length."""
        hits = rq.maximal_exact_matches('AAACCCGGGTTT', 'TTGGGAAACCCGGGTTTAA', 6)
        self.assertTrue(hits)
        self.assertEqual(hits[0][0], 12)

    def test_it_finds_nothing_when_there_is_nothing(self):
        """No false positives on disjoint alphabetic runs."""
        self.assertEqual(rq.maximal_exact_matches('AAAAAAAAAAAA',
                                                  'CCCCCCCCCCCC', 9), ())

    def test_it_respects_the_minimum_length(self):
        """An 8 nt shared run is not reported at a 9 nt seed."""
        self.assertEqual(rq.maximal_exact_matches('TTTTACGTACGTTTTT',
                                                  'GGGGACGTACGTGGGG', 9), ())
        self.assertTrue(rq.maximal_exact_matches('TTTTACGTACGTTTTT',
                                                 'GGGGACGTACGTGGGG', 8))

    def test_coordinates_are_one_based_and_inclusive(self):
        """So they can be compared with GenBank positions directly."""
        hits = rq.maximal_exact_matches('ACGTACGTAC', 'ACGTACGTAC', 10)
        self.assertEqual(hits[0][1], 1)
        self.assertEqual(hits[0][2], 10)


class RepeatTest(unittest.TestCase):
    """RQ135's own direct repeat."""

    def test_the_repeat_is_rederived_from_the_sequence(self):
        """Not asserted from the recorded constant."""
        seq, length, at, offset = rq.the_internal_repeat()
        self.assertEqual(len(seq), length)
        self.assertEqual(length, 27)
        self.assertEqual(len(at), 2)
        self.assertEqual(len(offset), 2)
        self.assertEqual(offset[0][0], length)

    def test_both_copies_are_where_they_are_recorded(self):
        """47-73 and 92-118."""
        _, _, at, _ = rq.the_internal_repeat()
        for start, end in at:
            self.assertEqual(rq.RQ135[start - 1:end], rq.INTERNAL_REPEAT)

    def test_the_repeat_is_not_presented_as_design(self):
        """The module says where it came from instead."""
        self.assertIn('not evidence of design', rq.__doc__)


class LambdaTest(unittest.TestCase):
    """The confirmed half, re-run from embedded data."""

    def test_the_matches_are_found_in_the_embedded_window(self):
        """Four of them, at the recorded absolute coordinates."""
        reproduced, absolute, recorded = rq.the_lambda_half_checks_out()
        self.assertTrue(reproduced)
        self.assertEqual(len(absolute), len(recorded))
        found = {(length, start) for length, _, _, start, _ in absolute}
        for match in recorded:
            self.assertIn((match.length, match.lam_start), found)

    def test_the_longest_match_is_thirteen(self):
        """Short, and the module says so elsewhere."""
        _, absolute, _ = rq.the_lambda_half_checks_out()
        self.assertEqual(max(h[0] for h in absolute), 13)

    def test_every_recorded_match_is_really_in_both_sequences(self):
        """The quoted segment must appear in RQ135 and in the window."""
        for match in rq.CONFIRMED_MATCHES:
            self.assertIn(match.seq, rq.RQ135)
            self.assertIn(match.seq, rq.LAMBDA_ORI_WINDOW)
            self.assertEqual(len(match.seq), match.length)

    def test_the_matches_overlap_annotated_iterons(self):
        """Iterons 1 and 3, which is the whole point."""
        landed, numbers = rq.the_matches_land_on_iterons()
        self.assertTrue(landed)
        self.assertEqual(numbers, (1, 3))

    def test_the_iterons_are_quoted_with_their_genbank_moiety(self):
        """So the annotation is checkable, not asserted."""
        self.assertEqual(len(rq.LAMBDA_ORI_ITERONS), 4)
        for iteron in rq.LAMBDA_ORI_ITERONS:
            self.assertIn('ori iteron', iteron.moiety)
            self.assertEqual(len(iteron.sequence),
                             iteron.end - iteron.start + 1)

    def test_the_iterons_sit_inside_the_embedded_window(self):
        """Each annotated iteron sequence is present in the window."""
        for iteron in rq.LAMBDA_ORI_ITERONS:
            self.assertIn(iteron.sequence, rq.LAMBDA_ORI_WINDOW)

    def test_three_of_four_iterons_carry_the_core_not_all_four(self):
        """Iteron 2 reads ATCCCCTAAAA, and the module refuses to say all."""
        core, count, sharing = rq.the_core_is_carried_twice()
        self.assertEqual(sharing, (1, 3, 4))
        self.assertNotIn(2, sharing)
        self.assertEqual(count, 2)
        self.assertEqual(rq.RQ135.count(core), 2)


class RrnaTest(unittest.TestCase):
    """The half that did not reproduce."""

    def test_the_negative_result_is_recorded(self):
        """Zero matches down to a nine nucleotide seed."""
        reproduced, acc, exact, seed, score, ident = rq.the_rrna_half_does_not()
        self.assertFalse(reproduced)
        self.assertEqual(acc, 'V00331')
        self.assertEqual(exact, 0)
        self.assertEqual(seed, 9)
        self.assertLess(score, rq.RRNA_PERFECT_SW_SCORE / 2)
        self.assertLess(ident[0] / ident[1], 0.65)

    def test_it_is_called_a_discrepancy_not_a_refutation(self):
        """The module refuses to claim a published paper is wrong."""
        self.assertIn('discrepancy, not a refutation', rq.__doc__)
        self.assertIn('more likely a limitation of',
                      ' '.join(rq.this_cuts_against_us()))

    def test_only_one_reference_was_tested_and_it_says_so(self):
        """Seven rRNA operons exist; one was tried."""
        self.assertIn('seven rRNA', ' '.join(rq.what_this_does_not_settle()))

    def test_the_gap_becomes_a_question_for_the_paper(self):
        """The point of the exercise is a specific thing to look up."""
        questions = rq.what_to_look_up_in_the_paper()
        self.assertGreaterEqual(len(questions), 4)
        self.assertIn('23S', questions[0])


class HonestyTest(unittest.TestCase):
    """The material against this project stays in."""

    def test_confirming_the_donor_is_admitted_to_help_munishkin(self):
        """Not us."""
        self.assertIn('strengthens Munishkin, not us',
                      ' '.join(rq.this_cuts_against_us()))

    def test_the_match_length_is_admitted_to_be_weak_alone(self):
        """A 12-mer is expected by chance in 48 kb."""
        self.assertIn('expected by chance', ' '.join(rq.this_cuts_against_us()))

    def test_the_body_was_not_read_and_it_says_so(self):
        """One sentence of an abstract was tested, not an argument."""
        self.assertIn('body was not read',
                      ' '.join(rq.what_this_does_not_settle()))

    def test_rq135_is_still_recorded_as_a_template_not_a_catalyst(self):
        """Consistent with qbeta.py."""
        self.assertIn('not a catalyst',
                      ' '.join(rq.what_this_does_not_settle()))

    def test_the_level_caveat_travels_with_it(self):
        """Level 1 of 6, and below it."""
        self.assertIn('level 1 of 6',
                      ' '.join(rq.what_this_does_not_settle()))


if __name__ == '__main__':
    unittest.main()
