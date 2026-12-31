import unittest

from core.safety_guard import check_input_safety
from core.eco_calculator import calculate_impact


class SafetyGuardTests(unittest.TestCase):
    def test_general_brake_question_is_not_an_emergency(self):
        result = check_input_safety("tormoz haqida ma'lumot")
        self.assertTrue(result["is_safe"])
        self.assertIsNone(result["hazard"])

    def test_brake_failure_is_critical(self):
        result = check_input_safety("tormoz ishlamayapti")
        self.assertFalse(result["is_safe"])
        self.assertEqual(result["hazard"]["severity"], "CRITICAL")

    def test_fuel_smell_is_critical(self):
        result = check_input_safety("benzin hidi")
        self.assertFalse(result["is_safe"])
        self.assertEqual(result["hazard"]["severity"], "CRITICAL")

    def test_unrelated_question_is_blocked(self):
        result = check_input_safety("Bugun ob-havo qanday?")
        self.assertFalse(result["is_safe"])
        self.assertTrue(result["blocked"])

    def test_empty_media_prompt_is_allowed_for_media_review(self):
        result = check_input_safety("", has_media=True)
        self.assertTrue(result["is_safe"])


class EcoCalculatorTests(unittest.TestCase):
    def test_unverified_estimates_are_not_invented(self):
        result = calculate_impact("HIGH", "petrol")
        self.assertFalse(result["estimate_available"])
        self.assertIsNone(result["repair_cost"])
        self.assertIsNone(result["extra_co2_kg"])
        self.assertIsNone(result["fuel_saved_percent"])
        self.assertIn("Not estimated", result["estimate_note"])


if __name__ == "__main__":
    unittest.main()
