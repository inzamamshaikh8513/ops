file_read = open('I.txt', 'r')
print("File in read mode- ")
print(file_read.read())
file_read.close()

file_write = open('I.txt', 'w')

file_write.write("file in write mode ")
file_write.write(" Hi! I am a bot")
file_write.close()

file_append = open('I.txt', 'a')

file_append.write("\n File in append mode \n")
file_append.write(" Hi! I am a bot")
file_append.close()