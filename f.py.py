#!/usr/bin/env python
# coding: utf-8

# In[12]:


# %load https://dub.sh/ch-5
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad,unpad
from Crypto import Random

d=b'khalidalii'
key=Random.new().read(AES.block_size)

enc=AES.new(key,AES.MODE_CBC)
ct=enc.encrypt(pad(d,AES.block_size))

f=open("66s22211.bin","wb")
f.write(enc.iv)
f.write(key)
f.write(ct)
f.close()

print("IV",enc.iv)
print("key",key)
print("ct",ct)


#decryption

f=open("66s22211.bin","rb")
iv=f.read(16)
key=f.read(16)
ct=f.read()
f.close()


print("IV",iv)
print("key",key)
print("ct",ct)


dec=AES.new(key,AES.MODE_CBC,iv)
pt=unpad(dec.decrypt(ct),AES.block_size)
print("pt",pt)


# In[ ]:


# %load https://dub.sh/ch-6
from Crypto.Cipher import PKCS1_OAEP
from Crypto.PublicKey import RSA

key=RSA.generate(2048)
private_key=key.exportKey("PEM")
publick_key=key.publickey().exportKey("PEM")

f=open("privproduct.bin","wb")
f.write(private_key)
f.close()

f=open("publproduct.bin","wb")
f.write(publick_key)
f.close()

m=b'Offer for month of August 2024'
#if input use this m= input('Enter text').encode('utf-8')

key=RSA.importKey(open("publproduct.bin").read())
enc=PKCS1_OAEP.new(key)
ct=enc.encrypt(m)
print(ct)

key=RSA.importKey(open("privproduct.bin").read())
dec=PKCS1_OAEP.new(key)
pt=dec.decrypt(ct)
print (pt)


# In[ ]:


# %load https://dub.sh/ch-7
#sha256
import hashlib
m=b'UTAS-Shinas'
h=hashlib.sha256(m)
print('Digest',h.digest())
print('Hexdigest',h.hexdigest())

#MD5
import hashlib
m=b'UTAS-Shinas'
h=hashlib.md5(m)
print('Digest',h.digest())
print('Hexdigest',h.hexdigest())

#hashlib
import hashlib
blocksize = 65536
hasher = hashlib.sha256()
f=open("kkk.zip","rb")
buf=f.read(65536)
while len(buf) > 0:
    hasher.update(buf)
    buf=f.read(blocksize)
    print(hasher.hexdigest())
    


# In[ ]:





# In[ ]:


# %load https://dub.sh/ch-8
#HMAC -Sender side
import hashlib, hmac, json

key = input('Enter the key :')
message = input('Enter the message :')

key_bytes = bytes(key, encoding='utf-8')
msg_bytes = bytes(message, encoding='utf-8')

hmac_sha256 = hmac.new(key_bytes, msg_bytes, digestmod=hashlib.sha256)

hash_value = hmac_sha256.hexdigest()

authenticated_msg = {'message': message, 'hash_value': hash_value}

json_msg = json.dumps(authenticated_msg)

print(json_msg)

f = open("message.json", "w")
f.write(json_msg)
f.close()

#HMAC -Receiver side
import hashlib
import hmac
import json

f = open("message.json", "r")
json_file = f.read()
f.close()

json_msg = json.loads(json_file)

key = input('Enter the key :')

key_bytes = bytes(key, encoding='utf-8')
msg_bytes = bytes(json_msg['message'], encoding='utf-8')

hmac_sha256 = hmac.new(
    key_bytes,
    msg_bytes,
    digestmod=hashlib.sha256
)

hash_value = hmac_sha256.hexdigest()

if hash_value == json_msg['hash_value']:
    print(msg_bytes.decode('utf-8'), 'is a trusted message')


# In[ ]:


# %load https://dub.sh/ch-13
#client UDP enc
import socket, os
from cryptography.fernet import Fernet

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

key = input("Enter the secret key: ")
f = Fernet(key)

while True:
    data = str(input("Enter message to send or type 'exit': ")).encode()
    ciphertext = f.encrypt(data)
    s.sendto(ciphertext, (socket.gethostname(), 1234))
    if data == b'exit':
        break

s.close()
os._exit(0)


#server UDP enc
import socket, os
from cryptography.fernet import Fernet
import hashlib

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind((socket.gethostname(), 1234))
print("Waiting to receive messages...")

key = Fernet.generate_key()
f = Fernet(key)
print("The key is :", str(key, 'utf-8'))

while True:
    (data, addr) = s.recvfrom(1024)
    h = hashlib.sha256(data)
    plaintext = f.decrypt(data)
    msg = str(plaintext, 'utf-8')
    print("Received message: " + msg)
    if msg == "exit":
        break

s.close()
os._exit(0)


# In[ ]:


# %load https://dub.sh/ch-13
#client UDP enc
import socket, os
from cryptography.fernet import Fernet

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

key = input("Enter the secret key: ")
f = Fernet(key)

while True:
    data = str(input("Enter message to send or type 'exit': ")).encode()
    ciphertext = f.encrypt(data)
    s.sendto(ciphertext, (socket.gethostname(), 1234))
    if data == b'exit':
        break

s.close()
os._exit(0)


#server UDP enc
import socket, os
from cryptography.fernet import Fernet
import hashlib

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind((socket.gethostname(), 1234))
print("Waiting to receive messages...")

key = Fernet.generate_key()
f = Fernet(key)
print("The key is :", str(key, 'utf-8'))

while True:
    (data, addr) = s.recvfrom(1024)
    h = hashlib.sha256(data)
    plaintext = f.decrypt(data)
    msg = str(plaintext, 'utf-8')
    print("Received message: " + msg)
    if msg == "exit":
        break

s.close()
os._exit(0)


# In[ ]:




