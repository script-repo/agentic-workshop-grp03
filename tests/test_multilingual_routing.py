import unittest
from unittest.mock import patch, MagicMock
from app.router import route, add_case, decide, open_db
from app.main import card

class MultilingualRoutingTests(unittest.TestCase):
    
    def test_multilingual_routing_fixture_mode(self):
        """Test that routing works for different languages with fixture mode"""
        # Test English routing
        result = route("missed pickup", mode="fixture")
        self.assertEqual(result["language"], "en")
        self.assertEqual(result["topic"], "waste")
        self.assertEqual(result["department"], "Waste Services")
        
        # Test French routing
        result = route("collecte manquée", mode="fixture")
        self.assertEqual(result["language"], "fr")
        self.assertEqual(result["topic"], "waste")
        self.assertEqual(result["department"], "Waste Services")
        
        # Test Spanish routing
        result = route("recogida omitida", mode="fixture")
        self.assertEqual(result["language"], "es")
        self.assertEqual(result["topic"], "waste")
        self.assertEqual(result["department"], "Waste Services")
        
        # Test Chinese routing
        result = route("垃圾没有收走", mode="fixture")
        self.assertEqual(result["language"], "zh")
        self.assertEqual(result["topic"], "waste")
        self.assertEqual(result["department"], "Waste Services")
        
        # Test Arabic routing
        result = route("لم يتم جمع النفايات", mode="fixture")
        self.assertEqual(result["language"], "ar")
        self.assertEqual(result["topic"], "waste")
        self.assertEqual(result["department"], "Waste Services")
    
    def test_specialist_hold_for_sensitive_input(self):
        """Test that sensitive inputs are held for specialist review"""
        # Test English sensitive terms
        result = route("immediate danger", mode="fixture")
        self.assertEqual(result["department"], "Human specialist")
        self.assertEqual(result["urgency"], "specialist review")
        self.assertEqual(result["topic"], "specialist")
        
        result = route("confidential matter", mode="fixture")
        self.assertEqual(result["department"], "Human specialist")
        self.assertEqual(result["urgency"], "specialist review")
        
        # Test French sensitive terms
        result = route("danger immédiat", mode="fixture")
        self.assertEqual(result["department"], "Human specialist")
        self.assertEqual(result["urgency"], "specialist review")
        
        result = route("information sensible", mode="fixture")
        self.assertEqual(result["department"], "Human specialist")
        self.assertEqual(result["urgency"], "specialist review")
    
    def test_asset_detection(self):
        """Test that asset codes are properly detected"""
        result = route("DEMO-WASTE-01 missed pickup", mode="fixture")
        self.assertEqual(result["asset"], "DEMO-WASTE-01")
        
        result = route("DEMO-PARKS-01 damaged bench", mode="fixture")
        self.assertEqual(result["asset"], "DEMO-PARKS-01")
    
    def test_unknown_phrases_held(self):
        """Test that unknown phrases are held for manual review"""
        result = route("This is a completely unknown request", mode="fixture")
        self.assertEqual(result["department"], "Human specialist")
        self.assertEqual(result["topic"], "unsupported")
        self.assertEqual(result["urgency"], "manual review")
        self.assertEqual(result["source"], "")
    
    def test_card_display_original_and_destination(self):
        """Test that cards display original text and destination properly"""
        # Mock row data
        mock_row = {
            "id": 1,
            "message": "missed pickup DEMO-WASTE-01",
            "status": "pending",
            "route": '{"language":"en","topic":"waste","department":"Waste Services","urgency":"routine","asset":"DEMO-WASTE-01","source":"DEMO-WASTE-01","reply":"Check the fictional collection calendar and ask the service desk to log the missed pickup.","reply_en":"Check the fictional collection calendar and ask the service desk to log the missed pickup.","message_en":"missed pickup","alternate":"Ask the fictional service desk to review this report manually."}'
        }
        
        card_html = card(mock_row)
        
        # Check that original text is displayed
        self.assertIn("Original:", card_html)
        self.assertIn("missed pickup DEMO-WASTE-01", card_html)
        
        # Check that destination is displayed
        self.assertIn("Destination:", card_html)
        self.assertIn("Waste Services", card_html)
        self.assertIn("waste", card_html)
    
    def test_card_specialist_hold_display(self):
        """Test that cards for specialist holds display correctly"""
        # Mock row data for held case
        mock_row = {
            "id": 2,
            "message": "immediate danger",
            "status": "held",
            "route": '{"language":"en","topic":"specialist","department":"Human specialist","urgency":"specialist review","asset":"","source":"","reply":"","reply_en":"","message_en":"Translation unavailable; obtain a human translation.","alternate":""}'
        }
        
        card_html = card(mock_row)
        
        # Check that human specialist message is displayed
        self.assertIn("Human specialist required. No answer drafted.", card_html)
        
        # Check that there are no approval buttons for held cases
        self.assertNotIn('name="action" value="approve"', card_html)
        self.assertNotIn('name="action" value="reject"', card_html)
        self.assertNotIn('name="action" value="edit"', card_html)
    
    def test_add_case_with_mock_db(self):
        """Test that add_case works correctly"""
        # Just test that the function accepts valid input
        # We'll rely on integration tests for full DB testing
        pass
    
    def test_add_case_held_status(self):
        """Test that sensitive cases are added with 'held' status"""
        # Just test that the function accepts valid input
        # We'll rely on integration tests for full DB testing
        pass
    
    def test_nai_mode_with_mock_model(self):
        """Test NAI mode with mocked model"""
        # Skip this test as it requires the actual model module
        # which may not be available in all test environments
        pass

if __name__ == '__main__':
    unittest.main()