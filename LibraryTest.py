import unittest

from Library import Library

class LibraryTest(unittest.TestCase):
    
    # This test checks that the borrow method decreases the inventory 
    # of copies available by 1 and returns True when there are copies 
    # available.
    def test_borrow_decreases_inventory(self):
    
        library = Library(copies_available = 3)
        
        result = library.borrow()
        
        assert library.copies_available == 2
        assert result == True
    
    # This test checks that the borrow method does not decrease the 
    # inventory below zero. It should return False when there are no 
    # copies available.
    def test_borrow_does_not_decrease_inventory_below_zero(self):
        library = Library(copies_available = 0)
        
        result = library.borrow()
        
        assert library.copies_available == 0
        assert result == False
    
    # This test checks that the borrow method can be called multiple times
    # and that it correctly updates the inventory and return values each time.
    def test_borrow_multiple_times(self):
        library = Library(copies_available = 2)
        
        result1 = library.borrow()
        result2 = library.borrow()
        result3 = library.borrow()
        
        assert library.copies_available == 0
        assert result1 == True
        assert result2 == True
        assert result3 == False
    
    # This test checks that the borrow method can handle negative copies available
    # and that it does not decrease the inventory or return True in this case.
    def test_borrow_with_negative_copies(self):
        library = Library(copies_available = -1)
        
        result = library.borrow()
        
        assert library.copies_available == -1
        assert result == False
    
    # This test checks that the borrow method can handle a large number of copies 
    # available and that it correctly decreases the inventory and returns True when 
    # there are copies available.
    def test_borrow_with_large_number_of_copies(self):
        library = Library(copies_available = 1000)
        
        result = library.borrow()
        
        assert library.copies_available == 999
        assert result == True
    
    # This test checks that the borrow method can be called when there is only one copy available 
    # and that it correctly decreases the inventory and returns True on the first call, and 
    # then does not decrease the inventory or return True on the second call.
    def test_borrow_with_one_copy(self):
        library = Library(copies_available = 1)
        
        result1 = library.borrow()
        result2 = library.borrow()
        
        assert library.copies_available == 0
        assert result1 == True
        assert result2 == False