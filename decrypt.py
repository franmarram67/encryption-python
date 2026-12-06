from cryptography.fernet import Fernet
import argparse, os.path, sys, pathlib

parser = argparse.ArgumentParser(description="Decrypt an image")

parser.add_argument("file_to_decrypt")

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

if not os.path.isfile(args.file_to_decrypt):
    sys.exit(1)

fileToDecrypt = args.file_to_decrypt
f = Fernet(key)

with open(fileToDecrypt, 'rb') as file:
    originalFile = file.read()

fileToDecryptPath = pathlib.Path(fileToDecrypt);
finalFileName = fileToDecryptPath.stem + "-decrypted" + fileToDecryptPath.suffix

decryptedFile = f.decrypt(originalFile)
with open(finalFileName, 'wb') as finalFile:
    finalFile.write(decryptedFile)
