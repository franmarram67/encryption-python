from cryptography.fernet import Fernet
import argparse, os.path, sys, pathlib

parser = argparse.ArgumentParser(description="Encrypt an image")

parser.add_argument("file_to_encrypt")

args = parser.parse_args()

def writeKeyToFile():
    with open('private.key', 'wb') as keyFile:
        key = Fernet.generate_key();
        keyFile.write(key)
        return key
    return ""

if not os.path.isfile('private.key'):
    key = writeKeyToFile()
else:
    with open('private.key', 'rb') as keyFile:
        key = keyFile.read()
        if not key:
            key = writeKeyToFile()

if not os.path.isfile(args.file_to_encrypt):
    sys.exit(1)

fileToEncrypt = args.file_to_encrypt
f = Fernet(key)

with open(fileToEncrypt, 'rb') as file:
    originalFile = file.read()

fileToEncryptPath = pathlib.Path(fileToEncrypt);
finalFileName = fileToEncryptPath.stem + "-encrypted" + fileToEncryptPath.suffix

encryptedFile = f.encrypt(originalFile)
with open(finalFileName, 'wb') as finalFile:
    finalFile.write(encryptedFile)
