import socket
# think of a socket as an endpoint for sending and receiving bytes
HOST = "127.0.0.1"
PORT = 2222
# opens socket and automatically closes it when done
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    # binds the host and port to the server
    server.bind((HOST, PORT))
    # tells the server to listen on port 2222, maybe set a timed queue? decision for later
    server.listen(1)
    conn, addr = server.accept() # seperates the accept by the connection and address
    with conn:
        print(f"Connected at {addr}")
        while True:
            data = conn.recv(1024) # how many bytes do I want read at a time goes back to question below
            print(f"Received {len(data)} bytes: {repr(data)}")
            if not data: break 
            # gives me up to 1024 bytes currently available from the TCP stream
            conn.sendall(data) # writes bytes back till there is not bytes left to receive and the connection is closed

# question for myself, what kind of behavior do I need the server/socket to handle?
# What assumptions is my server currently making about the client?

