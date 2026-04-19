# Math Textbook App - Setup Guide

## Project Structure

```
math_textbook_app/
├── lib/
│   ├── main.dart                          # App entry point with Material theming
│   ├── screens/
│   │   └── textbook_home_page.dart        # Main UI with input and display
│   ├── widgets/
│   │   ├── equation_input_field.dart      # Equation input widget
│   │   └── problem_display_card.dart      # Problem display widget
│   └── services/
│       └── api_service.dart               # Backend communication
├── android/
│   └── app/src/main/AndroidManifest.xml   # (Update for camera/gallery permissions)
├── pubspec.yaml                           # Dependencies
└── assets/
    ├── fonts/
    │   ├── georgia.ttf
    │   └── georgia_bold.ttf
    └── images/
        └── paper_texture.png              # Optional background texture
```

## Prerequisites

1. **Flutter SDK**: Version 3.0.0 or higher
   - Download: https://flutter.dev/docs/get-started/install

2. **Android Studio** or **VS Code** with Flutter extension

3. **Python 3.8+** for the backend

## Frontend Setup

### 1. Create Flutter Project

```bash
flutter create math_textbook_app
cd math_textbook_app
```

### 2. Update Dependencies

Replace `pubspec.yaml` contents with the provided file, then run:

```bash
flutter pub get
```

### 3. Copy Project Files

Copy the provided Dart files into their respective directories:
- `lib/main.dart`
- `lib/screens/textbook_home_page.dart`
- `lib/widgets/equation_input_field.dart`
- `lib/widgets/problem_display_card.dart`
- `lib/services/api_service.dart`

### 4. Add Permissions (Android)

Update `android/app/src/main/AndroidManifest.xml`:

```xml
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.math_textbook_app">
    
    <!-- Camera and gallery permissions -->
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-permission android:name="android.permission.READ_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.WRITE_EXTERNAL_STORAGE" />
    <uses-permission android:name="android.permission.INTERNET" />
    
    <application>
        <!-- ... rest of application config ... -->
    </application>
</manifest>
```

### 5. Update Backend URL

In `lib/services/api_service.dart`, update the `baseUrl`:

```dart
// For Android emulator (default):
static const String baseUrl = 'http://10.0.2.2:5000';

// For physical device, use your machine's IP:
// static const String baseUrl = 'http://192.168.1.X:5000';

// For iOS simulator:
// static const String baseUrl = 'http://127.0.0.1:5000';
```

### 6. Run the App

```bash
flutter run
```

Or run on a specific device:

```bash
# List available devices
flutter devices

# Run on specific device
flutter run -d <device_id>
```

## Backend Setup

### 1. Install Python Dependencies

```bash
pip install flask flask-cors sympy pillow pytesseract
```

### 2. Install Tesseract OCR

**On Ubuntu/Debian:**
```bash
sudo apt-get install tesseract-ocr
```

**On macOS:**
```bash
brew install tesseract
```

**On Windows:**
- Download from: https://github.com/UB-Mannheim/tesseract/wiki
- Install and add to PATH

### 3. Run the Backend

```bash
python backend_example.py
```

The server will start at `http://localhost:5000`

### 4. Test Backend Endpoints

**Text Equation:**
```bash
curl -X POST http://localhost:5000/api/solve \
  -H "Content-Type: application/json" \
  -d '{"equation": "2*x + 3 = 7"}'
```

**Image Upload:**
```bash
curl -X POST http://localhost:5000/api/solve-image \
  -F "image=@path/to/image.jpg"
```

**Health Check:**
```bash
curl http://localhost:5000/api/health
```

## Fixing Material Widget Error

The error you encountered ("No Material widget found") happens when interactive widgets (TextField, Button) are used without a Material context. This code fixes it by:

1. **Wrapping everything in MaterialApp** - Provides Material design theme
2. **Using Scaffold** - Provides Material context for child widgets
3. **Proper widget hierarchy** - All interactive widgets are inside Material context

Key fix in `textbook_home_page.dart`:

```dart
// This Scaffold provides Material context for all children
return Scaffold(
  appBar: AppBar(...),
  body: SafeArea(
    child: Column(...
      // TextField and buttons here are within Material context ✓
    ),
  ),
);
```

## Common Issues & Solutions

### Issue 1: "http://10.0.2.2:5000 is not accessible"

**Solution:** Your backend is not running or on wrong port
```bash
# Check if backend is running
lsof -i :5000

# If using physical device, use your machine IP instead
# Find your IP: ipconfig (Windows) or ifconfig (Mac/Linux)
```

### Issue 2: Image picker not working

**Solution:** Permissions not granted
- Run on device and grant camera/storage permissions manually
- Or add to AndroidManifest.xml as shown above

### Issue 3: TextField throwing Material error

**Solution:** Ensure all TextFields are within Scaffold
```dart
// ✓ Correct
Scaffold(
  body: TextField(...),
)

// ✗ Wrong
Container(
  child: TextField(...),
)
```

### Issue 4: OCR not recognizing text

**Solution:** Improve image quality
- Use good lighting
- Keep image straight
- Ensure clear, printed text (not handwriting)

## Architecture Overview

### Flutter Frontend
```
MaterialApp (Theme + Routes)
  ↓
Scaffold (App Shell)
  ├─ AppBar
  ├─ Body (SafeArea + Column)
  │   ├─ Expanded (Problem List)
  │   │   └─ ListView (ProblemDisplayCard widgets)
  │   └─ Material (Input Area)
  │       ├─ EquationInputField
  │       └─ ElevatedButton
  └─ FloatingActionButton (Image Upload)
```

### Backend API
```
/api/solve (POST)
├─ Parse equation string
├─ Convert to SymPy expression
├─ Solve symbolically
└─ Return solution

/api/solve-image (POST)
├─ Receive image file
├─ Extract text via OCR (Tesseract)
├─ Parse extracted equation
├─ Solve symbolically
└─ Return equation + solution

/api/history (GET/DELETE)
└─ Manage solving history

/api/health (GET)
└─ Server health check
```

## Production Deployment

### Backend (Production)
Use a production WSGI server:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 backend_example:app
```

### Frontend (Production Build)
```bash
# Build APK for Android
flutter build apk --release

# Build App Bundle for Google Play
flutter build appbundle --release

# Build iOS app
flutter build ios --release
```

## Customization

### Change Color Scheme
Edit `main.dart` theme colors:
```dart
primaryColor: const Color(0xFF5D4037), // Deep brown
scaffoldBackgroundColor: const Color(0xFFFAF8F3), // Cream
```

### Add Custom Fonts
1. Place font files in `assets/fonts/`
2. Update `pubspec.yaml`
3. Reference in theme: `fontFamily: 'YourFont'`

### Add Step-by-Step Solutions
Modify backend to return steps:
```python
{
  'solution': 'x = 2',
  'steps': [
    '2x + 3 = 7',
    '2x = 4',
    'x = 2'
  ]
}
```

Then display in Flutter widget.

## Support & Resources

- Flutter Docs: https://flutter.dev/docs
- SymPy Docs: https://docs.sympy.org/
- Flask Docs: https://flask.palletsprojects.com/
- Pytesseract: https://github.com/madmaze/pytesseract
