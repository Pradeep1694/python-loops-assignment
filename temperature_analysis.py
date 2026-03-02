# Name: [Pradeep]
# Roll Number: [2602918]
# Assignment: Python Loops & Automation - Subjective Question
temperatures = [28, 32, 35, 29, 31, 27, 30]
print("===Task 1: Find Maximum and Minimum ====")
highest = temperatures[0]
lowest = temperatures[0]

for temp in temperatures:
    if temp > highest:
        highest = temp
    if temp < lowest:
        lowest = temp

print(f"Highest temperature: {highest}°C")
print(f"Lowest temperature: {lowest}°C")


temperatures = [28, 32, 35, 29, 31, 27, 30]
print("\n===== Task 2: Count Hot Days =====")
hot_days = 0
for temp in temperatures:
    if temp >= 30:
        continue
    hot_days += 1

print(f"Hot Days (>30°C): {hot_days}")



temperatures = [28, 32, 35, 40, 31, 33, 30]
print("\n===== Task 3: Alert System =====")
hot_days = 0
for day in range(len(temperatures)):
    temp = temperatures[day]
    if temp >= 40:
        break
    if temp >= 30:
        hot_days += 1

print(f"Hot days before alert: {hot_days}")
print(f"Alert! Extremely 40°C detected on day: {day + 1}")
