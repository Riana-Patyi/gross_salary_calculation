# Get the Name from the user
name = input("How can I call you?")

# Get the working hours from the user
hrs = input("How much your working hours?")

# Transform the string to number

hrs = int(hrs)

# Rate
rph = 2.95

#Calculating and print the result
print(name, "your gross salary is:", hrs * rph)