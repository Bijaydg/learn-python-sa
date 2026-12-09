email = input("enter your email: ")


email_clean = email.strip().lower()

at_index = email_clean.find("@")

username = email_clean[:at_index]

domain = email_clean[at_index + 1:]

print(f"Cleaned Email: {email_clean}")
print(f"Username: {username}")
print(f"Domain: {domain}")




