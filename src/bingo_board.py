"""
Bingo board generation and manipulation functions.

This module contains functions for creating and managing bingo boards
from text items with customizable dimensions.
"""

import random
from typing import List, Tuple, Optional


def create_bingo_board(items: List[str], rows: int, cols: int) -> Tuple[Optional[List[List[str]]], Optional[str]]:
    """
    Create a bingo board with given items and dimensions.
    
    Args:
        items (List[str]): List of text items to place on the board
        rows (int): Number of rows for the bingo board
        cols (int): Number of columns for the bingo board
    
    Returns:
        Tuple[Optional[List[List[str]]], Optional[str]]: 
            - Board as 2D list if successful, None if error
            - Error message if failed, None if successful
    
    Raises:
        None: Function handles errors gracefully and returns error messages
    """
    total_cells = rows * cols
    
    # Check if we have enough items
    if len(items) < total_cells:
        return None, f"Not enough items! You need {total_cells} items but only have {len(items)}."
    
    # Create a copy of items and shuffle them to randomize the order
    shuffled_items = items.copy()
    random.shuffle(shuffled_items)
    
    # Take the first total_cells items from the shuffled list
    selected_items = shuffled_items[:total_cells]
    
    # Shuffle again to randomize the board layout
    random.shuffle(selected_items)
    
    # Create the board as a 2D list
    board = []
    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(selected_items[i * cols + j])
        board.append(row)
    
    return board, None


def validate_board_dimensions(rows: int, cols: int) -> bool:
    """
    Validate that board dimensions are within acceptable limits.
    
    Args:
        rows (int): Number of rows
        cols (int): Number of columns
    
    Returns:
        bool: True if dimensions are valid, False otherwise
    """
    return 2 <= rows <= 10 and 2 <= cols <= 10


def calculate_board_stats(items: List[str], rows: int, cols: int) -> dict:
    """
    Calculate statistics about the board and items.
    
    Args:
        items (List[str]): List of available items
        rows (int): Number of rows
        cols (int): Number of columns
    
    Returns:
        dict: Dictionary containing board statistics
    """
    total_cells = rows * cols
    return {
        'total_items': len(items),
        'total_cells': total_cells,
        'items_needed': total_cells,
        'excess_items': max(0, len(items) - total_cells),
        'missing_items': max(0, total_cells - len(items)),
        'has_enough_items': len(items) >= total_cells
    }