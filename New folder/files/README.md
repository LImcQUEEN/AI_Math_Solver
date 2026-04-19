# Math Textbook Solver App

A beautiful Flutter application for solving mathematical equations with a traditional textbook aesthetic. Features both text input for direct equation entry and image upload for solving problems from photos.

## Features

✨ **Core Features**
- Type equations directly for instant solving
- Upload photos of math problems for OCR + solving
- Beautiful math textbook-inspired design
- Problem history with solutions
- Copy and delete functionality
- Real-time backend communication

🎨 **Design**
- Traditional math textbook aesthetic
- Academic, non-AI-generated feel
- Brown & cream color scheme
- Georgia serif font for readability
- Responsive layout for all screen sizes

🔧 **Technology**
- **Frontend**: Flutter/Dart with Material Design
- **Backend**: Python/Flask with SymPy solver
- **OCR**: Tesseract for image text extraction
- **API**: RESTful communication

## Project Structure

```
math_textbook_app/
├── lib/
│   ├── main.dart                      # App entry point with Material theme
│   ├── screens/
│   │   └── textbook_home_page.dart    # Main home page with Material Scaffold
│   ├── widgets/
│   │   ├── equation_input_field.dart  # Text input widget
│   │   └── problem_display_card.dart  # Problem display widget
│   └── services/
│       └── api_service.dart           # Backend API integration
├── pubspec.yaml                       # Dependencies
├── android/                           # Android configuration
├── backend_example.py                 # Python/Flask backend server
├── SETUP_GUIDE.md                     # Detailed setup instructions
├── MATERIAL_WIDGET_FIX.md             # Guide to fixing Material widget errors
└── README.md                          # This file
```

## Quick Start

### 1. Clone and Setup
```bash
flutter create math_textbook_app
cd math_textbook_app

# Copy all lib/ files
cp -r lib/* <your-app>/lib/

# Install dependencies
flutter pub get
```

### 2. Configure Backend URL
Edit `lib/services/api_service.dart`:
```dart
// Android emulator:
static const String baseUrl = 'http://10.0.2.2:5000';

// Physical device (use your machine's IP):
// static const String baseUrl = 'http://192.168.X.X:5000';
```

### 3. Start Backend
```bash
pip install flask flask-cors sympy pillow pytesseract
python backend_example.py
```

### 4. Run Flutter App
```bash
flutter run
```

## Screenshots & Use Cases

### Use Case 1: Type an Equation
1. User types: `2*x + 3 = 7`
2. Presses "Add" button
3. App sends to backend
4. Backend solves and returns: `x = 2`
5. Solution displayed in nice card

### Use Case 2: Upload a Photo
1. User clicks "Upload Image" button
2. Selects photo from gallery
3. App sends to backend
4. OCR extracts text (e.g., `x² - 5x + 6 = 0`)
5. Backend solves: `x = 2, x = 3`
6. Problem with extracted text and solution shown

## API Endpoints

### Text Equation Solving
```
POST /api/solve
Content-Type: application/json

{
  "equation": "2*x + 3 = 7"
}

Response:
{
  "solution": "x = 2",
  "variables": ["x"],
  "num_solutions": 1
}
```

### Image-Based Solving
```
POST /api/solve-image
Content-Type: multipart/form-data

[image file]

Response:
{
  "equation": "2*x + 3 = 7",
  "solution": "x = 2",
  "error": null
}
```

### History
```
GET /api/history       → Get solving history
DELETE /api/history    → Clear history
GET /api/health        → Check backend status
```

## Solving Supported Equations

✓ **Linear**: `2*x + 3 = 7`
✓ **Quadratic**: `x**2 - 5*x + 6 = 0`
✓ **Systems**: Can be extended to handle multiple equations
✓ **Symbolic**: Returns exact solutions (not just decimal approximations)

## Material Widget Error - FIXED ✓

This solution **properly fixes** the "No Material widget found" error by:

1. ✓ Using `MaterialApp` for app-wide Material theme
2. ✓ Using `Scaffold` as main layout (provides Material context)
3. ✓ Explicitly wrapping input widgets with `Material` widget
4. ✓ Following proper widget hierarchy

See `MATERIAL_WIDGET_FIX.md` for detailed explanation.

## Installation Requirements

### Frontend (Flutter)
- Flutter SDK 3.0.0+
- Android SDK (for Android) or Xcode (for iOS)
- 500MB+ disk space

### Backend (Python)
- Python 3.8+
- pip package manager
- Tesseract OCR binary

## Configuration

### Android Permissions
Required permissions are set in `AndroidManifest.xml`:
- Camera
- Gallery/Storage access
- Internet access

### Backend Configuration
```python
# In backend_example.py
UPLOAD_FOLDER = 'uploads'          # Where images are saved
MAX_FILE_SIZE = 10 * 1024 * 1024   # 10MB limit
```

### Theme Customization
Edit colors in `lib/main.dart`:
```dart
primaryColor: const Color(0xFF5D4037),        // Brown
scaffoldBackgroundColor: const Color(0xFFFAF8F3), // Cream
```

## Troubleshooting

### Backend Connection Issues
```bash
# Check if backend is running
lsof -i :5000

# Find your machine IP
ifconfig (Mac/Linux)
ipconfig (Windows)

# Update API service with correct IP
```

### Image OCR Not Working
- Ensure Tesseract is installed: `tesseract --version`
- Use clear, well-lit photos
- Printed text works better than handwriting
- Ensure images are straight and properly oriented

### Flutter Build Issues
```bash
flutter clean
flutter pub get
flutter run
```

## Performance Optimizations

1. **Image caching** - Uses cached_network_image
2. **Lazy loading** - ListView for problem history
3. **Async operations** - Non-blocking network calls
4. **Image optimization** - 85% JPEG quality

## Future Enhancements

- [ ] Step-by-step solution breakdown
- [ ] Graphing equation solutions
- [ ] Voice input for equations
- [ ] Handwriting recognition
- [ ] Offline solving support
- [ ] Solution sharing/export
- [ ] Problem difficulty ranking
- [ ] Learning statistics

## Security Considerations

🔒 **Important for Production:**
- Validate all user inputs
- Sanitize image data
- Rate limit API endpoints
- Use HTTPS for backend
- Implement proper authentication
- Add CORS restrictions

## Testing

### Manual Testing Checklist
- [ ] Text equation input works
- [ ] Image upload works
- [ ] Solutions display correctly
- [ ] Delete removes entries
- [ ] Copy functionality works
- [ ] Loading states show properly
- [ ] Error messages are clear

### Test Equations
```
2*x + 3 = 7              → x = 2
x**2 - 4 = 0             → x = -2, 2
(x - 1)*(x - 2) = 0      → x = 1, 2
3*x - 5 = 10             → x = 5
x/2 + 1 = 3              → x = 4
```

## Contributing

To extend this project:

1. **Add new equation types** - Extend SymPy solver
2. **Improve UI** - Customize theme in `main.dart`
3. **Add features** - Edit `textbook_home_page.dart`
4. **Backend improvements** - Enhance `backend_example.py`

## License

MIT License - Feel free to use for educational purposes

## Support & Resources

- **Flutter Documentation**: https://flutter.dev/docs
- **SymPy Documentation**: https://docs.sympy.org/
- **Flask Documentation**: https://flask.palletsprojects.com/
- **Pytesseract**: https://github.com/madmaze/pytesseract

---

**Made with ❤️ for math students and educators**

Version: 1.0.0 | Last Updated: 2026
