import socket

s = socket.socket()
s.bind(('127.0.0.1', 12345))
s.listen(1)

print("Waiting for client...")
c, addr = s.accept()
print("Connected:", addr)

while True:
    msg = c.recv(1024).decode()
    if msg.lower() == "exit":
        break

    print("Client:", msg)
    reply = input("Server: ")
    c.send(reply.encode())

c.close()
s.close()
