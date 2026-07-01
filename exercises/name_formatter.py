first_name: str = input("Enter your first name: ").strip()
last_name: str = input("Enter your last name: ").strip()
full_name: str =f"{first_name} {last_name}"
fullname_title_case = full_name.title()
characters = len(full_name.replace(" ", ""))
nickname = (first_name[0:3] + last_name[0:2]).lower()

print(f"Full name: {full_name}")
print(f"Full name in title case: {fullname_title_case}")
print(f"Number of characters (excluding spaces): {characters}")
print(f"Nickname: {nickname}")
