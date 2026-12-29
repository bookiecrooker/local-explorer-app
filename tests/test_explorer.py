import unittest
from src.explorer import list_local_files

class TestExplorer(unittest.TestCase):
    def test_list_local_files(self):
        # Testfall für die Platzhalter-Funktion
        result = list_local_files('/tmp/test_dir')
        self.assertIsInstance(result, list)

if __name__ == '__main__':
    unittest.main()