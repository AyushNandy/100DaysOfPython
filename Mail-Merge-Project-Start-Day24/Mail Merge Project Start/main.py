#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: This method will help you: https://www.w3schools.com/python/ref_string_strip.asp

with open("../Mail Merge Project Start/Input/Names/invited_names.txt", mode = "r") as file:
    invited_names = file.readlines()

# Allows us to copy and paste the reference letter.
with open("../Mail Merge Project Start/Input/Letters/starting_letter.txt", mode="r") as sample_letter:
    letter_reference = sample_letter.read()

# Loops around the names so that we store the updated list in a variable
# This variable will then be used in the write function.
for name in invited_names:
    # Gets rid of the \n for our name so that we can make the text file.
    invite_name = name.strip()
    personal_letter = letter_reference.replace("[name]", invite_name)
    print(personal_letter)

    # This will allow us to create a file inside with the corresponding name
    with open(f"../Mail Merge Project Start/Output/ReadyToSend/{invite_name}.txt", mode="w") as file:
        file.write(personal_letter)

