import unittest

from app.main import card
from app.router import route


class SourceRoutingTests(unittest.TestCase):
    
    def test_source_backed_routing_with_fixture_mode(self):
        """Test source-backed routing with fixture mode matches expected departments"""
        
        # Test waste collection routing
        result = route("missed pickup", mode="fixture")
        self.assertEqual(result["department"], "Waste Services")
        self.assertEqual(result["source"], "DEMO-WASTE-01")
        self.assertTrue(len(result["reply"]) > 0)  # Should have a reply
        
        # Test parks routing
        result = route("damaged bench", mode="fixture")
        self.assertEqual(result["department"], "Parks Services")
        self.assertEqual(result["source"], "DEMO-PARKS-01")
        self.assertTrue(len(result["reply"]) > 0)
        
        # Test permits routing
        result = route("permit checklist", mode="fixture")
        self.assertEqual(result["department"], "Permit Desk")
        self.assertEqual(result["source"], "DEMO-PERMIT-01")
        self.assertTrue(len(result["reply"]) > 0)
        
        # Test tax routing
        result = route("tax notice copy", mode="fixture")
        self.assertEqual(result["department"], "Revenue Services")
        self.assertEqual(result["source"], "DEMO-TAX-01")
        self.assertTrue(len(result["reply"]) > 0)
    
    def test_all_languages_map_to_correct_departments(self):
        """Test that all supported languages route to correct departments"""
        
        # Waste services in all languages
        waste_cases = [
            ("en", "missed pickup", "Waste Services"),
            ("fr", "collecte manquée", "Waste Services"),
            ("es", "recogida omitida", "Waste Services"),
            ("zh", "垃圾没有收走", "Waste Services"),
            ("ar", "لم يتم جمع النفايات", "Waste Services")
        ]
        
        for lang, message, expected_dept in waste_cases:
            with self.subTest(language=lang):
                result = route(message, mode="fixture")
                self.assertEqual(result["department"], expected_dept)
                self.assertEqual(result["topic"], "waste")
                self.assertEqual(result["source"], "DEMO-WASTE-01")
    
    def test_source_mapping_in_card_display(self):
        """Test that card displays source information correctly"""
        
        # Mock row data with source mapping
        mock_row = {
            "id": 1,
            "message": "missed pickup",
            "status": "pending",
            "route": '{"language":"en","topic":"waste","department":"Waste Services","urgency":"routine","asset":"","source":"DEMO-WASTE-01","reply":"Check the fictional collection calendar and ask the service desk to log the missed pickup.","reply_en":"Check the fictional collection calendar and ask the service desk to log the missed pickup.","message_en":"missed pickup","alternate":"Ask the fictional service desk to review this report manually."}'
        }
        
        card_html = card(mock_row)
        
        # Check that source information is in the draft section
        self.assertIn("DEMO-WASTE-01", card_html)
        self.assertIn("Source</dt>", card_html)
        self.assertIn("Suggested reply</dt>", card_html)
    
    def test_synthetic_data_handling_with_assets(self):
        """Test that synthetic data with demo assets is handled properly"""
        
        # Test with asset code
        result = route("DEMO-WASTE-01 missed pickup", mode="fixture")
        self.assertEqual(result["asset"], "DEMO-WASTE-01")
        self.assertEqual(result["department"], "Waste Services")
        self.assertEqual(result["topic"], "waste")
        
        # Test with different asset code
        result = route("DEMO-PARKS-01 damaged bench", mode="fixture")
        self.assertEqual(result["asset"], "DEMO-PARKS-01")
        self.assertEqual(result["department"], "Parks Services")
        self.assertEqual(result["topic"], "parks")

if __name__ == '__main__':
    unittest.main()