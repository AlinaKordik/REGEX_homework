import pandas as pd
import re

# 1. Загрузка CSV файла
df = pd.read_csv('phonebook_raw.csv', encoding='utf-8')

column_1 = 'lastname'
column_2 = 'firstname'
column_3 = 'surname'
column_phone = 'phone'
new_phone_number = []

# 2. Объединение существующих, в исходном файле, столбцов в один и разденение на заданные столбцы соответсвенно.

df['Combined'] = df[['lastname', 'firstname', 'surname']].apply(lambda row: ' '.join(row.dropna().astype(str)), axis=1)
df[['lastname', 'firstname', 'surname']] = df['Combined'].str.split(' ', expand=True)

new_order = ['lastname', 'firstname', 'surname']

# Соединение столбцов вместе

existing_cols = [col for col in new_order if col in df.columns]
other_cols = [col for col in df.columns if col not in existing_cols]
df = df[existing_cols + other_cols]

# 3. Чиста столбцов от дубликатов и удаление df['Combined']

df.drop_duplicates(subset=['lastname', 'firstname'], keep='last', inplace=True)

del df['Combined']

# 4. Меняем старые номера телефонов на шаблонный, используя регулярные выражения
phone_pattern = re.compile(
    r'(\+7|8)?\s*\(?(\d{3})\)?\s*\D?(\d{3})[-\s+]?(\d{2})-?(\d{2})((\s)?\(?(доб.)?\s?(\d+)\)?)?')
phone_substitution = r'+7(\2)\3-\4-\5\7\8\9'

for value in df['phone']:
    new_phone = phone_pattern.sub(phone_substitution, str(value))
    new_phone_number.append(new_phone)
df['phone'] = new_phone_number

# 4. Сохранение в новый CSV файл
df.to_csv('phonebook.csv', index=False, encoding='utf-8')

print("Обработка завершена. Результат в 'phonebook.csv'")
