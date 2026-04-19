import 'package:flutter/material.dart';
import 'package:image_picker/image_picker.dart';
import 'dart:io';
import '../widgets/problem_display_card.dart';
import '../widgets/equation_input_field.dart';
import '../services/api_service.dart';

class TextbookHomePage extends StatefulWidget {
  const TextbookHomePage({super.key});

  @override
  State<TextbookHomePage> createState() => _TextbookHomePageState();
}

class _TextbookHomePageState extends State<TextbookHomePage> {
  final TextEditingController _equationController = TextEditingController();
  final ImagePicker _imagePicker = ImagePicker();
  final ApiService _apiService = ApiService();

  List<ProblemEntry> _displayedProblems = [];
  bool _isLoading = false;
  File? _selectedImage;

  @override
  void initState() {
    super.initState();
    _loadSampleProblems();
  }

  void _loadSampleProblems() {
    setState(() {
      _displayedProblems = [
        ProblemEntry(
          type: ProblemType.text,
          content: '2x + 3 = 7',
          solution: 'x = 2',
          timestamp: DateTime.now(),
        ),
        ProblemEntry(
          type: ProblemType.text,
          content: 'x² - 5x + 6 = 0',
          solution: 'x = 2, x = 3',
          timestamp: DateTime.now(),
        ),
      ];
    });
  }

  Future<void> _addTypedEquation() async {
    final equation = _equationController.text.trim();
    if (equation.isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Please enter an equation'),
          duration: Duration(seconds: 2),
        ),
      );
      return;
    }

    setState(() => _isLoading = true);

    try {
      // Integrate with backend
      final solution = await _apiService.solveEquation(equation);

      setState(() {
        _displayedProblems.insert(
          0,
          ProblemEntry(
            type: ProblemType.text,
            content: equation,
            solution: solution,
            timestamp: DateTime.now(),
          ),
        );
        _equationController.clear();
      });

      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Equation solved successfully!'),
          duration: Duration(seconds: 2),
        ),
      );
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('Error: ${e.toString()}'),
          backgroundColor: Colors.red[400],
        ),
      );
    } finally {
      setState(() => _isLoading = false);
    }
  }

  Future<void> _uploadImageProblem() async {
    try {
      final XFile? pickedFile = await _imagePicker.pickImage(
        source: ImageSource.gallery,
        imageQuality: 85,
      );

      if (pickedFile == null) return;

      setState(() {
        _isLoading = true;
        _selectedImage = File(pickedFile.path);
      });

      // Send image to backend for OCR and solving
      final result = await _apiService.solveFromImage(_selectedImage!);

      setState(() {
        _displayedProblems.insert(
          0,
          ProblemEntry(
            type: ProblemType.image,
            content: _selectedImage!.path,
            solution: result['solution'] ?? 'Solution pending...',
            extractedText: result['equation'] ?? '',
            timestamp: DateTime.now(),
          ),
        );
        _selectedImage = null;
      });

      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Image processed successfully!'),
          duration: Duration(seconds: 2),
        ),
      );
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('Error processing image: ${e.toString()}'),
          backgroundColor: Colors.red[400],
        ),
      );
    } finally {
      setState(() => _isLoading = false);
    }
  }

  Future<void> _captureImage() async {
    try {
      final XFile? pickedFile = await _imagePicker.pickImage(
        source: ImageSource.camera,
        imageQuality: 85,
      );

      if (pickedFile == null) return;

      setState(() {
        _isLoading = true;
        _selectedImage = File(pickedFile.path);
      });

      final result = await _apiService.solveFromImage(_selectedImage!);

      setState(() {
        _displayedProblems.insert(
          0,
          ProblemEntry(
            type: ProblemType.image,
            content: _selectedImage!.path,
            solution: result['solution'] ?? 'Solution pending...',
            extractedText: result['equation'] ?? '',
            timestamp: DateTime.now(),
          ),
        );
        _selectedImage = null;
      });

      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Photo captured and processed!'),
          duration: Duration(seconds: 2),
        ),
      );
    } catch (e) {
      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('Error: ${e.toString()}'),
          backgroundColor: Colors.red[400],
        ),
      );
    } finally {
      setState(() => _isLoading = false);
    }
  }

  void _deleteEntry(int index) {
    setState(() {
      _displayedProblems.removeAt(index);
    });
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(
        content: Text('Entry deleted'),
        duration: Duration(seconds: 2),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Math Textbook Solver'),
        centerTitle: true,
        elevation: 2,
      ),
      // This Scaffold provides Material context for all children
      body: Stack(
        children: [
          // Background texture effect
          Container(
            decoration: const BoxDecoration(
              color: Color(0xFFFAF8F3),
              image: DecorationImage(
                image: AssetImage('assets/paper_texture.png'),
                fit: BoxFit.cover,
                opacity: 0.8,
              ),
            ),
          ),
          // Main content
          SafeArea(
            child: Column(
              children: [
                // Problem display area
                Expanded(
                  child: _displayedProblems.isEmpty
                      ? Center(
                          child: Column(
                            mainAxisAlignment: MainAxisAlignment.center,
                            children: [
                              Icon(
                                Icons.school,
                                size: 64,
                                color: Colors.brown[300],
                              ),
                              const SizedBox(height: 16),
                              Text(
                                'No problems yet',
                                style: Theme.of(context).textTheme.titleLarge,
                              ),
                              const SizedBox(height: 8),
                              Text(
                                'Enter an equation or upload an image to get started',
                                style: Theme.of(context).textTheme.bodyMedium,
                                textAlign: TextAlign.center,
                              ),
                            ],
                          ),
                        )
                      : ListView.builder(
                          padding: const EdgeInsets.all(16),
                          itemCount: _displayedProblems.length,
                          itemBuilder: (context, index) {
                            final problem = _displayedProblems[index];
                            return ProblemDisplayCard(
                              problem: problem,
                              onDelete: () => _deleteEntry(index),
                              onCopy: (text) {
                                ScaffoldMessenger.of(context).showSnackBar(
                                  SnackBar(
                                    content: Text('Copied: $text'),
                                    duration: const Duration(seconds: 1),
                                  ),
                                );
                              },
                            );
                          },
                        ),
                ),
                // Input area at bottom
                if (_selectedImage != null)
                  Container(
                    padding: const EdgeInsets.all(12),
                    margin: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                    decoration: BoxDecoration(
                      border: Border.all(color: Colors.brown[300]!),
                      borderRadius: BorderRadius.circular(8),
                      color: Colors.brown[50],
                    ),
                    child: Column(
                      children: [
                        ClipRRect(
                          borderRadius: BorderRadius.circular(8),
                          child: Image.file(
                            _selectedImage!,
                            height: 150,
                            fit: BoxFit.cover,
                          ),
                        ),
                        if (_isLoading)
                          Padding(
                            padding: const EdgeInsets.only(top: 8),
                            child: SizedBox(
                              height: 20,
                              width: 20,
                              child: CircularProgressIndicator(
                                strokeWidth: 2,
                                valueColor: AlwaysStoppedAnimation<Color>(
                                  Colors.brown[600]!,
                                ),
                              ),
                            ),
                          ),
                      ],
                    ),
                  ),
                // Input field section - wrapped in Material to fix error
                Material(
                  color: const Color(0xFFFAF8F3),
                  child: Padding(
                    padding: const EdgeInsets.all(16.0),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        EquationInputField(
                          controller: _equationController,
                          onSubmitted: _isLoading ? null : (_) => _addTypedEquation(),
                          onAddPressed: _isLoading ? null : _addTypedEquation,
                        ),
                      ],
                    ),
                  ),
                ),
              ],
            ),
          ),
          // Loading overlay
          if (_isLoading)
            Container(
              color: Colors.black26,
              child: Center(
                child: Container(
                  padding: const EdgeInsets.all(24),
                  decoration: BoxDecoration(
                    color: Colors.white,
                    borderRadius: BorderRadius.circular(12),
                    boxShadow: [
                      BoxShadow(
                        color: Colors.black.withOpacity(0.15),
                        blurRadius: 8,
                        offset: const Offset(0, 2),
                      ),
                    ],
                  ),
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      CircularProgressIndicator(
                        valueColor: AlwaysStoppedAnimation<Color>(
                          Colors.brown[600]!,
                        ),
                      ),
                      const SizedBox(height: 16),
                      Text(
                        'Processing...',
                        style: Theme.of(context).textTheme.bodyLarge,
                      ),
                    ],
                  ),
                ),
              ),
            ),
        ],
      ),
      // FAB for image upload - bottom left
      floatingActionButtonLocation: FloatingActionButtonLocation.startFloat,
      floatingActionButton: Padding(
        padding: const EdgeInsets.only(left: 16, bottom: 16),
        child: FloatingActionButton.extended(
          onPressed: _isLoading ? null : _uploadImageProblem,
          icon: const Icon(Icons.image_outlined),
          label: const Text('Upload Image'),
          backgroundColor: Colors.brown[700],
          disabledElevation: 0,
        ),
      ),
    );
  }

  @override
  void dispose() {
    _equationController.dispose();
    super.dispose();
  }
}

enum ProblemType { text, image }

class ProblemEntry {
  final ProblemType type;
  final String content; // equation text or image path
  final String solution;
  final String? extractedText;
  final DateTime timestamp;

  ProblemEntry({
    required this.type,
    required this.content,
    required this.solution,
    this.extractedText,
    required this.timestamp,
  });
}
