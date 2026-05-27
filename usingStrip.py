#Ask user for their name
name = input("What's your name? ")

#Remove unwanted whitespaces from str
name = name.strip()

#Capitalizes user's name
name = name.capitalize()
name = name.title()


#Say hello to the user
print(f"hello, {name}")