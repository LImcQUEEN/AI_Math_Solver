import 'package:flutter/material.dart';

class EquationInputField extends StatelessWidget {
  final TextEditingController controller;
  final VoidCallback? onAddPressed;
  final Function(String)? onSubmitted;

  const EquationInputField({
    super.key,
    required this.controller,
    this.onAddPressed,
    this.onSubmitted,
  });

  @override
  Widget build(BuildContext context) {
    // TextField is wrapped in Material context from parent Scaffold
    return SizedBox(
      width: 288, // 3 inches at 96 DPI
      child: TextField(
        controller: controller,
        enabled: onAddPressed != null,
        decoration: InputDecoration(
          hintText: 'e.g., 2x + 3 = 7',
          labelText: 'Enter your equation',
          prefixIcon: const Icon(Icons.calculate_outlined),
          suffixIcon: onAddPressed != null
              ? IconButton(
                  icon: const Icon(Icons.check_circle_outline),
                  onPressed: onAddPressed,
                  tooltip: 'Solve equation',
                )
              : null,
          border: OutlineInputBorder(
            borderRadius: BorderRadius.circular(8),
          ),
        ),
        style: Theme.of(context).textTheme.bodyLarge,
        onSubmitted: onSubmitted,
        minLines: 1,
        maxLines: 2,
        textInputAction: TextInputAction.done,
      ),
    );
  }
}
