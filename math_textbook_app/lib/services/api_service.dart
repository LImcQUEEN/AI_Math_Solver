import 'package:http/http.dart' as http;
import 'dart:convert';
import 'dart:io';

class ApiService {
  static const String baseUrl = 'http://10.0.2.2:5000'; // Android emulator localhost
  // For physical device, use: 'http://192.168.x.x:5000'

  final http.Client _client = http.Client();

  /// Solves a text equation by sending it to the backend
  Future<String> solveEquation(String equation) async {
    try {
      final response = await _client.post(
        Uri.parse('$baseUrl/api/solve'),
        headers: {'Content-Type': 'application/json'},
        body: jsonEncode({
          'equation': equation,
        }),
      ).timeout(
        const Duration(seconds: 30),
        onTimeout: () => throw Exception('Request timeout'),
      );

      if (response.statusCode == 200) {
        final data = jsonDecode(response.body);
        return data['solution'] ?? 'Unable to solve';
      } else if (response.statusCode == 400) {
        final error = jsonDecode(response.body);
        throw Exception(error['error'] ?? 'Invalid equation');
      } else {
        throw Exception('Server error: ${response.statusCode}');
      }
    } on SocketException {
      throw Exception('Unable to connect to server. Check your internet connection.');
    } on FormatException {
      throw Exception('Invalid response from server');
    } catch (e) {
      throw Exception('Error: ${e.toString()}');
    }
  }

  /// Solves an equation from an image (OCR + solving)
  Future<Map<String, dynamic>> solveFromImage(File imageFile) async {
    try {
      final request = http.MultipartRequest(
        'POST',
        Uri.parse('$baseUrl/api/solve-image'),
      );

      // Add image file
      request.files.add(
        await http.MultipartFile.fromPath(
          'image',
          imageFile.path,
        ),
      );

      final response = await request.send().timeout(
        const Duration(seconds: 60),
        onTimeout: () => throw Exception('Image processing timeout'),
      );

      final responseData = await response.stream.bytesToString();

      if (response.statusCode == 200) {
        return jsonDecode(responseData);
      } else if (response.statusCode == 400) {
        final error = jsonDecode(responseData);
        throw Exception(error['error'] ?? 'Unable to process image');
      } else {
        throw Exception('Server error: ${response.statusCode}');
      }
    } on SocketException {
      throw Exception('Unable to connect to server');
    } on FormatException {
      throw Exception('Invalid response from server');
    } catch (e) {
      throw Exception('Error: ${e.toString()}');
    }
  }

  /// Gets solving history from backend
  Future<List<Map<String, dynamic>>> getHistory() async {
    try {
      final response = await _client.get(
        Uri.parse('$baseUrl/api/history'),
        headers: {'Content-Type': 'application/json'},
      ).timeout(
        const Duration(seconds: 15),
        onTimeout: () => throw Exception('Request timeout'),
      );

      if (response.statusCode == 200) {
        final List<dynamic> data = jsonDecode(response.body);
        return List<Map<String, dynamic>>.from(data);
      } else {
        throw Exception('Failed to fetch history: ${response.statusCode}');
      }
    } on SocketException {
      throw Exception('Unable to connect to server');
    } catch (e) {
      throw Exception('Error: ${e.toString()}');
    }
  }

  /// Clear solving history on backend
  Future<void> clearHistory() async {
    try {
      final response = await _client.delete(
        Uri.parse('$baseUrl/api/history'),
        headers: {'Content-Type': 'application/json'},
      ).timeout(
        const Duration(seconds: 15),
        onTimeout: () => throw Exception('Request timeout'),
      );

      if (response.statusCode != 200) {
        throw Exception('Failed to clear history: ${response.statusCode}');
      }
    } on SocketException {
      throw Exception('Unable to connect to server');
    } catch (e) {
      throw Exception('Error: ${e.toString()}');
    }
  }

  void dispose() {
    _client.close();
  }
}
