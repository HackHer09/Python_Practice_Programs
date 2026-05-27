x = float(input("What's x? "))
y = float(input("What's y? "))

#rounds numbers
z = round(x / y ,2)

#prints with commas according to place value
print(f"{z:,}")

print(f"{z:.2f}")