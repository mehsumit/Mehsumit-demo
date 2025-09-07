from cryptography.fernet import Fernet

def write_key():
	key = Fernet.generate_key()
	with open("key.txt","wb")as key_file:
		key_file.write(key)

def load_key():
	with open("key.txt","rb") as key_file:
		key = key_file.read()

def view():
	with open("password.txt","r") as f:
		data = f.readline()
		print(data)

def add():
	name = input("account name:")
	pwd = input("password:")
	with open("password.txt", "a") as f:
		f.write(name + "|" + pwd +"\n")

while True:
	mode = input("would you like to create or add new password (view,add)? ")
	if mode == "q":
		 break
	if mode == "add":
		add()
	elif mode == "view":
		view()
	else:
		print("invalid mode")