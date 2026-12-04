import importlib.util
import tempfile
from pathlib import Path
import unittest

MODULE_PATH = Path(__file__).parents[1] / "tools" / "validate_histomorphometry.py"
spec = importlib.util.spec_from_file_location("validate_histomorphometry", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def write_temp(text):
    handle = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8")
    handle.write(text)
    handle.close()
    return handle.name


class TestValidation(unittest.TestCase):
    def test_missing_required_column(self):
        path = write_temp("group,animal_id,value\nControl,A1,1.0\n")
        _, issues = module.validate_rows(path)
        self.assertTrue(any("Missing required columns" in x[2] for x in issues))

    def test_invalid_numeric_value(self):
        path = write_temp("group,animal_id,parameter,value,unit\nControl,A1,Area,abc,um2\n")
        _, issues = module.validate_rows(path)
        self.assertTrue(any("not numeric" in x[2] for x in issues))

    def test_non_finite_numeric_value(self):
        path = write_temp("group,animal_id,parameter,value,unit\nControl,A1,Area,nan,um2\n")
        _, issues = module.validate_rows(path)
        self.assertTrue(any("not finite" in x[2] for x in issues))

    def test_duplicate_rows_warn(self):
        path = write_temp(
            "group,animal_id,parameter,value,unit\n"
            "Control,A1,Area,1.0,um2\n"
            "Control,A1,Area,1.0,um2\n"
        )
        _, issues = module.validate_rows(path)
        self.assertTrue(any("identical rows" in x[2] for x in issues))

    def test_inconsistent_units_warn(self):
        path = write_temp(
            "group,animal_id,parameter,value,unit\n"
            "Control,A1,Area,1.0,um2\n"
            "Control,A2,Area,2.0,mm2\n"
        )
        _, issues = module.validate_rows(path)
        self.assertTrue(any("Inconsistent units" in x[2] for x in issues))

    def test_empty_identifiers_are_errors(self):
        path = write_temp("group,animal_id,parameter,value,unit\n,A1,Area,1.0,um2\n")
        _, issues = module.validate_rows(path)
        self.assertTrue(any("group is empty" in x[2] for x in issues))


if __name__ == "__main__":
    unittest.main()
