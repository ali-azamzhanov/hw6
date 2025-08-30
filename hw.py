
# 1. Цикл for + range (FizzBuzz)
print("1. FizzBuzz")
for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)
print("-" * 40)

# 2. Списки (list)
print("2. Списки (list)")
numbers = [12, 7, 45, 8, 0, 23, 71]
even = [num for num in numbers if num % 2 == 0]
odd = [num for num in numbers if num % 2 != 0]
print("Четные числа:", even)
print("Нечетные числа:", odd)
print("Максимальное:", max(numbers))
print("Минимальное:", min(numbers))
print("-" * 40)

# 3. Строка (str)
print("3. Строка (str)")
word = "programming"
for letter in word:
    print(letter)
print("Буква 'g' встречается:", word.count("g"), "раз(а)")
print("-" * 40)

# 4. Кортеж (tuple)
print("4. Кортеж (tuple)")
cities = ("Bishkek", "Osh", "Karakol", "Naryn", "Batken")
for city in cities:
    print(city)
if "Osh" in cities:
    print("Osh есть в кортеже!")
else:
    print("Osh нет в кортеже.")
print("-" * 40)

# 5. Множества (set)
print("5. Множества (set)")
cars = {"BMW", "Mercedes", "Tesla", "Toyota"}
cars.add("Honda")
cars.remove("Tesla")
for car in cars:
    print(car)
print("-" * 40)

# 6. Словарь (dict)
print("6. Словарь (dict)")
student = {
    "name": "Ali",
    "age": 20,
    "group": "CS-101"
}
student["city"] = "Bishkek"
student["age"] = 21
del student["group"]
for key, value in student.items():
    print(f"{key}: {value}")
print("-" * 40)
