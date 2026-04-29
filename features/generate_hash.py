import hashlib

password = input("Enter password: ")

hashed = hashlib.sha256(password.encode()).hexdigest()
print("Your hash:", hashed)