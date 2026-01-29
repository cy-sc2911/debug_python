# TASK 1
# For loop that iterates over a range of numbers
# and displays a message each iteration

"""  Below is the wrong code snippet:
for i in range(10)
    print("Connection cannot be established")
"""

# Corrected code snippet: Syntax error
for i in range(10):
    print("Connection cannot be established")

# TASK 2
# Assign `usernames_list` to a list of usernames

""" Below is the wrong code snippet:
usernames_list = ["djames", "jpark", "tbailey", "zdutchma "esmith", "srobinso", "dcoleman", "fbautist"]
"""
# Corrected code snippet: Syntax error
usernames_list = ["djames", "jpark", "tbailey", "zdutchma", "esmith", "srobinso", "dcoleman", "fbautist"]

# Display `usernames_list`
print(usernames_list)

# TASK 3
# Display a message in upper case 

""" Below is the wrong code snippet:
print("update needed".upper()
"""
# Corrected code snippet: Syntax error
print("update needed".upper())

# TASK 4
# Assign `usernames_list` to a list of usernames that represent approved users

usernames_list = ["djames", "jpark", "tbailey", "zdutchma", "esmith", "srobinso", "dcoleman", "fbautist"]

# Assign `username` to a specific username 

username = "esmith"

# For loop that iterates over the elements of `usernames_list` and determines whether each element corresponds to an approved user

""" Below is the wrong code snippet:
for name in username_list:

    # Check if `name` matches `username` 
    # If it does match, then display a message accordingly 

    if name = username:
    print("The user is an approved user")
"""
# Corrected code snippet: Syntax error
for name in usernames_list:
    if name == username:
        print("The user is an approved user")

# TASK 5
# Assign `usernames_list` to a list of usernames

usernames_list = ["elarson", "bmoreno", "tshah", "sgilmore", "eraab"]

# Assign `username` to a specific username

username = "eraab"

# Determine whether `username` is the final username in `usernames_list` 
# If it is, then display a message accordingly 

""" Below is the wrong code snippet:
if username == usernames_list[5]:
    print("This username is the final one in the list.")
"""

# Corrected code snippet: Logic error
if username == usernames_list[4]:
    print("This username is the final one in the list.")

# TASK 6
# Assign `import_file` to the name of the text file

import_file = "allow_list.txt"

# Assign `remove_list` to a list of IP addressess that are no longer allowed to access the network 

remove_list = ["192.168.97.225", "192.168.158.170", "192.168.201.40", "192.168.58.57"]

# With statement that reads in the text file and stores its contents as a list in `ip_addresses` 

""" Below is the wrong code snippet:
with open(import_file, "r") as file
    ip_addresses = file.read()
"""
# Corrected code snippet: Syntax error
with open(import_file, "r") as file:
    ip_addresses = file.read()

# Convert `ip_addresses` from a string to a list

""" Below is the wrong code snippet:
ip_addresses = split.ip_addresses()
"""

# Corrected code snippet: Logic error
ip_addresses = ip_addresses.splitlines()

# For loop that iterates over the elements in `remove_list`,
# checks if each element is in `ip_addresses`,
# and removes each element that corresponds to an IP address that is no longer allowed

for element in remove_list:
    if element in ip_addresses:
        ip_addresses.remove(element)

# Display `ip_addresses` after the removal process

print(ip_addresses)

# TASK 7
# Assign `system` to a specific operating system as a string

system = "OS 2"

# Assign `patch_schedule` to a list of patch dates in order of operating system

patch_schedule = ["March 1st", "April 1st", "May 1st"]

# Conditional statement that checks which operating system is stored in `system` and displays a message showing the corresponding patch date 

""" Below is the wrong code snippet:
if system == "OS 1":
    print("Patch date:", patch_schedule[2])

elif system == "OS 2":
    print("Patch date:", patch_schedule[0])

elif system == "OS 3":
    print("Patch date:", patch_schedule[2])
"""

# Corrected code snippet: Logic error
if system == "OS 1":
    print("Patch date:", patch_schedule[0])

elif system == "OS 2":
    print("Patch date:", patch_schedule[1])

elif system == "OS 3":
    print("Patch date:", patch_schedule[2])