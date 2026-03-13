file = open('C.txt', 'r')
print(file.read())
file.close()

file = open('C.txt', 'r')
print('\n read in parts \n')
print(file.read(8))
file.close()