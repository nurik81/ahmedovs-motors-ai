import unittest

from core.safety_guard import check_input_safety
from core.eco_calculator import calculate_impact
from core.agent_brain import _validate_simulator_challenge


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



    def test_simulator_accepts_valid_challenge(self):
        data = {
            "scenario": "A vehicle has an intermittent starting issue.",
            "options": ["Weak battery", "Worn tyre", "Low washer fluid", "Broken mirror"],
            "correct_index": 0,
            "mechanic_explanation": "A qualified instructor should verify battery condition safely."
        }
        result = _validate_simulator_challenge(data)
        self.assertEqual(result["correct_index"], 0)
        self.assertEqual(len(result["options"]), 4)

    def test_simulator_rejects_invalid_answer_index(self):
        data = {
            "scenario": "A vehicle has an intermittent starting issue.",
            "options": ["A", "B", "C", "D"],
            "correct_index": 7,
            "mechanic_explanation": "Ask an instructor to verify the cause."
        }
        with self.assertRaises(ValueError):
            _validate_simulator_challenge(data)



    def test_simulator_rejects_duplicate_options(self):
        data = {
            "scenario": "A vehicle has an intermittent starting issue.",
            "options": ["Weak battery", "Weak battery", "Low washer fluid", "Broken mirror"],
            "correct_index": 0,
            "mechanic_explanation": "A qualified instructor should verify the cause."
        }
        with self.assertRaises(ValueError):
            _validate_simulator_challenge(data)

    def test_simulator_rejects_boolean_answer_index(self):
        data = {
            "scenario": "A vehicle has an intermittent starting issue.",
            "options": ["A", "B", "C", "D"],
            "correct_index": True,
            "mechanic_explanation": "A qualified instructor should verify the cause."
        }
        with self.assertRaises(ValueError):
            _validate_simulator_challenge(data)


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
