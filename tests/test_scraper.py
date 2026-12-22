import unittest
from bs4 import BeautifulSoup

class ParserBasicsTest(unittest.TestCase):
    def test_extract_text_from_html(self):
        html = "<html><title>Demo</title><body><h1>Hello</h1></body></html>"
        soup = BeautifulSoup(html, "html.parser")
        self.assertEqual(soup.select_one("h1").get_text(strip=True), "Hello")
        self.assertEqual(soup.title.get_text(strip=True), "Demo")

if __name__ == "__main__":
    unittest.main()
