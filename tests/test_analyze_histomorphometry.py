import importlib.util
import io
import tempfile
from contextlib import redirect_stdout
from pathlib import Path
import unittest

MODULE_PATH = Path(__file__).parents[1] / "tools" / "analyze_histomorphometry.py"
spec = importlib.util.spec_from_file_location("analyze_histomorphometry", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def write_temp(text):
    handle = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8")
    handle.write(text)
    handle.close()
    return handle.name


class TestHistomorphometryAnalysis(unittest.TestCase):
    def test_read_rows_parses_valid_rows(self):
        path = write_temp(
            "group,animal_id,parameter,value\n"
            "Control,A1,Area,10.5\n"
        )
        rows = module.read_rows(path)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["animal_id"], "A1")
        self.assertAlmostEqual(rows[0]["value"], 10.5)

    def test_read_rows_skips_invalid_and_non_finite_values(self):
        path = write_temp(
            "group,animal_id,parameter,value\n"
            "Control,A1,Area,abc\n"
            "Control,A2,Area,nan\n"
            "Control,A3,Area,5\n"
        )
        rows = module.read_rows(path)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["animal_id"], "A3")

    def test_read_rows_requires_columns(self):
        path = write_temp("group,animal_id,value\nControl,A1,1\n")
        with self.assertRaises(SystemExit):
            module.read_rows(path)

    def test_technical_replicates_are_collapsed_by_animal(self):
        rows = [
            {"group": "Control", "animal_id": "A1", "parameter": "Area", "value": 10.0},
            {"group": "Control", "animal_id": "A1", "parameter": "Area", "value": 12.0},
            {"group": "Control", "animal_id": "A2", "parameter": "Area", "value": 20.0},
        ]
        result = module.animal_means(rows)
        self.assertEqual(len(result), 2)
        first = [r for r in result if r["animal_id"] == "A1"][0]
        self.assertEqual(first["technical_n"], 2)
        self.assertAlmostEqual(first["animal_mean"], 11.0)

    def test_parameters_are_kept_separate(self):
        rows = [
            {"group": "Control", "animal_id": "A1", "parameter": "Area", "value": 10.0},
            {"group": "Control", "animal_id": "A1", "parameter": "Thickness", "value": 5.0},
        ]
        result = module.animal_means(rows)
        self.assertEqual(len(result), 2)

    def test_summarize_prints_group_statistics(self):
        collapsed = [
            {"group": "Control", "parameter": "Area", "animal_id": "A1", "technical_n": 2, "animal_mean": 10.0},
            {"group": "Control", "parameter": "Area", "animal_id": "A2", "technical_n": 2, "animal_mean": 14.0},
        ]
        buffer = io.StringIO()
        with redirect_stdout(buffer):
            module.summarize(collapsed)
        out = buffer.getvalue()
        self.assertIn("biological_n", out)
        self.assertIn("Control,Area,2,12.0000", out)


if __name__ == "__main__":
    unittest.main()
