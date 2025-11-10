day1 = int(input())
day2 = int(input())
day3 = int(input())
repeats = 0
if day1 == day2:
    repeats += 1
if day1 == day3:
    repeats += 1
if day2 == day3:
    repeats += 1
print(repeats)