# Project Structure

The project is organized into the following modules:

- **app.py** - Main Streamlit application entry point
- **src/** - Source code modules
  - **bingo_board.py** - Board generation and validation logic
  - **pdf_generator.py** - PDF creation and formatting
  - **file_handler.py** - File upload and parsing utilities
  - **ui_components.py** - Reusable Streamlit UI components

## Features

- Upload a text file with bingo items (one per line)
- Choose custom board dimensions (2x2 to 10x10)
- Randomly generates bingo boards from your items
- Download boards as PDF files
- Warns when there are insufficient items for the board size
- Handles excess items by random selection

## Installation & Usage

### Option 1: Docker (Recommended)

1. Build and run with Docker Compose:
```bash
docker-compose up --build
```

2. Open your browser to http://localhost:8501

### Option 2: Local Python Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Run the Streamlit app:
```bash
streamlit run app.py
```

3. Open your browser to the provided URL (usually http://localhost:8501)

3. Upload a text file with your bingo items (one item per line)

4. Choose your desired board dimensions

5. Generate and download your bingo board as a PDF

## Sample File

A `sample_items.txt` file is included with example bingo items for testing.

## Requirements

- Python 3.7+
- Streamlit
- Pandas
- ReportLab

## Docker Commands

- **Start the app**: `docker-compose up`
- **Start in background**: `docker-compose up -d`
- **Rebuild and start**: `docker-compose up --build`
- **Stop the app**: `docker-compose down`
- **View logs**: `docker-compose logs -f`

## Docker Features

- **Cross-platform compatibility**: Runs on Windows, macOS, and Linux
- **Isolated environment**: No need to install Python or dependencies locally
- **Easy deployment**: Single command to get everything running
- **Persistent uploads**: Volume mapping for file uploads
- **Health checks**: Built-in container health monitoring