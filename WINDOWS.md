# Windows Installation & Troubleshooting Guide

## Quick Install

```powershell
pip install git+https://github.com/kunalnano/yt-search.git
```

## Step-by-Step Installation

### 1. Install Python

1. Download Python 3.7+ from [python.org](https://www.python.org/downloads/)
2. Run the installer
3. ✅ **CRITICAL**: Check "Add Python to PATH" during installation
4. Click "Install Now"

### 2. Verify Python Installation

Open PowerShell or Command Prompt and run:

```powershell
python --version
# Should show: Python 3.x.x

pip --version
# Should show: pip 2x.x.x
```

### 3. Install yt-search

```powershell
pip install git+https://github.com/kunalnano/yt-search.git
```

### 4. Test Installation

```powershell
yt-search --version
# Should show: yt-search 1.0.0

# Try a search
yt-search "python tutorial"
```

## Common Issues & Solutions

### Issue: "command not found: yt-search"

**Solution 1: Restart your terminal**
Close and reopen PowerShell/Command Prompt

**Solution 2: Add Scripts to PATH**
Python scripts are installed to:
- `C:\Users\YourUsername\AppData\Local\Programs\Python\Python3x\Scripts`

Add this to your PATH:
1. Search "Environment Variables" in Windows
2. Edit "Path" under User Variables
3. Add the Scripts directory
4. Restart terminal

**Solution 3: Use full path**
```powershell
python -m yt_search.main "python tutorial"
```

### Issue: Colors not showing / weird characters

**Solution 1: Use Windows Terminal (Recommended)**
- Download from Microsoft Store: [Windows Terminal](https://aka.ms/terminal)
- Modern, supports ANSI colors perfectly

**Solution 2: Enable ANSI in Command Prompt**
Colors are automatically enabled on Windows 10+. If not working, update Windows.

**Solution 3: Use PowerShell 7+**
Download from: [PowerShell on GitHub](https://github.com/PowerShell/PowerShell)

### Issue: GUI doesn't launch (`--gui` flag)

**Check if tkinter is installed:**
```powershell
python -c "import tkinter; print('tkinter OK')"
```

**If error occurs:**
Tkinter should be included with Python from python.org. If missing:
1. Uninstall Python
2. Reinstall from python.org
3. During installation, choose "Customize installation"
4. Ensure "tcl/tk and IDLE" is checked

### Issue: "pip install git+..." fails

**Solution 1: Install git**
Download from: [git-scm.com](https://git-scm.com/download/win)

**Solution 2: Use zip download**
```powershell
# Download the zip from GitHub
# Extract to a folder
cd path\to\yt-search
pip install .
```

**Solution 3: Clone with git**
```powershell
git clone https://github.com/kunalnano/yt-search.git
cd yt-search
pip install .
```

## Alternative Installation Methods

### Method 1: Using Virtual Environment (Recommended for development)

```powershell
# Create virtual environment
python -m venv yt-search-env

# Activate it
.\yt-search-env\Scripts\Activate.ps1

# Install
pip install git+https://github.com/kunalnano/yt-search.git

# Use it
yt-search "test search"

# Deactivate when done
deactivate
```

### Method 2: Using pipx (Isolated installation)

```powershell
# Install pipx
pip install pipx
pipx ensurepath

# Install yt-search
pipx install git+https://github.com/kunalnano/yt-search.git

# Use it (automatically in PATH)
yt-search "test search"
```

## Advanced: Creating a Desktop Shortcut

1. Right-click on Desktop → New → Shortcut
2. Location: `C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe -NoExit -Command "yt-search --gui"`
3. Name: "YT-Search"
4. Finish

Now you can double-click to launch the GUI!

## Uninstallation

```powershell
pip uninstall yt-search-terminal
```

## Getting Help

If you're still having issues:
1. Check Python version: `python --version` (needs 3.7+)
2. Check pip version: `pip --version`
3. Try reinstalling: `pip install --force-reinstall git+https://github.com/kunalnano/yt-search.git`
4. Open an issue on [GitHub](https://github.com/kunalnano/yt-search/issues)
