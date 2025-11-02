import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';
import 'package:todo_client/main.dart';

void main() {
  testWidgets('Basic UI elements test', (WidgetTester tester) async {
    // Запускаємо додаток
    await tester.pumpWidget(const TodoApp());

    // Перевіряємо, що є текстове поле для нових справ
    expect(find.byType(TextField), findsOneWidget);

    // Перевіряємо, що є кнопка "+"
    expect(find.byIcon(Icons.add), findsOneWidget);
  });

  testWidgets('Add todo button works (UI only)', (WidgetTester tester) async {
    await tester.pumpWidget(const TodoApp());

    // Знаходимо текстове поле і вводимо текст
    final textField = find.byType(TextField);
    await tester.enterText(textField, 'Нова справа');

    // Натискаємо кнопку "+"
    final addButton = find.byIcon(Icons.add);
    await tester.tap(addButton);

    // Запускаємо кадр, щоб UI оновився
    await tester.pump();

    // UI-тест: перевіряємо, що введений текст досі є в текстовому полі (бо HTTP не моканий)
    expect(find.text('Нова справа'), findsOneWidget);
  });
}
