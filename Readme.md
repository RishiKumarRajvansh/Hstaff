# Screenshot Tool Installation & Usage Guide

## Installation

### 1. Install Required Libraries
```bash
pip install pyautogui pillow
```

### 2. Platform-Specific Requirements

**On Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-tk python3-dev
sudo apt-get install scrot  # For screenshot support
```

**On macOS:**
```bash
# No additional requirements, pyautogui works out of the box
```

**On Windows:**
```bash
# No additional requirements, pyautogui works out of the box
```

## Usage

### Basic Usage
```bash
python screenshot_tool.py
```

### Features
- ✅ Takes ONE screenshot at random intervals (3-10 minutes)
- ✅ Random wait time between each screenshot
- ✅ Automatic timestamping and numbering
- ✅ Creates screenshots folder automatically
- ✅ Graceful shutdown with Ctrl+C
- ✅ Cross-platform compatibility

### File Naming Convention
Screenshots are saved as: `screenshot_[number]_[timestamp].png`
Example: `screenshot_1_20231201_143052.png`

### Folder Structure
```
your_project/
├── screenshot_tool.py
└── screenshots/
    ├── screenshot_1_20231201_143052.png
    ├── screenshot_2_20231201_143055.png
    └── ...
```

## Customization Options

### Change Screenshot Interval
Modify line 58 in the code:
```python
# Current: 3-10 minutes
wait_minutes = random.randint(3, 10)

# For 1-5 minutes:
wait_minutes = random.randint(1, 5)

# For 5-15 minutes:
wait_minutes = random.randint(5, 15)
```

### Change Number of Screenshots per Burst
Modify line 39:
```python
# Current: 1-5 screenshots
num_screenshots = random.randint(1, 5)

# For 1-3 screenshots:
num_screenshots = random.randint(1, 3)
```

### Change Output Format
Modify line 29 for different formats:
```python
# Current: PNG
screenshot.save(filepath)

# For JPEG:
screenshot.save(filepath.replace('.png', '.jpg'), 'JPEG', quality=85)
```

## Troubleshooting

### Common Issues

1. **Permission Error on macOS/Linux**
   - Grant screen recording permissions in System Preferences/Settings

2. **Import Error for pyautogui**
   - Ensure you have the required dependencies installed
   - Try: `pip install --upgrade pyautogui pillow`

3. **Screenshots Not Saving**
   - Check if the screenshots folder has write permissions
   - Ensure enough disk space is available

### Security Note
This tool captures your entire screen. Be mindful of sensitive information that might be visible during capture periods.