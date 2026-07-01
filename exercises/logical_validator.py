# Input age, membership status

age = int(input("Enter your age: ").strip())
membership_status = input("Are you a member? (yes/no): ").lower().strip()

# Check a discount for a membership
discount = 0
is_member = membership_status == "yes"
if age >= 65 and is_member:
    discount = 15
    print("You are eligible for both the senior and member discount!")
elif age >= 65:
    discount = 10 # 5%
    print("You are eligible for the senior discount.")
elif is_member:
    discount = 5
    print("You are eligible for the member discount.")
else:
    print("You are not eligible for any discount.")
