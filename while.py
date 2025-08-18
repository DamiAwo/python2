# count = 1

# while count <= 5:
#     print(count)
    # count += 1 ###trigger stop

password = ""

while password != "admin123":
    password = input("Enter the password: ")

print("Access granted!")

# asks the user to enter a password
# They have only 3 attempts
# If they get it right (i.e. "admin123"), print "Access granted!"
# If they use up all 3 tries without getting it right, print "Access denied. Too many wrong attempts."




password=input('Enter a password?:')
attempt=0
while password!='admin123':
    if attempt==3:
    print( 'ACCESS DENIED')