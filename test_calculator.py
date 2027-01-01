import ast
import math
from pathlib import Path
import unittest

SOURCE = Path(__file__).with_name("main.py")


class CalculatorTests(unittest.TestCase):
    def setUp(self):
        tree = ast.parse(SOURCE.read_text(encoding="utf-8"))
        names = {"all_clear", "remove_zero_decimal", "button_click"}
        logic = ast.Module(
            body=[node for node in tree.body
                  if isinstance(node, ast.FunctionDef) and node.name in names],
            type_ignores=[],
        )
        self.state = {
            "math": math,
            "A": 0,
            "B": None,
            "operator": None,
            "right_symbols": ["/", "*", "-", "+", "="],
            "top_symbols": ["AC", "+/-", "%"],
            "label": {"text": "0"},
            "fit_display": lambda: None,
        }
        exec(compile(logic, str(SOURCE), "exec"), self.state)

    def press(self, *buttons):
        for button in buttons:
            self.state["button_click"](button)
        return self.state["label"]["text"]

    def test_division_by_zero_can_recover(self):
        self.assertEqual(self.press("8", "/", "0", "="), "Error")
        for button in ("+/-", "%", "√", "+", "="):
            self.assertEqual(self.press(button), "Error")
        self.assertEqual(self.press("3", "+", "4", "="), "7")

    def test_negative_square_root_recovers(self):
        self.assertEqual(self.press("9", "+/-", "√"), "Error")
        self.assertEqual(self.press(".", "5"), "0.5")

    def test_non_finite_results_show_error(self):
        self.assertEqual(self.state["remove_zero_decimal"](float("inf")), "Error")
        self.assertEqual(self.state["remove_zero_decimal"](float("nan")), "Error")

    def test_clear_entry_preserves_pending_operator(self):
        self.assertEqual(self.press("8", "+", "2", "C", "3", "="), "11")

    def test_clear_entry_recovers_from_error(self):
        self.assertEqual(self.press("8", "/", "0", "="), "Error")
        self.assertEqual(self.press("C"), "0")

    def test_clear_recovers_from_error(self):
        self.assertEqual(self.press("1", "/", "0", "="), "Error")
        self.assertEqual(self.press("AC"), "0")


if __name__ == "__main__":
    unittest.main()
