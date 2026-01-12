"""
Streamlit UI components for the bingo board generator.

This module contains reusable UI components and display functions
for the Streamlit application.
"""

import streamlit as st
import pandas as pd
from typing import List, Dict, Any


def display_file_stats(items: List[str]) -> None:
    """
    Display statistics about the uploaded file.
    
    Args:
        items (List[str]): List of bingo items from the file
    """
    if not items:
        return
    
    st.success(f"✅ Loaded {len(items)} items from your file!")


def display_item_preview(items: List[str], max_preview: int = 10) -> None:
    """
    Display a preview of the bingo items in an expandable section.
    
    Args:
        items (List[str]): List of bingo items
        max_preview (int): Maximum number of items to show in preview
    """
    with st.expander("👀 Preview items"):
        for i, item in enumerate(items[:max_preview], 1):
            st.write(f"{i}. {item}")
        
        if len(items) > max_preview:
            st.write(f"... and {len(items) - max_preview} more items")


def display_board_info(rows: int, cols: int, item_count: int) -> None:
    """
    Display information about the board dimensions and item requirements.
    
    Args:
        rows (int): Number of rows
        cols (int): Number of columns
        item_count (int): Number of available items
    """
    total_cells = rows * cols
    st.info(f"📋 Your board will have {total_cells} cells ({rows}×{cols})")
    
    # Warning if not enough items
    if item_count < total_cells:
        st.error(
            f"⚠️ Warning: You need {total_cells} items but only have {item_count}. "
            "Please add more items to your file or reduce the board size."
        )
    elif item_count > total_cells:
        st.warning(
            f"ℹ️ You have {item_count} items but only need {total_cells}. "
            "Extra items will be randomly excluded."
        )


def display_bingo_board(board: List[List[str]]) -> None:
    """
    Display the generated bingo board in a formatted table.
    
    Args:
        board (List[List[str]]): 2D list representing the bingo board
    """
    st.subheader("🎯 Your Bingo Board")
    
    # Create a DataFrame for better display
    df = pd.DataFrame(board)
    st.dataframe(df, use_container_width=True)


def create_dimension_inputs() -> tuple:
    """
    Create input widgets for board dimensions.
    
    Returns:
        tuple: (rows, cols) selected by the user
    """
    st.subheader("📐 Board Dimensions")
    col1, col2 = st.columns(2)
    
    with col1:
        rows = st.number_input("Number of rows", min_value=2, max_value=10, value=5)
    
    with col2:
        cols = st.number_input("Number of columns", min_value=2, max_value=10, value=5)
    
    return int(rows), int(cols)


def create_download_button(pdf_buffer, filename: str = "bingo_board.pdf") -> None:
    """
    Create a download button for the PDF file.
    
    Args:
        pdf_buffer: BytesIO buffer containing the PDF data
        filename (str): Name for the downloaded file
    """
    st.download_button(
        label="📥 Download as PDF",
        data=pdf_buffer.getvalue(),
        file_name=filename,
        mime="application/pdf",
        type="primary"
    )


def display_app_header() -> None:
    """Display the main application header and description."""
    st.title("🎯 Bingo Board Generator")
    st.write("Upload a text file with bingo items (one per line) and generate a custom bingo board!")


def display_error_message(message: str) -> None:
    """
    Display an error message to the user.
    
    Args:
        message (str): Error message to display
    """
    st.error(f"❌ {message}")


def display_success_message(message: str) -> None:
    """
    Display a success message to the user.
    
    Args:
        message (str): Success message to display
    """
    st.success(f"✅ {message}")