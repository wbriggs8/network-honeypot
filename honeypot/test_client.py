import socket
import time

HOST = "127.0.0.1"
PORT = 2222

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
    client.connect((HOST, PORT))

    for i in range(4):
        time.sleep(5)

        client.sendall(b"Testing")
        data = client.recv(1024)

        print(f"Received: {data}")
