def fifo_algorithm(pages, num_frames):
    """
    Simulates the First-In-First-Out (FIFO) page replacement algorithm.
    
    Args:
        pages (list): A list of page numbers (reference string).
        num_frames (int): The number of memory frames available.
        
    Returns:
        dict: A dictionary containing:
            - page_faults (int): Total number of page faults.
            - hit_ratio (float): The ratio of page hits to total page requests.
            - step_by_step_states (list): A list of memory states (lists) after each page request.
    """
    memory = []
    page_faults = 0
    hits = 0
    step_by_step_states = []
    
    for page in pages:
        # Check if page is already in memory (Page Hit)
        if page in memory:
            hits += 1
        else:
            # Page Fault occurs
            page_faults += 1
            
            # If memory has space, just add the page
            if len(memory) < num_frames:
                memory.append(page)
            else:
                # FIFO logic: Remove the oldest page (the first one added, which is at index 0)
                # and append the new page at the end.
                memory.pop(0)
                memory.append(page)
                
        # Record the current state of memory
        # We use memory.copy() so we don't accidentally modify older states later
        step_by_step_states.append(memory.copy())
        
    total_requests = len(pages)
    hit_ratio = (hits / total_requests) if total_requests > 0 else 0.0
    
    return {
        "page_faults": page_faults,
        "hit_ratio": hit_ratio,
        "step_by_step_states": step_by_step_states
    }
