import importlib.util
from pathlib import Path
import unittest

MODULE_PATH = Path(__file__).parents[1] / "tools" / "analyze_histomorphometry.py"
spec = importlib.util.spec_from_file_location("analyze_histomorphometry", MODULE_PATH)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class TestHistomorphometryAnalysis(unittest.TestCase):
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


if __name__ == "__main__":
    unittest.main()
