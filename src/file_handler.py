"""
File handling utilities for the bingo board generator.

This module provides functions for reading and processing text files
containing bingo board items.
"""

from typing import List, Optional
import streamlit as st


def parse_uploaded_file(uploaded_file) -> Optional[List[str]]:
    """
    Parse an uploaded text file and extract bingo items.
    
    Args:
        uploaded_file: Streamlit uploaded file object
    
    Returns:
        Optional[List[str]]: List of items if successful, None if failed
    
    Raises:
        UnicodeDecodeError: If file cannot be decoded as UTF-8
        Exception: For other file reading errors
    """
    try:
        content = uploaded_file.read().decode("utf-8")
        items = [line.strip() for line in content.split('\n') if line.strip()]
        return items
    except UnicodeDecodeError:
        st.error("Error: File must be a valid UTF-8 text file.")
        return None
    except Exception as e:
        st.error(f"Error reading file: {str(e)}")
        return None


def validate_items(items: List[str]) -> dict:
    """
    Validate the list of bingo items and return statistics.
    
    Args:
        items (List[str]): List of bingo items
    
    Returns:
        dict: Validation results and statistics
    """
    if not items:
        return {
            'valid': False,
            'error': 'No valid items found in file',
            'item_count': 0,
            'empty_lines': 0,
            'max_length': 0,
            'min_length': 0
        }
    
    # Calculate statistics
    lengths = [len(item) for item in items]
    
    return {
        'valid': True,
        'error': None,
        'item_count': len(items),
        'max_length': max(lengths),
        'min_length': min(lengths),
        'average_length': sum(lengths) / len(lengths)
    }


def preview_items(items: List[str], max_preview: int = 10) -> dict:
    """
    Create a preview of items for display purposes.
    
    Args:
        items (List[str]): List of all items
        max_preview (int): Maximum number of items to show in preview
    
    Returns:
        dict: Preview information including items and counts
    """
    preview_items = items[:max_preview]
    remaining_count = max(0, len(items) - max_preview)
    
    return {
        'preview_items': preview_items,
        'remaining_count': remaining_count,
        'total_count': len(items),
        'showing_all': len(items) <= max_preview
    }