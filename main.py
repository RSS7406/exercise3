# Список файлов для обработки
files = ['1.txt', '2.txt', '3.txt']

print("Исходные файлы:", files)

# Получаем информацию о каждом файле
file_data = []
for file in files:
    with open(file, 'r', encoding='utf-8') as f:
        lines = f.readlines()
        file_data.append({
            'name': file,
            'lines_count': len(lines),
            'content': ''.join(lines)
        })

# Сортируем файлы по количеству строк
file_data.sort(key=lambda x: x['lines_count'])

print("\nФайлы после сортировки по количеству строк:")
for data in file_data:
    print(f"{data['name']}: {data['lines_count']} строк")

# Создаем результирующий файл
with open('result.txt', 'w', encoding='utf-8') as result:
    for data in file_data:
        # Записываем служебную информацию
        result.write(f"{data['name']}\n")
        result.write(f"{data['lines_count']}\n")
        
        # Записываем содержимое файла
        result.write(data['content'])
        
        # Добавляем пустую строку между файлами
        result.write("\n")

print("\nРезультирующий файл 'result.txt' создан!")

# Выводим содержимое result.txt в терминал
print("\n" + "="*50)
print("СОДЕРЖИМОЕ ФАЙЛА result.txt:")
print("="*50)

with open('result.txt', 'r', encoding='utf-8') as result_file:
    content = result_file.read()
    print(content)

print("="*50)