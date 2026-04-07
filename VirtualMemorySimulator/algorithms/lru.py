def lru_algorithm(pages, num_frames):
    """
    Simulates the Least Recently Used (LRU) page replacement algorithm.
    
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
        if page in memory:
            # Page Hit: update recent usage by moving it to the end of the list
            hits += 1
            memory.remove(page)
            memory.append(page)
        else:
            # Page Fault
            page_faults += 1
            if len(memory) < num_frames:
                # Still have space, just add
                memory.append(page)
            else:
                # Memory full, remove the least recently used (first element)
                memory.pop(0)
                memory.append(page)
                
        # Record state (for visualization/GUI)
        step_by_step_states.append(memory.copy())
        
    total_requests = len(pages)
    hit_ratio = (hits / total_requests) if total_requests > 0 else 0.0
    
    return {
        "page_faults": page_faults,
        "hit_ratio": hit_ratio,
        "step_by_step_states": step_by_step_states
    }
