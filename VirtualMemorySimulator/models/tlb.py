class TLB:
    """
    Simulates the Translation Lookaside Buffer (TLB), 
    a specialized hardware cache that stores recent page-to-frame mappings.
    """
    def __init__(self, size=4):
        # The TLB is typically very small. Defaulting to 4 entries for simulation.
        self.size = size
        self.cache = []  # List of dictionaries: {"page": page_num, "frame": frame_num}
        self.hits = 0
        self.misses = 0

    def lookup(self, page_number):
        """
        Check if the requested page's frame is stored in the TLB cache.
        Returns the frame_number on TLB Hit, or None on TLB Miss.
        """
        for entry in self.cache:
            if entry["page"] == page_number:
                self.hits += 1
                return entry["frame"]
                
        self.misses += 1
        return None
        
    def add_entry(self, page_number, frame_number):
        """
        Adds a mapping to the TLB after a Page Table lookup.
        If the TLB is full, it evicts the oldest entry (FIFO replacement).
        """
        # If it's somehow already in the TLB, just update the frame
        for entry in self.cache:
            if entry["page"] == page_number:
                entry["frame"] = frame_number
                return
                
        # If TLB is full, remove the oldest entry (First-In-First-Out for simplicity here)
        if len(self.cache) >= self.size:
            self.cache.pop(0)
            
        self.cache.append({"page": page_number, "frame": frame_number})
        
    def invalidate(self, page_number):
        """
        When a page is evicted from RAM (by FIFO/LRU/Optimal algorithms),
        we MUST also remove it from the TLB to prevent stale mappings.
        """
        for i, entry in enumerate(self.cache):
            if entry["page"] == page_number:
                self.cache.pop(i)
                break
                
    def get_hit_ratio(self):
        """
        Calculates how effective the TLB cache is being.
        """
        total_requests = self.hits + self.misses
        if total_requests == 0:
            return 0.0
        return self.hits / total_requests

    def reset_stats(self):
        """
        Reset counters for a new simulation run.
        """
        self.hits = 0
        self.misses = 0
        self.cache.clear()
