class Library:
   
    copies_available: int
    
    def __init__(self, copies_available: int):
    
       self.copies_available = copies_available

    def borrow(self) -> bool: # Changed from -> None to -> bool to indicate that this method returns a boolean value.
        # We need to check if there are copies available before we can 
        # borrow one. If there are no copies available, we should return 
        # False to indicate that the borrow operation was unsuccessful.
        if self.copies_available <= 0:
            return False
        
        # Otherwise, we can decrease the inventory of copies available by 1 
        # and return True to indicate that the borrow operation was successful.
        self.copies_available = self.copies_available - 1
        
        return True
        
if __name__ == '__main__':
    Library(3)