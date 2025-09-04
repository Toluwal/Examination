# first_name = input("What is your first name?: ").lower()
# last_name = input("what is your last name?: ").lower()
# domain_name = "@pg.funaab.edu.ng"
# user_name = first_name + " " + last_name
# var1 = first_name[:3]
# var2 = last_name[-3:]
# email = var1 + var2 + domain_name
# print(email)
# school_email = input("What is your school email address?: ")
# if school_email == email:
#     print(f"Valid email address: {school_email}")
# else:
#     print("invalid email. Enter the correct email address")

# print(f"----School Email Address-------\nUser name:\t{user_name}\nDomain name:\t{domain_name}\nEmail address:\t{school_email}")

email = input("What is your email ?").split("@")
user_name, domain = email
if user_name and domain:
    print(f"\nUsername: {user_name}\nDomain: {domain}")
else:
    print(f"Invalid email format. Please enter your email again.")
