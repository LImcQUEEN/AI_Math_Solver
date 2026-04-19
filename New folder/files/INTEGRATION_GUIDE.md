# Complete Integration Guide

## Overview

This document walks you through integrating all the provided files into a working Flutter app that solves math equations.

---

## Step 1: Create Flutter Project

```bash
# Navigate to your development folder
cd ~/Development

# Create new Flutter project
flutter create math_textbook_app
cd math_textbook_app

# Check if project structure looks good
ls -la
# You should see: android/, ios/, lib/, pubspec.yaml, etc.
```

---

## Step 2: Copy Frontend Files

### Directory Structure Setup

Create the necessary directories:

```bash
mkdir -p lib/screens
mkdir -p lib/widgets
mkdir -p lib/services
```

### Copy Files

1. **Main App File** (`lib/main.dart`)
   - Copy provided `main.dart` to `lib/main.dart`
   - This file: Sets up Material theme, defines colors, fonts, button styles

2. **Home Page** (`lib/screens/textbook_home_page.dart`)
   - Copy provided `textbook_home_page.dart` to `lib/screens/`
   - This file: Main UI with Scaffold (FIXES Material error!), problem display, input

3. **Widgets** (`lib/widgets/`)
   - Copy `equation_input_field.dart` to `lib/widgets/`
   - Copy `problem_display_card.dart` to `lib/widgets/`
   - These files: Reusable UI components

4. **Services** (`lib/services/`)
   - Copy `api_service.dart` to `lib/services/`
   - This file: Handles all backend API communication

### Verify File Structure

```bash
tree lib/
# Output should be:
# lib/
# ├── main.dart
# ├── screens/
# │   └── textbook_home_page.dart
# ├── widgets/
# │   ├── equation_input_field.dart
# │   └── problem_display_card.dart
# └── services/
#     └── api_service.dart
```

---

## Step 3: Update Dependencies

### Replace pubspec.yaml

Replace your `pubspec.yaml` with the provided version:

```yaml
name: math_textbook_app
# ... rest of file
```

### Install Dependencies

```bash
# Get all required packages
flutter pub get

# Verify downloads completed
flutter pub get --verbose

# Check for any conflicts (should be none)
flutter analyze
```

**Packages installed:**
- `image_picker` - Camera and gallery access
- `http` - Network requests
- `path_provider` - File system access
- `intl` - Date formatting

---

## Step 4: Android Configuration

### Update AndroidManifest.xml

Open `android/app/src/main/AndroidManifest.xml` and replace with provided content:

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.math_textbook_app">
    
    <!-- Add permissions -->
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
    <!-- ... rest of file -->
```

### Create file_paths.xml

Create `android/app/src/main/res/xml/file_paths.xml`:

```xml
<?xml version="1.0" encoding="utf-8"?>
<paths xmlns:android="http://schemas.android.com/apk/res/android">
    <cache-path name="image_cache" path="." />
    <files-path name="image_files" path="." />
    <external-files-path name="image_files" path="." />
</paths>
```

---

## Step 5: Backend Setup

### Install Python Dependencies

```bash
# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Mac/Linux
# or
venv\Scripts\activate  # Windows

# Install packages
pip install flask flask-cors sympy pillow pytesseract
```

### Install Tesseract OCR

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install tesseract-ocr
```

**macOS:**
```bash
brew install tesseract
```

**Windows:**
- Download installer: https://github.com/UB-Mannheim/tesseract/wiki
- Run installer and note installation path
- Add to system PATH if not automatic

### Verify Installation

```bash
# Check Python packages
python -c "import sympy; print('SymPy:', sympy.__version__)"

# Check Tesseract
tesseract --version
```

### Set Up Backend Files

```bash
# Create backend folder
mkdir backend
cd backend

# Copy backend_example.py
cp ../backend_example.py app.py

# Create uploads folder
mkdir uploads
```

---

## Step 6: Configure API Connection

### Find Your Machine IP

**On Mac/Linux:**
```bash
ifconfig | grep "inet " | grep -v 127.0.0.1
```

**On Windows:**
```bash
ipconfig
```

Look for IPv4 address like `192.168.1.100`

### Update Backend URL

Edit `lib/services/api_service.dart`:

```dart
class ApiService {
  // For Android emulator (default):
  static const String baseUrl = 'http://10.0.2.2:5000';
  
  // For physical device (replace with your IP):
  // static const String baseUrl = 'http://192.168.1.100:5000';
}
```

**Choose based on your testing device:**
- **Emulator**: Use `10.0.2.2:5000`
- **Physical device**: Use your machine's IP (e.g., `192.168.1.100:5000`)

---

## Step 7: Run Everything

### Terminal 1: Start Backend

```bash
cd backend
python app.py

# You should see:
# * Running on http://0.0.0.0:5000
# * Debug mode: on
```

### Terminal 2: Start Flutter App

```bash
# From your Flutter project root
flutter run

# Choose device when prompted
# Wait for app to compile and launch
```

### Terminal 3 (Optional): Test API

```bash
# Test if backend is responding
curl http://localhost:5000/api/health

# Should return:
# {"status":"healthy","message":"Backend is running"}
```

---

## Step 8: Test the App

### Test 1: Text Equation Input

1. **Open app** and see empty state with message
2. **Type equation** in input field: `2*x + 3 = 7`
3. **Press "Add" button** (or submit key)
4. **Watch loading indicator**
5. **See result** displayed as "x = 2" ✓

### Test 2: Image Upload

1. **Click "Upload Image"** button (bottom left)
2. **Select image** from gallery (or use test image)
3. **Watch processing indicator**
4. **See extracted text** and solution ✓

### Test 3: Additional Functions

- **Copy button** - Copies equation to clipboard
- **Delete button** - Removes entry from list
- **Capture Photo** - Take new photo with camera

### Test Equations

Try these to verify solving works:

```
2*x + 3 = 7           → x = 2
x**2 - 5*x + 6 = 0    → x = 2, 3
x/2 + 1 = 5           → x = 8
3*(x - 1) = 9         → x = 4
```

---

## Step 9: Fix Common Issues

### Issue: "Material widget not found" Error

**Solution**: Already fixed in the code!

The solution uses:
1. ✓ `MaterialApp` wrapping everything
2. ✓ `Scaffold` providing Material context
3. ✓ Explicit `Material()` wrapper for input area

No additional fixes needed.

### Issue: Backend Connection Refused

```bash
# Check if backend is running
lsof -i :5000

# If not running, start it:
cd backend
python app.py

# Check if using correct IP:
# - Emulator: http://10.0.2.2:5000
# - Device: http://YOUR_MACHINE_IP:5000
```

### Issue: OCR Not Recognizing Text

```bash
# Verify Tesseract installed
tesseract --version

# Try with clearer image
# - Good lighting
# - Printed text (not handwriting)
# - Straight orientation
# - High resolution
```

### Issue: Image Picker Not Working

Check permissions:
```bash
# In AndroidManifest.xml, verify these exist:
<uses-permission android:name="android.permission.CAMERA" />
<uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
```

On device, manually grant permissions when asked.

---

## Step 10: Build for Release

### Build APK for Testing

```bash
flutter build apk --debug
# APK available at: build/app/outputs/apk/debug/app-debug.apk
```

### Build APK for Release

```bash
flutter build apk --release
# APK available at: build/app/outputs/apk/release/app-release.apk
```

### Install on Device

```bash
flutter install
# or
adb install -r build/app/outputs/apk/release/app-release.apk
```

---

## Project Structure Final

```
math_textbook_app/
├── lib/
│   ├── main.dart                      ← Material theme + MaterialApp
│   ├── screens/
│   │   └── textbook_home_page.dart    ← Scaffold + Main UI (FIXES ERROR)
│   ├── widgets/
│   │   ├── equation_input_field.dart  ← TextField widget
│   │   └── problem_display_card.dart  ← Problem display
│   └── services/
│       └── api_service.dart           ← API calls
│
├── android/
│   └── app/src/main/
│       ├── AndroidManifest.xml        ← Permissions + config
│       └── res/xml/file_paths.xml     ← File provider paths
│
├── backend/
│   ├── app.py                         ← Flask backend
│   └── uploads/                       ← Uploaded images
│
├── pubspec.yaml                       ← Dependencies
└── pubspec.lock                       ← Locked versions
```

---

## Architecture Summary

### Frontend (Flutter)

```
User Input
    ↓
[Equation Input Field] or [Image Upload Button]
    ↓
TextbookHomePage (Scaffold - provides Material context)
    ↓
ApiService.solveEquation() or ApiService.solveFromImage()
    ↓
HTTP Request to Backend
    ↓
ProblemDisplayCard (Shows result)
    ↓
User sees solution
```

### Backend (Flask)

```
HTTP Request
    ↓
/api/solve (Text) or /api/solve-image (Image)
    ↓
Parse equation or OCR image
    ↓
SymPy solver
    ↓
Return JSON response
    ↓
App displays result
```

---

## Success Checklist

- [ ] Flutter project created
- [ ] All files copied to correct locations
- [ ] `pubspec.yaml` updated and `flutter pub get` ran
- [ ] Android permissions configured
- [ ] Python backend dependencies installed
- [ ] Tesseract OCR installed
- [ ] Backend URL configured for your device
- [ ] Backend server starts without errors
- [ ] Flutter app builds and runs
- [ ] Text equation input works
- [ ] Image upload works
- [ ] Solutions display correctly

---

## Next Steps

### Customization
- Change colors in `main.dart` theme
- Modify fonts (add Georgia font files to `assets/fonts/`)
- Adjust UI in `textbook_home_page.dart`

### Feature Additions
- Add step-by-step solution breakdown
- Implement graphing
- Add voice input
- Create solution export feature

### Production Deployment
- Set up proper backend server (Gunicorn/uWSGI)
- Add authentication/API keys
- Enable HTTPS
- Set up database for history
- Configure rate limiting

---

## Support

If you encounter issues:

1. **Check logs**:
   ```bash
   flutter logs          # Flutter app logs
   # Backend server logs  # Python terminal output
   ```

2. **Read error messages carefully** - They tell you exactly what's wrong

3. **Consult MATERIAL_WIDGET_FIX.md** - For Material widget issues

4. **Verify file locations** - Wrong paths cause import errors

5. **Test backend separately** - Use curl to test API before app

---

## Resources

- Flutter docs: https://flutter.dev
- Dart docs: https://dart.dev
- SymPy docs: https://docs.sympy.org
- Flask docs: https://flask.palletsprojects.com
- Tesseract: https://github.com/UB-Mannheim/tesseract/wiki

---

**You're all set! Build something amazing! 🚀**
