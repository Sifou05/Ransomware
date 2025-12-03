import os
from cryptography.fernet import Fernet  #This is how we are going to decrypt the files

files = [] #Just making an empty list where all the files we want to decrypt will go

for file in os.listdir():
    if file == "GotYourFiles.py" or file == "supersecretkey.key" or file == "GetThemBack.py": #We want to make sure that the .py file isn't included in the list as well as the file containing the key
        continue
    if os.path.isfile(file):
        files.append(file)

key = Fernet.generate_key()

with open("supersecretkey.key","rb") as key: #Now we have the key in the script
    secretkey = key.read()

for file in files:
    with open(file, "rb") as thefile: #Reading and decrypting the contents of the files
            contents = thefile.read()
            decr_contents = Fernet(secretkey).decrypt(contents)
    with open(file, "wb") as thefile:
            thefile.write(decr_contents)

                    #Just like that we are done and once again, the script should do it's job