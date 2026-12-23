with open("my_file.txt") as file:
    # This command doesn't require any import and allows us to access simple text files.
    # The command makes it so that we don't need to close the file.
    contents = file.read()
    # Allows us to store the contents of our file inside a variable which can be printed.
    print(contents)

#Allows us to append our document
with open("my_file.txt", mode = "a") as file:
    file.write("\nNew text.")
