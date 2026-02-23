class Library:
   
    copies_available: int
    
    def __init__(self, copies_available: int):
    
       self.copies_available = copies_available

    def borrow(self) -> None:
        
        self.copies_available = self.copies_available - 1
        
        return True
        
if __name__ == '__main__':
    Library(3)