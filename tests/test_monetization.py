import unittest
from project_midas.agents.affiliate_manager import AffiliateManager
from project_midas.agents.writer_core import Writer

class TestMonetization(unittest.TestCase):

    def setUp(self):
        self.affiliate_manager = AffiliateManager()
        self.writer = Writer(self.affiliate_manager)

    def test_affiliate_manager_products(self):
        products = self.affiliate_manager.get_products()
        self.assertIn('Jasper AI', products)
        self.assertEqual(products['Jasper AI'], 'https://jasper.ai?fpr=midas')

    def test_writer_inserts_links(self):
        raw_text = "I really love using Jasper AI for writing content. It's better than manual writing."
        expected_text = "I really love using [Jasper AI](https://jasper.ai?fpr=midas) for writing content. It's better than manual writing."

        modified_text, inserted = self.writer.generate_post(raw_text)

        self.assertEqual(modified_text, expected_text)
        self.assertIn('https://jasper.ai?fpr=midas', inserted)
        self.assertEqual(len(inserted), 1)

    def test_writer_inserts_multiple_links(self):
        raw_text = "Tools like Jasper AI and SEMrush are essential."

        modified_text, inserted = self.writer.generate_post(raw_text)

        self.assertIn("[Jasper AI](https://jasper.ai?fpr=midas)", modified_text)
        self.assertIn("[SEMrush](https://semrush.com/partner/midas)", modified_text)
        self.assertEqual(len(inserted), 2)

    def test_writer_single_insertion_policy(self):
        # Test that it only replaces the first occurrence (as per implementation decision)
        raw_text = "Jasper AI is great. I use Jasper AI every day."
        expected_text = "Jasper AI is great. I use [Jasper AI](https://jasper.ai?fpr=midas) every day."
        # Wait, my implementation uses .replace(..., 1). replace() works from left to right.
        # So it should be "[Jasper AI](...) is great. I use Jasper AI every day."
        expected_text_corrected = "[Jasper AI](https://jasper.ai?fpr=midas) is great. I use Jasper AI every day."

        modified_text, inserted = self.writer.generate_post(raw_text)

        self.assertEqual(modified_text, expected_text_corrected)
        self.assertEqual(len(inserted), 1)

    def test_no_insertion_if_no_match(self):
        raw_text = "I like apples and oranges."
        modified_text, inserted = self.writer.generate_post(raw_text)
        self.assertEqual(modified_text, raw_text)
        self.assertEqual(len(inserted), 0)

    def test_partial_word_match(self):
        # "Jasper" should not match "Jasperian" if "Jasper" was a product
        # Let's add a dummy product for this test
        self.affiliate_manager.add_product('TestKey', 'http://test.com')

        raw_text = "This is a TestKeypad for input."
        modified_text, inserted = self.writer.generate_post(raw_text)

        # Should not modify because "TestKey" is inside "TestKeypad"
        self.assertEqual(modified_text, raw_text)
        self.assertEqual(len(inserted), 0)

        # But should match exact word
        raw_text_2 = "Use this TestKey."
        modified_text_2, inserted_2 = self.writer.generate_post(raw_text_2)
        self.assertIn("[TestKey](http://test.com)", modified_text_2)
        self.assertEqual(len(inserted_2), 1)

if __name__ == '__main__':
    unittest.main()
