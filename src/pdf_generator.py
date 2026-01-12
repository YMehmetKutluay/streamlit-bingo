"""
PDF generation functionality for bingo boards.

This module handles the creation of PDF documents from bingo board data,
including text formatting, layout optimization, and single-page fitting.
"""

from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph
from reportlab.lib import colors
from reportlab.lib.units import inch
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
import io
from typing import List, BinaryIO


def get_font_size(text: str, cell_height: float) -> int:
    """
    Determine appropriate font size based on text length and available cell height.
    
    Args:
        text (str): The text content to be displayed
        cell_height (float): Available height for the cell in points
    
    Returns:
        int: Appropriate font size in points
    """
    base_size = min(int(cell_height * 0.15), 12)  # Scale with cell height, max 12pt
    
    if len(text) <= 15:
        return max(base_size, 8)
    elif len(text) <= 30:
        return max(base_size - 1, 7)
    elif len(text) <= 50:
        return max(base_size - 2, 6)
    else:
        return max(base_size - 3, 5)


def create_cell_style(font_size: int) -> ParagraphStyle:
    """
    Create a paragraph style for bingo board cells.
    
    Args:
        font_size (int): Font size in points
    
    Returns:
        ParagraphStyle: Configured style for the cell
    """
    styles = getSampleStyleSheet()
    
    return ParagraphStyle(
        'BingoCellItem',
        parent=styles['Normal'],
        fontSize=font_size,
        leading=font_size + 1,
        alignment=TA_CENTER,
        spaceAfter=0,
        spaceBefore=0,
        leftIndent=2,
        rightIndent=2,
        wordWrap='LTR'
    )


def calculate_cell_dimensions(rows: int, cols: int) -> tuple:
    """
    Calculate optimal cell dimensions for the given board size.
    
    Args:
        rows (int): Number of rows in the board
        cols (int): Number of columns in the board
    
    Returns:
        tuple: (cell_width, cell_height) in points
    """
    # Calculate available space with smaller margins
    page_width = letter[0] - 1 * inch  # 0.5 inch margin on each side
    page_height = letter[1] - 1 * inch  # 0.5 inch margin on top and bottom
    
    cell_width = page_width / cols
    cell_height = page_height / rows
    
    # Ensure cell height doesn't exceed what fits on one page
    max_cell_height = (page_height - 0.5 * inch) / rows  # Extra buffer
    cell_height = min(cell_height, max_cell_height)
    
    return cell_width, cell_height


def create_table_data(board: List[List[str]], cell_height: float) -> List[List[Paragraph]]:
    """
    Convert board text data to formatted Paragraph objects for PDF generation.
    
    Args:
        board (List[List[str]]): 2D list representing the bingo board
        cell_height (float): Height of each cell in points
    
    Returns:
        List[List[Paragraph]]: 2D list of formatted Paragraph objects
    """
    table_data = []
    
    for row in board:
        paragraph_row = []
        for item in row:
            # Adjust font size based on text length and available space
            font_size = get_font_size(item, cell_height)
            
            # Create a custom style for this cell
            cell_style = create_cell_style(font_size)
            
            # Create paragraph with text wrapping
            paragraph = Paragraph(item, cell_style)
            paragraph_row.append(paragraph)
        table_data.append(paragraph_row)
    
    return table_data


def generate_pdf(board: List[List[str]], filename: str = "bingo_board.pdf") -> BinaryIO:
    """
    Generate a PDF of the bingo board with proper text wrapping that fits on one page.
    
    Args:
        board (List[List[str]]): 2D list representing the bingo board
        filename (str): Name for the PDF file (used for metadata)
    
    Returns:
        BinaryIO: BytesIO buffer containing the PDF data
    
    Raises:
        Exception: If PDF generation fails
    """
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(
        buffer, 
        pagesize=letter, 
        topMargin=0.5*inch, 
        bottomMargin=0.5*inch,
        leftMargin=0.5*inch, 
        rightMargin=0.5*inch
    )
    
    # Calculate cell dimensions
    rows = len(board)
    cols = len(board[0]) if board else 0
    
    if rows == 0 or cols == 0:
        raise ValueError("Board cannot be empty")
    
    cell_width, cell_height = calculate_cell_dimensions(rows, cols)
    
    # Convert text items to Paragraph objects for better text handling
    table_data = create_table_data(board, cell_height)
    
    # Create table with calculated dimensions
    table = Table(
        table_data, 
        colWidths=[cell_width] * cols, 
        rowHeights=[cell_height] * rows
    )
    
    # Style the table with minimal padding to maximize space usage
    padding = max(2, int(cell_height * 0.05))  # Scale padding with cell size
    
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.white),
        ('TEXTCOLOR', (0, 0), (-1, -1), colors.black),
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), padding),
        ('TOPPADDING', (0, 0), (-1, -1), padding),
        ('LEFTPADDING', (0, 0), (-1, -1), padding),
        ('RIGHTPADDING', (0, 0), (-1, -1), padding),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
    ]))
    
    # Build PDF
    elements = [table]
    doc.build(elements)
    
    buffer.seek(0)
    return buffer