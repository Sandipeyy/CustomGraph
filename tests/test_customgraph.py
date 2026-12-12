import datetime as dt
import unittest

import customgraph


class RenderTests(unittest.TestCase):
    def test_glyphs_are_seven_rows_and_fixed_width(self):
        for character, glyph in customgraph.FONT.items():
            self.assertEqual(len(glyph), 7, character)
            self.assertEqual(len({len(row) for row in glyph}), 1, character)

    def test_render_text_uppercases_input(self):
        self.assertEqual(customgraph.render_text("a"), customgraph.render_text("A"))

    def test_render_text_includes_spacing(self):
        rows = customgraph.render_text("A B")
        self.assertEqual(len(rows), 7)
        self.assertTrue(all(len(row) == len(rows[0]) for row in rows))
        self.assertGreater(len(rows[0]), len(customgraph.render_text("AB")[0]))

    def test_unsupported_character_is_rejected(self):
        with self.assertRaises(ValueError):
            customgraph.render_text("HELLO🙂")

    def test_empty_text_is_rejected(self):
        with self.assertRaises(ValueError):
            customgraph.render_text("")


class DateMappingTests(unittest.TestCase):
    def test_dates_are_sorted_and_in_requested_year(self):
        for year in (2024, 2025, 2026):
            with self.subTest(year=year):
                _, dates = customgraph.contribution_dates("HI", year)
                self.assertEqual(dates, sorted(dates))
                self.assertTrue(dates)
                self.assertTrue(all(day.year == year for day in dates))

    def test_dates_are_unique(self):
        for year in (2024, 2025, 2026):
            with self.subTest(year=year):
                _, dates = customgraph.contribution_dates("SANDIPGG", year)
                self.assertEqual(len(dates), len(set(dates)))

    def test_each_lit_pixel_maps_to_one_date_when_pattern_fits(self):
        rows, dates = customgraph.contribution_dates("A", 2024)
        self.assertEqual(len(dates), sum(row.count("#") for row in rows))

    def test_leap_year_and_non_leap_year_dates_stay_in_bounds(self):
        for year in (2024, 2025):
            with self.subTest(year=year):
                _, dates = customgraph.contribution_dates("GRAPH", year)
                self.assertTrue(all(dt.date(year, 1, 1) <= day <= dt.date(year, 12, 31)
                                    for day in dates))

    def test_too_wide_text_is_rejected(self):
        with self.assertRaises(ValueError):
            customgraph.contribution_dates("CUSTOMGRAPH", 2025)

    def test_invalid_year_is_rejected(self):
        with self.assertRaises(ValueError):
            customgraph.contribution_dates("A", 1800)


class StreamTests(unittest.TestCase):
    def test_fast_import_stream_has_expected_commit_count(self):
        days = [dt.date(2025, 1, 2), dt.date(2025, 1, 3)]
        stream, count = customgraph.fast_import_stream(
            days, 3, "Test User", "test@example.com"
        )
        self.assertEqual(count, 6)
        self.assertEqual(stream.count(b"commit refs/heads/main\n"), 6)

    def test_identity_rejects_fast_import_line_breaks(self):
        with self.assertRaises(ValueError):
            customgraph.validate_identity("Bad\nname", "test@example.com")

    def test_identity_rejects_invalid_email(self):
        with self.assertRaises(ValueError):
            customgraph.validate_identity("Test User", "not-an-email")


if __name__ == "__main__":
    unittest.main()
