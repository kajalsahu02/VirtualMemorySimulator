def optimal_algorithm(pages, num_frames):
    """
    Simulates the Optimal page replacement algorithm.
    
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
    
    for i, page in enumerate(pages):
        if page in memory:
            # Page Hit
            hits += 1
        else:
            # Page Fault
            page_faults += 1
            if len(memory) < num_frames:
                # Memory has space, append page
                memory.append(page)
            else:
                # Optimal algorithm: find the page that will not be used for the longest period of time
                farthest_time = -1
                page_to_replace = -1
                
                for mem_page in memory:
                    try:
                        # Find the first future occurrence of mem_page
                        # i + 1 is the next index in the reference string
                        time = pages[i+1:].index(mem_page)
                        if time > farthest_time:
                            farthest_time = time
                            page_to_replace = mem_page
                    except ValueError:
                        # mem_page is never used again in the future
                        page_to_replace = mem_page
                        break
                        
                # Replace the identified page with the new page
                memory.remove(page_to_replace)
                memory.append(page)
                
        # Record state
        step_by_step_states.append(memory.copy())
        
    total_requests = len(pages)
    hit_ratio = (hits / total_requests) if total_requests > 0 else 0.0
    
    return {
        "page_faults": page_faults,
        "hit_ratio": hit_ratio,
        "step_by_step_states": step_by_step_states
    }
