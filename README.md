# Encryption and Decryption Python Project

A simple Python desktop application for learning basic encryption, encoding, and hashing concepts.

The project includes a clean Tkinter GUI and an optional command-line mode.

## Features

- Vigenere cipher encryption and decryption
- Base64 encoding and decoding
- SHA-256 hashing
- Simple desktop GUI using Tkinter
- Optional CLI mode
- No external Python packages required
- No automatic history saving

## Project Structure

```text
Decryption-Encryption-python/
  encryption_gui.py
  README.md
  requirements.txt
  run_gui.bat
  run_cli.bat
  .gitignore
  tests/
    test_crypto.py
```

## Requirements

- Python 3.10 or newer

Tkinter is included with most standard Python installations.

## Run the GUI

```powershell
python encryption_gui.py
```

On Windows, you can also double-click:

```text
run_gui.bat
```

## Run the CLI Version

```powershell
python encryption_gui.py --cli
```

On Windows, you can also double-click:

```text
run_cli.bat
```

## Run Tests

```powershell
python -m unittest discover -s tests
```


## Important Note

This project is for learning. Base64 is encoding, not real encryption. Vigenere is a classic educational cipher and should not be used for protecting sensitive data.
