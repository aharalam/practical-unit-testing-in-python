import unittest

from Library import Library

class LibraryTest(unittest.TestCase):
    
    def test_borrow_decreases_inventory(self):
    
        library = Library(copies_available = 3)
        
        result = library.borrow()
        
        assert library.copies_available == 2
        assert result == True