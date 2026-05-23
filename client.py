import socket

from tkinter import *


def send(listbox,entry):
  message = entry.get()
  listbox.insert('end', f"Client: {message}")
  entry.delete(0,END)
  s.send(bytes(message, 'utf-8'))

def recieve(listbox):
    encode_msg = s.recv(50)
    decode_msg = encode_msg.decode("utf-8")
    listbox.insert('end', f"Server: {decode_msg}")


root = Tk()

entry = Entry()
entry.pack(side=BOTTOM)

listbox = Listbox(root)
listbox.pack()


button = Button(text="Send",command=lambda:send(listbox,entry))
button.pack(side=BOTTOM)

r_button = Button(text="Recieve",command=lambda:recieve(listbox))
r_button.pack(side=BOTTOM)

root.title("Client")

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

HOST = "127.0.0.1"
PORT = 1112

s.connect((HOST, PORT))


root.mainloop()

