import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import 'screens/textbook_home_page.dart';

void main() {
  runApp(const MathTextbookApp());
}

class MathTextbookApp extends StatelessWidget {
  const MathTextbookApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Math Textbook',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        useMaterial3: true,
        primarySwatch: Colors.brown,
        primaryColor: const Color(0xFF5D4037), // Deep brown
        scaffoldBackgroundColor: const Color(0xFFFAF8F3), // Off-white/cream
        fontFamily: GoogleFonts.kalam().fontFamily,
        textTheme: TextTheme(
          displayLarge: GoogleFonts.kalam(
            fontSize: 28,
            fontWeight: FontWeight.bold,
            color: const Color(0xFF3E2723),
          ),
          titleLarge: GoogleFonts.kalam(
            fontSize: 20,
            fontWeight: FontWeight.w600,
            color: const Color(0xFF5D4037),
          ),
          bodyLarge: GoogleFonts.kalam(
            fontSize: 16,
            color: const Color(0xFF3E2723),
            height: 1.6,
          ),
          bodyMedium: GoogleFonts.kalam(
            fontSize: 14,
            color: const Color(0xFF5D4037),
          ),
        ),
        inputDecorationTheme: InputDecorationTheme(
          border: OutlineInputBorder(
            borderRadius: BorderRadius.circular(8),
            borderSide: const BorderSide(color: Color(0xFFBCAAA4), width: 1.5),
          ),
          enabledBorder: OutlineInputBorder(
            borderRadius: BorderRadius.circular(8),
            borderSide: const BorderSide(color: Color(0xFFD7CCC8), width: 1.5),
          ),
          focusedBorder: OutlineInputBorder(
            borderRadius: BorderRadius.circular(8),
            borderSide: const BorderSide(color: Color(0xFF5D4037), width: 2),
          ),
          filled: true,
          fillColor: Colors.white,
          hintStyle: const TextStyle(
            color: Color(0xFFA1887F),
            fontFamily: 'Georgia',
          ),
          contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
        ),
        elevatedButtonTheme: ElevatedButtonThemeData(
          style: ElevatedButton.styleFrom(
            backgroundColor: const Color(0xFF5D4037),
            foregroundColor: Colors.white,
            padding: const EdgeInsets.symmetric(horizontal: 24, vertical: 12),
            textStyle: GoogleFonts.kalam(
              fontSize: 14,
              fontWeight: FontWeight.w600,
            ),
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(8),
            ),
          ),
        ),
        floatingActionButtonTheme: const FloatingActionButtonThemeData(
          backgroundColor: Color(0xFF5D4037),
          foregroundColor: Colors.white,
        ),
        cardTheme: const CardThemeData(
          color: Colors.white,
          elevation: 2,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.all(Radius.circular(8)),
            side: BorderSide(
              color: Color(0xFFE0D7D3),
              width: 1,
            ),
          ),
        ),
        appBarTheme: AppBarTheme(
          backgroundColor: const Color(0xFF5D4037),
          foregroundColor: Colors.white,
          elevation: 1,
          titleTextStyle: const TextStyle(
            fontSize: 20,
            fontWeight: FontWeight.w600,
            color: Colors.white,
            fontFamily: 'Kalam',
          ),
        ),
      ),
      home: const TextbookHomePage(),
    );
  }
}
