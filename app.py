import streamlit as st
from src.bingo_board import create_bingo_board, calculate_board_stats
from src.pdf_generator import generate_pdf
from src.file_handler import parse_uploaded_file, validate_items
from src.ui_components import (
    display_app_header, display_file_stats, display_item_preview,
    display_board_info, display_bingo_board, create_dimension_inputs,
    create_download_button, display_error_message
)


def main():
    """Main application function."""
    display_app_header()
    
    # File upload
    uploaded_file = st.file_uploader("Choose a text file", type="txt")
    
    if uploaded_file is not None:
        # Parse the uploaded file
        items = parse_uploaded_file(uploaded_file)
        
        if items is None:
            return
        
        # Validate items
        validation = validate_items(items)
        if not validation['valid']:
            display_error_message(validation['error'])
            return
        
        # Display file statistics
        display_file_stats(items)
        
        # Show preview of items
        display_item_preview(items)
        
        # Board dimensions
        rows, cols = create_dimension_inputs()
        
        # Calculate and display board statistics
        stats = calculate_board_stats(items, rows, cols)
        display_board_info(rows, cols, stats['total_items'])
        
        # Only show generate button if we have enough items
        if stats['has_enough_items']:
            # Generate board button
            if st.button("🎲 Generate Bingo Board", type="primary"):
                board, error = create_bingo_board(items, rows, cols)
                
                if error:
                    display_error_message(error)
                else:
                    # Display the board
                    display_bingo_board(board)
                    
                    # Generate PDF
                    try:
                        pdf_buffer = generate_pdf(board)
                        create_download_button(pdf_buffer)
                        
                        # Option to generate another board
                        if st.button("🎲 Generate Another Board"):
                            st.rerun()
                    
                    except Exception as e:
                        display_error_message(f"Failed to generate PDF: {str(e)}")


if __name__ == "__main__":
    main()