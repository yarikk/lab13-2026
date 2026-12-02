def merge_dicts(dict1, dict2):
  """
  Об'єднує два словники в один новий словник.

  Args:
    dict1: Перший словник.
    dict2: Другий словник.

  Returns:
    Новий об'єднаний словник.
  """
  # Перевірка, що обидва аргументи є словниками
  if not isinstance(dict1, dict) or not isinstance(dict2, dict):
    raise TypeError("Обидва аргументи мають бути словниками.")
  
  # Копіюю перший словник і додаємо елементи з другого
  result = dict1.copy()
  result.update(dict2)
  return result