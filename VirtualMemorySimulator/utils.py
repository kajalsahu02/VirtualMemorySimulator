import random

def generate_reference_string(length=20, max_page=9):
    """
    Generates a random list of page requests (reference string).
    
    Args:
        length (int): Number of page requests.
        max_page (int): Maximum page number (e.g., 9 means pages 0-9).
        
    Returns:
        list: A reference string of page numbers.
    """
    return [random.randint(0, max_page) for _ in range(length)]
