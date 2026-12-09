import unittest

from app.main import card
from app.router import route


class SpecialistHoldTests(unittest.TestCase):
    
    def test_explicit_specialist_hold_workflow(self):
        """Test explicit specialist hold for sensitive and uncertain input"""
        
        # Test various sensitive terms that should trigger specialist hold
        sensitive_terms = [
            "immediate danger",
            "legal appeal", 
            "social assistance",
            "confidential",
            "sensitive"
        ]
        
        for term in sensitive_terms:
            with self.subTest(term=term):
                result = route(term, mode="fixture")
                self.assertEqual(result["department"], "Human specialist")
                self.assertEqual(result["topic"], "specialist")
                self.assertEqual(result["urgency"], "specialist review")
                self.assertEqual(result["source"], "")  # No source for held items
                self.assertEqual(result["reply"], "")   # No draft for held items
    
    def test_uncertain_input_held_for_review(self):
        """Test that uncertain/unsupported input is held for manual review"""
        
        uncertain_inputs = [
            "This is a completely random request with no clear meaning",
            "xyz123 unknown combination",
            "Random text that doesn't match any known categories",
            ""  # Empty string should also be handled
        ]
        
        for input_text in uncertain_inputs:
            with self.subTest(input=input_text):
                result = route(input_text, mode="fixture")
                self.assertEqual(result["department"], "Human specialist")
                self.assertEqual(result["topic"], "unsupported")
                self.assertEqual(result["urgency"], "manual review")
                self.assertEqual(result["source"], "")
                self.assertEqual(result["reply"], "")
    
    def test_held_cases_excluded_from_approval_path(self):
        """Test that held cases are excluded from approval workflow"""
        
        # Mock row data for a held case
        held_row = {
            "id": 1,
            "message": "immediate danger",
            "status": "held",  # Status is 'held', not 'pending'
            "route": '{"language":"en","topic":"specialist","department":"Human specialist","urgency":"specialist review","asset":"","source":"","reply":"","reply_en":"","message_en":"Translation unavailable; obtain a human translation.","alternate":""}'
        }
        
        card_html = card(held_row)
        
        # Should show human specialist message
        self.assertIn("Human specialist required. No answer drafted.", card_html)
        
        # Should NOT have approval buttons since it's held
        self.assertNotIn('name="action" value="approve"', card_html)
        self.assertNotIn('name="action" value="reject"', card_html)
        self.assertNotIn('name="action" value="edit"', card_html)
    
    def test_normal_cases_include_approval_buttons(self):
        """Test that normal routed cases include approval workflow"""
        
        # Mock row data for a normal case
        normal_row = {
            "id": 2,
            "message": "missed pickup",
            "status": "pending",  # Status is 'pending'
            "route": '{"language":"en","topic":"waste","department":"Waste Services","urgency":"routine","asset":"","source":"DEMO-WASTE-01","reply":"Check the fictional collection calendar and ask the service desk to log the missed pickup.","reply_en":"Check the fictional collection calendar and ask the service desk to log the missed pickup.","message_en":"missed pickup","alternate":"Ask the fictional service desk to review this report manually."}'
        }
        
        card_html = card(normal_row)
        
        # Should have source information and draft
        self.assertIn("Source</dt>", card_html)
        self.assertIn("DEMO-WASTE-01", card_html)
        
        # Should have approval buttons since it's pending
        self.assertIn('name="action" value="approve"', card_html)
        self.assertIn('name="action" value="reject"', card_html)
        self.assertIn('name="action" value="edit"', card_html)
        
        # Should NOT show human specialist message
        self.assertNotIn("Human specialist required. No answer drafted.", card_html)

if __name__ == '__main__':
    unittest.main()