# DocuMind Launchers 🚀

This directory contains all the launcher scripts for DocuMind across different platforms.

## Files

### Universal Launcher
- **`launch.py`** - Cross-platform Python launcher that works on all systems

### Platform-Specific Launchers
- **`run_windows.bat`** - Windows batch file for native Windows experience
- **`run_unix.sh`** - Shell script for macOS and Linux systems

## Usage

### Windows Users
```bash
# From project root
launchers\run_windows.bat

# Or double-click the file in Explorer
```

### Mac/Linux Users
```bash
# From project root
./launchers/run_unix.sh

# Make executable if needed
chmod +x launchers/run_unix.sh
```

### Universal (All Platforms)
```bash
# From project root
python launchers/launch.py

# Or use the main launcher
python documind.py
```

## Features

All launchers provide:
- ✅ **Automatic Environment Setup** - Creates virtual environment if needed
- ✅ **Dependency Installation** - Installs required packages automatically
- ✅ **Platform Detection** - Optimized for each operating system
- ✅ **Error Handling** - Clear error messages and recovery suggestions
- ✅ **Progress Feedback** - Real-time status updates during setup
- ✅ **Configuration Guidance** - Helps set up API keys on first run

## Launcher Comparison

| Feature | Windows BAT | Unix Shell | Python Universal |
|---------|-------------|------------|------------------|
| Native Look | ✅ | ✅ | ➖ |
| Cross-Platform | ➖ | ➖ | ✅ |
| Colored Output | ✅ | ✅ | ✅ |
| Auto Setup | ✅ | ✅ | ✅ |
| No Dependencies | ✅ | ✅ | Needs Python |

## Technical Details

### Architecture
- All launchers detect and navigate to project root
- Virtual environment created in project root (`.venv/`)
- Applications launched from proper working directory
- Consistent error handling across platforms

### Virtual Environment
- Created automatically if not present
- Platform-specific activation scripts used
- Dependencies installed on first run
- Isolated from system Python installation

### Error Recovery
- Clear error messages with solution suggestions
- Automatic retry for network-related failures
- Graceful fallback for permission issues
- User-friendly troubleshooting guidance