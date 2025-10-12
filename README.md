# YT-Search: Algorithm-Free YouTube Terminal and GUI Browser 🚀

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](http://makeapullrequest.com)

> **YouTube as it should be**: A library, not an engagement trap. Pure search results sorted by actual view count, no algorithmic manipulation.

## 🎯 Features

- **No Algorithm**: Results sorted by actual view count, not "engagement"
- **No Tracking**: No personalization, no bubble, no manipulation
- **No Autoplay**: You choose what to watch
- **Pure Search**: See what's actually popular, not what YouTube wants you to see
- **Clickable URLs**: Modern terminal hyperlink support
- **GUI Mode**: A simple graphical user interface for macOS users.
- **Clean UI**: Retro terminal aesthetic with color-coded results

## 📦 Installation

### Using pip (Recommended)

```bash
pip install yt-search-terminal
```

### Manual Installation

```bash
# Clone and setup
git clone https://github.com/kunalnano/yt-search.git
cd yt-search
pip install .
```

## 🚀 Quick Start

### GUI Mode (macOS)

To launch the graphical interface, run the following command in your terminal:

```bash
yt-search --gui
```

Once the GUI is open, you can search for videos and then click the "Create Playlist from Results" button to create a playlist from all the videos in the search results.

### Command-Line Mode

```bash
# Direct search from command line
yt-search "python tutorial"

# Search with options
yt-search "react hooks" --max 10 --sort views
```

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

## 🛠️ Development

### Requirements

- Python 3.7+
- No external dependencies! Uses only standard library

### Building the macOS Application

To build the standalone macOS application, run the following command on a macOS machine:

```bash
python3 setup.py py2app
```

This will create a `yt-search.app` file in the `dist` directory.

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.