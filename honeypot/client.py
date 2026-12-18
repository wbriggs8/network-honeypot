import socket

HOST = "127.0.0.1"
PORT = 2222

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))
    client.sendall(b"Testing Testing") # - turns message into bytes because it only transmits raw bytes, not unicode
    data = client.recv(1024)

print("Recieved", repr(data))

# how will the protocol determine where one command/request ends and another begins?