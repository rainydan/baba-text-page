# Baba Text Page

A local web interface for converting text to animated GIFs in the style of "Baba is You", based on the library [baba-text](https://github.com/mojumi-alt/baba-text).

## Prerequisites

- Python 3.7+
- pip (Python package manager)
- venv (Python virtual environment)

On Ubuntu/Debian:
```bash
sudo apt install python3 python3-pip python3.12-venv
```

On macOS (with Homebrew):
```bash
brew install python3
```

On Windows, download from [python.org](https://www.python.org/downloads/)

## Setup

### 1. Create and activate virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

On Windows, use:
```bash
python3 -m venv venv
venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the server

```bash
python app.py
```

The server will start at `http://localhost:5000`

## Usage

1. Open your browser to `http://localhost:5000`
2. Enter text in the text area
3. Click "Generate GIF" to create an animated GIF
4. Download the result or generate another one

### Text Formatting

- Use `\n` for line breaks
- Use `\t` for tabs
- Words starting with an uppercase letter get solid backgrounds

### Examples

```
baba is You

baba is You rock is Sink
keke is Move
```

## Notes

- The first generation may take a moment as Python libraries are loaded
- The tool requires Pillow and other image processing libraries (installed via requirements.txt)
