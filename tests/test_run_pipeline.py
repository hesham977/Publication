import csv
import importlib.util
import sys
import tempfile
from pathlib import Path
import unittest

TOOLS = Path(__file__).parents[1] / "tools"
sys.path.insert(0, str(TOOLS))

MODULE_PATH = TOOLS / "run_pipeline.py"
spec = importlib.util.spec_from_file_location("run_pipeline", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def write_temp(text):
    handle = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8")
    handle.write(text)
    handle.close()
    return handle.name


class TestPipeline(unittest.TestCase):
    def test_read_valid_numeric_rows_accepts_valid_file(self):
        path = write_temp(
            "group,animal_id,parameter,value,unit\n"
            "Control,A1,Area,1.0,um2\n"
        )
        rows = module.read_valid_numeric_rows(path)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["unit"], "um2")

    def test_read_valid_numeric_rows_rejects_invalid_file(self):
        path = write_temp(
            "group,animal_id,parameter,value,unit\n"
            "Control,A1,Area,abc,um2\n"
        )
        with self.assertRaises(SystemExit):
            module.read_valid_numeric_rows(path)

    def test_animal_level_collapses_technical_replicates(self):
        rows = [
            {"group": "Control", "parameter": "Area", "animal_id": "A1", "unit": "um2", "value": 1.0},
            {"group": "Control", "parameter": "Area", "animal_id": "A1", "unit": "um2", "value": 3.0},
            {"group": "Control", "parameter": "Area", "animal_id": "A2", "unit": "um2", "value": 5.0},
        ]
        result = module.animal_level(rows)
        self.assertEqual(len(result), 2)
        a1 = [r for r in result if r["animal_id"] == "A1"][0]
        self.assertEqual(a1["technical_n"], 2)
        self.assertAlmostEqual(a1["animal_mean"], 2.0)

    def test_group_level_uses_biological_units(self):
        animal_rows = [
            {"group": "Control", "parameter": "Area", "animal_id": "A1", "unit": "um2", "technical_n": 2, "animal_mean": 2.0},
            {"group": "Control", "parameter": "Area", "animal_id": "A2", "unit": "um2", "technical_n": 2, "animal_mean": 6.0},
        ]
        result = module.group_level(animal_rows)
        self.assertEqual(result[0]["biological_n"], 2)
        self.assertAlmostEqual(result[0]["mean"], 4.0)

    def test_write_csv_creates_expected_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = str(Path(tmp) / "out.csv")
            rows = [{"group": "Control", "value": 1.0}]
            module.write_csv(path, ["group", "value"], rows)
            with open(path, newline="", encoding="utf-8") as handle:
                data = list(csv.DictReader(handle))
            self.assertEqual(data[0]["group"], "Control")
            self.assertEqual(data[0]["value"], "1.0")


if __name__ == "__main__":
    unittest.main()
