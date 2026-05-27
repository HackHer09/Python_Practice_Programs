#Ask user's name
name = input("What's your name? ").strip().title()

#Splits fname and lname
first , last = name.split(" ")

#Say hello to the user
print(f"hello, {name}")

print(f"hello, {first}")