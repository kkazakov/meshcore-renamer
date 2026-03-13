# MeshCore Renamer

A simple script to rename a MeshCore device via serial connection.

## Usage

```bash
uv run python renamer.py
```

The script will:
1. List available serial ports
2. Prompt for the serial port (default: /dev/ttyACM0)
3. Prompt for the device name (default: My observer)
4. Set the device name
5. Verify and print the new name
6. Exit

## Requirements

Install dependencies:

```bash
uv pip install -r requirements.txt
```
