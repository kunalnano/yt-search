# YM-Search: Algorithm-Free YouTube Music Terminal and GUI Browser 🚀

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

> **YouTube Music as it should be**: A library, not an engagement trap. Pure search results sorted by actual view count, no algorithmic manipulation.

## 🎯 Features

- **No Algorithm**: Results sorted by actual view count, not "engagement"
- **No Tracking**: No personalization, no bubble, no manipulation
- **No Autoplay**: You choose what to listen to
- **Pure Search**: See what's actually popular, not what YouTube Music wants you to see
- **Clickable URLs**: Modern terminal hyperlink support
- **GUI Mode**: A simple graphical user interface for macOS users.
- **Clean UI**: Retro terminal aesthetic with color-coded results

## 📦 Installation

### Using pip (Recommended)

```bash
pip install ym-search-terminal
```

### Manual Installation

```bash
# Clone and setup
git clone https://github.com/kunalnano/ym-search.git
cd ym-search
pip install .
```

## 🚀 Quick Start

### GUI Mode (macOS)

To launch the graphical interface, run the following command in your terminal:

```bash
ym-search --gui
```

Once the GUI is open, you can search for music and then click the "Create Playlist from Results" button to create a playlist from all the tracks in the search results.

### Command-Line Mode

```bash
# Direct search from command line
ym-search "daft punk"

# Search with options
ym-search "kraftwerk" --max 10 --sort views
```

## 📖 Usage

### Interactive Mode Commands

| Command | Alias | Description |
|---------|-------|-------------|
| `search <query>` | `s` | Search YouTube Music |
| `open <number>` | `o` | Open track in browser |
| `url <number>` | `u` | Copy track URL |
| `info <number>` | `i` | Show track details |
| `playlist <numbers>` | `p` | Create a playlist from the specified tracks (e.g., 1,3,5-8) |
| `help` | `h` | Show help |
| `quit` | `q` | Exit |

## 🛠️ Development

### Requirements

- Python 3.7+
- No external dependencies! Uses only standard library

### Building the macOS Application

To build the standalone macOS application, run the following command on a macOS machine:

```bash
python3 setup.py py2app
```

This will create a `ym-search.app` file in the `dist` directory.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.