# YT-Search: Algorithm-Free YouTube Terminal and GUI Browser 🚀

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Cross-Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)](https://github.com/kunalnano/yt-search)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

> **YouTube as it should be**: A library, not an engagement trap. Pure search results sorted by actual view count, no algorithmic manipulation.

## 🎯 Features

- **No Algorithm**: Results sorted by actual view count, not "engagement"
- **No Tracking**: No personalization, no bubble, no manipulation
- **No Autoplay**: You choose what to watch
- **Pure Search**: See what's actually popular, not what YouTube wants you to see
- **Clickable URLs**: Modern terminal hyperlink support
- **GUI Mode**: Simple graphical user interface (cross-platform)
- **Clean UI**: Retro terminal aesthetic with color-coded results
- **Cross-Platform**: Works on Windows, macOS, and Linux

## 📦 Installation

### Quick Install (All Platforms)

```bash
pip install git+https://github.com/kunalnano/yt-search.git
```

### Platform-Specific Instructions

<details>
<summary><b>🪟 Windows (PowerShell/CMD)</b></summary>

1. **Install Python 3.7+** from [python.org](https://www.python.org/downloads/)
   - ✅ Make sure to check "Add Python to PATH" during installation

2. **Open PowerShell or Command Prompt** and run:
   ```powershell
   pip install git+https://github.com/kunalnano/yt-search.git
   ```

3. **Verify Installation**:
   ```powershell
   yt-search --version
   ```

**Troubleshooting Windows:**
- If `yt-search` command not found, restart PowerShell/CMD
- If colors don't work, use Windows Terminal (recommended) or update to Windows 10+
- For GUI mode, tkinter comes pre-installed with Python from python.org

</details>

<details>
<summary><b>🍎 macOS (Terminal)</b></summary>

1. **Install Python 3.7+** (if not already installed):
   ```bash
   brew install python3
   ```

2. **Install yt-search**:
   ```bash
   pip3 install git+https://github.com/kunalnano/yt-search.git
   ```

3. **Verify Installation**:
   ```bash
   yt-search --version
   ```

</details>

<details>
<summary><b>🐧 Linux (Terminal)</b></summary>

1. **Install Python 3.7+** (usually pre-installed):
   ```bash
   sudo apt update && sudo apt install python3 python3-pip  # Ubuntu/Debian
   # OR
   sudo dnf install python3 python3-pip  # Fedora
   ```

2. **Install yt-search**:
   ```bash
   pip3 install git+https://github.com/kunalnano/yt-search.git
   ```

3. **For GUI support**, install tkinter:
   ```bash
   sudo apt install python3-tk  # Ubuntu/Debian
   # OR
   sudo dnf install python3-tkinter  # Fedora
   ```

</details>

### Manual Installation (Development)

```bash
# Clone the repository
git clone https://github.com/kunalnano/yt-search.git
cd yt-search

# Install in development mode
pip install -e .
```

## 🚀 Quick Start

<<<<<<< HEAD
### GUI Mode (macOS)

To launch the graphical interface, run the following command in your terminal:

```bash
yt-search --gui
```

Once the GUI is open, you can search for videos and then click the "Create Playlist from Results" button to create a playlist from all the videos in the search results.

### Command-Line Mode
=======
### Command-Line Mode (All Platforms)
>>>>>>> 0072947 (feat: Add full Windows/Linux cross-platform support)

```bash
# Direct search from command line
yt-search "python tutorial"

# Search with options
yt-search "react hooks" --max 10 --sort views

# Interactive mode
yt-search

# Short alias
yts "machine learning"
```

### GUI Mode (All Platforms)

Launch the graphical interface:

```bash
yt-search --gui
```

**Note:** GUI requires tkinter (included with Python on Windows/macOS, may need installation on Linux)

## 📖 Usage

### Interactive Mode Commands

| Command | Alias | Description |
|---------|-------|-------------|
| `search <query>` | `s` | Search YouTube |
| `open <number>` | `o` | Open video in browser |
| `url <number>` | `u` | Copy video URL |
| `info <number>` | `i` | Show video details |
| `playlist <numbers>` | `p` | Create a playlist from the specified videos (e.g., 1,3,5-8) |
| `help` | `h` | Show help |
| `quit` | `q` | Exit |

### Command-Line Options

```bash
yt-search --help

Options:
  -n, --max-results N    Maximum results (default: 20)
  -s, --sort METHOD      Sort by: views, date, relevance (default: views)
  -i, --interactive      Force interactive mode
  --gui                  Launch GUI application
  -v, --version          Show version
```

## 🛠️ Development

### Requirements

- Python 3.7+
- No external dependencies! Uses only standard library

### Building Platform-Specific Apps

<details>
<summary><b>macOS Application Bundle</b></summary>

Build a standalone `.app` for macOS:

```bash
python3 setup.py py2app
```

This creates `yt-search.app` in the `dist` directory.

</details>

<details>
<summary><b>Windows Executable (Optional)</b></summary>

Use PyInstaller for a standalone `.exe`:

```bash
pip install pyinstaller
pyinstaller --onefile --name yt-search yt_search/main.py
```

</details>

## 🤝 Contributing

Contributions welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.