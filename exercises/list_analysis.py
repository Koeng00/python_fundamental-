
list_number = []
for i in range(5):
    user_input = int(input(f"Enter a number {i+1}: "))
    list_number.append(user_input)


evens = []
sum_even = 0
sum_odd = 0
for num in list_number:
    if num % 2 == 0: # % modulo
        evens.append(num)
    else:
        sum_odd += num

for number in evens:
    sum_even = sum_even + number

print(list_number)
print(evens)
print(f"Sum of evens: {sum_even}")
print(f"Sum of odds: {sum_odd}")