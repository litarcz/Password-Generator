import string,random

allowed_chars = list(string.digits + string.ascii_lowercase + string.ascii_uppercase)
password = ""

for i in range(5*5):
    random.shuffle(allowed_chars)
    password += allowed_chars[0] + allowed_chars[len(allowed_chars)-1]

print(password)