import unittest
import os
from html.parser import HTMLParser

class TestWelcomePage(unittest.TestCase):
    def setUp(self):
        # Path to the index.html file
        self.filepath = os.path.join(os.path.dirname(__file__), 'index.html')

    def test_file_exists(self):
        """Test if index.html exists in the directory"""
        self.assertTrue(os.path.exists(self.filepath), "index.html does not exist")

    def test_html_content(self):
        """Test if the HTML file contains the correct welcome text and elements"""
        with open(self.filepath, 'r', encoding='utf-8') as f:
            content = f.read()

        # Check for essential parts of the HTML
        self.assertIn('<title>Welcome Page</title>', content)
        self.assertIn('<h1 id="welcome-message">Welcome to Our Platform!</h1>', content)
        self.assertIn('<a href="#" class="btn" id="explore-btn">Get Started</a>', content)

        # Simple structural check
        self.assertIn('<!DOCTYPE html>', content)
        self.assertIn('<html lang="en">', content)

if __name__ == '__main__':
    unittest.main()
