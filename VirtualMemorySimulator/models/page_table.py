class PageTableEntry:
    """
    Represents a single entry in the Page Table.
    """
    def __init__(self, frame_number=None, valid_bit=False):
        self.frame_number = frame_number
        self.valid_bit = valid_bit  # True if the page is currently in RAM
        self.reference_bit = False  # Set to True when the page is accessed

class PageTable:
    """
    Simulates the Page Table hardware/OS structure that maps Virtual Pages to Physical Frames.
    """
    def __init__(self, num_virtual_pages):
        # Initialize a page table where all virtual pages are initially on the disk (invalid)
        self.table = {page: PageTableEntry() for page in range(num_virtual_pages)}
        
    def check_page(self, page_number):
        """
        Demand Paging Simulation: Check if the page is in memory.
        Returns a tuple: (frame_number, is_page_fault)
        """
        entry = self.table.get(page_number)
        
        if entry is None:
            # Illegal access
            raise ValueError(f"Page {page_number} is out of bounds for the virtual memory space.")
            
        if entry.valid_bit:
            # Page Hit: It is mapped to a physical frame
            entry.reference_bit = True
            return entry.frame_number, False
        else:
            # Page Fault: It is not in RAM, needs to be fetched from disk
            return None, True
            
    def map_page_to_frame(self, page_number, frame_number):
        """
        When the OS brings a page into RAM, it logs the physical frame mapping.
        """
        entry = self.table[page_number]
        entry.frame_number = frame_number
        entry.valid_bit = True
        entry.reference_bit = True
        
    def invalidate_page(self, page_number):
        """
        When the Page Replacement Algorithm (LRU, FIFO, etc.) evicts a page,
        the OS marks its page table entry as invalid.
        """
        entry = self.table[page_number]
        entry.frame_number = None
        entry.valid_bit = False
        entry.reference_bit = False
        
    def display_valid_entries(self):
        """
        Helper method to look into the page table state.
        """
        print("\n--- Current Page Table State ---")
        for page, entry in self.table.items():
            if entry.valid_bit:
                print(f"Page {page} -> Frame {entry.frame_number} [Valid: {entry.valid_bit}, Ref: {entry.reference_bit}]")
