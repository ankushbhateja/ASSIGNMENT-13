#  Complete screen recording of the code with working output
#  https://drive.google.com/file/d/1tDG_9CfOT97ZzOwsOc9jn4tg4wGJojZI/view?usp=sharing





import socket
from tkinter import *



def send(listbox,entry):
  message = entry.get()
  listbox.insert('end', f"Server: {message}")
  entry.delete(0,END)
  client.send(bytes(message, "utf-8"))

def recieve(listbox):
    encode_msg = client.recv(50)
    decode_msg = encode_msg.decode("utf-8")
    listbox.insert('end', f"Client: {decode_msg}")

root = Tk()

entry = Entry()
entry.pack(side=BOTTOM)

listbox = Listbox(root)
listbox.pack()


button = Button(text="Send",command=lambda:send(listbox,entry))
button.pack(side=BOTTOM)

r_button = Button(text="Recieve",command=lambda:recieve(listbox))
r_button.pack(side=BOTTOM)

root.title("Server")

s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)


HOST = "127.0.0.1"
PORT = 1112

s.bind((HOST,PORT))

s.listen(4)
client, address = s.accept()

root.mainloop()














