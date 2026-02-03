
# FM TUI - Terminal File Manager

A cross-platform terminal-based file manager built with Python and Textual, designed to enhance standard file management operations.

## 🎯 Project Goals

Create a feature-rich, cross-platform utility for managing files with an intuitive terminal interface. Future enhancements include:

- **File Operations**: Create, format, delete, modify, and convert files
- **Access Control**: User-friendly interface for permission management
- **Storage Monitoring**: View disk space usage and system information

## 📋 Features

- Cross-platform support (Windows, Linux, macOS)
- Terminal UI with DataTable navigation
- File and folder browsing with sorting
- Color-coded display (files, folders, system items)
- File size formatting (bytes, KB, MB, GB)
- Last modified date tracking
- Error handling for permission issues

## 🎮 Controls

| Key | Action |
|-----|--------|
| `q` or `Ctrl+q`| Quit |
| `Backspace` | Go up one directory |
| `Enter` | Open selected folder |
| `arrow up` | Select the line above |
| `arrow down` | Select the line below |

## 📁 Project Structure

```
fm_tui/
├── tui.py          # Main application and UI
├── row.py          # File metadata handling
├── formatrow.py    # Output formatting
└── README.md       # This file
```

## 🛠️ Requirements

- Python 3.10+
- textual
- rich

## 🚀 Usage

```bash
python tui.py
```
