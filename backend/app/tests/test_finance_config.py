"""The DOE-25 config: every line of the form is read in the newest configured year."""
import unittest
from collections import defaultdict

from app.etl import finance
from app.etl.core import load_config


class FinanceConfigTest(unittest.TestCase):
    def test_lines_limited_to_years_cover_the_newest_year(self):
        """An entry's year list has to be extended when year_end is raised. Its line would otherwise be
        skipped without a warning: FY2026 first loaded with no adequacy aid."""
        config = load_config(finance.CONFIG)
        newest = config["file_settings"]["year_end"]
        for name, (section, _, _) in finance.STATEMENTS.items():
            accounts = defaultdict(set)
            for entry in config[section][f"{name}_entry_type"]:
                years = entry[7] if len(entry) > 7 else range(newest + 1)
                accounts[(entry[1].lower(), entry[4])].update(years)
            for (title, account), years in accounts.items():
                # An account no longer on the form ended years ago; one read last year has to be read this year
                if newest - 1 in years:
                    with self.subTest(statement=name, line=title, account=account):
                        self.assertIn(newest, years)


if __name__ == "__main__":
    unittest.main()
