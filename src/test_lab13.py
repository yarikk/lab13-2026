import unittest
from src.lab13 import merge_dicts


class TestMergeDicts(unittest.TestCase):
  """
  Тести для функції merge_dicts.
  """
  def test_unique_keys(self):
    # Перевіряю об'єднання словників з різними ключами
    self.assertEqual(merge_dicts({"a": 1}, {"b": 2}), {"a": 1, "b": 2})

  def test_overlapping_keys(self):
    # Перевіряю, що значення однакового ключа перезаписується з другого словника
    self.assertEqual(merge_dicts({"a": 1, "b": 2}, {"b": 20, "c": 3}), {"a": 1, "b": 20, "c": 3})

  def test_empty_dicts(self):
    # Перевіряю роботу з порожніми словниками
    self.assertEqual(merge_dicts({"a": 1}, {}), {"a": 1})
    self.assertEqual(merge_dicts({}, {}), {})

  def test_invalid_types(self):
    # Перевіряю виклик помилки TypeError, якщо передано не словник
    with self.assertRaises(TypeError):
      merge_dicts([1, 2], {"a": 1})


class TestMergeDictsEdgeCases(unittest.TestCase):
  """
  Додатковий тестовий набір для граничних випадків.
  """
  def test_original_not_modified(self):
    # Створюю два словники та об'єднуємо їх
    d1 = {"a": 1}
    d2 = {"b": 2}
    merge_dicts(d1, d2)
    self.assertEqual(d1, {"a": 1})


def suite():
  # Об'єдную обидва тестові класи в один тестовий набір
  test_suite = unittest.TestSuite()
  loader = unittest.TestLoader()
  test_suite.addTests(loader.loadTestsFromTestCase(TestMergeDicts))
  test_suite.addTests(loader.loadTestsFromTestCase(TestMergeDictsEdgeCases))
  return test_suite


if __name__ == '__main__':
  unittest.main()