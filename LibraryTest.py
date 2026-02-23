import unittest

from Library import Library

class LibraryTest(unittest.TestCase):
    
    def test_borrow_once_successfully_decreases_inventory(self):
    
        library = Library(copies_available = 3)
        
        library.borrow()
        
        assert library.copies_available == 2
    
    def test_borrow_twice_successfully_decreases_inventory(self):
    
        library = Library(copies_available = 5)
        
        library.borrow()
        library.borrow()
        
        assert library.copies_available == 3

