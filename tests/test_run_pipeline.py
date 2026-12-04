import importlib.util
import sys
from pathlib import Path
import unittest

TOOLS = Path(__file__).parents[1] / "tools"
sys.path.insert(0, str(TOOLS))

MODULE_PATH = TOOLS / "run_pipeline.py"
spec = importlib.util.spec_from_file_location("run_pipeline", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestPipeline(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
