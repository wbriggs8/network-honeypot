import socket
from time import localtime, monotonic, strftime

# think of a socket as an endpoint for sending and receiving bytes
HOST = "127.0.0.1"
PORT = 2222

# opens socket and automatically closes it when done
with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # - stops WinError 10048 because when a tcp server shuts down, the port is unusable for a certain amount of time
    # binds the host and port to the server
    server.bind((HOST, PORT))
    # tells the server to listen on port 2222, maybe set a timed queue? decision for later
    server.listen(1)
    print(f"Listening on {HOST}:{PORT}...")
    # ---------- SERVER AND CLIENT LOGIC SEPERATED ----------
    while True:
        conn, addr = server.accept()  # seperates the accept by the connection and address
        connect_start = monotonic()
        connect_time_of_day = strftime("%I:%M:%S %p", localtime())
        
        with conn:
            print(f"[{connect_time_of_day}] Client {addr} connected.")
            conn.settimeout(10.0)
            
            try:
                while True:
                    data = conn.recv(1024)  # how many bytes do I want read at a time goes back to question below
                    if not data:
                        break
                    print(f"Received {len(data)} bytes: {repr(data)}")
                    # gives me up to 1024 bytes currently available from the TCP stream
                    conn.sendall(data)
                    
            except socket.timeout:
                print(f"Client {addr} timed out due to inactivity. Disconnecting...")
            except ConnectionResetError:
                print(f"Client {addr} forcibly closed the connection.")
            except Exception as e:
                # unexpected failure I haven't accounted for yet
                print(f"Error handling client: {e}")
            finally:
                duration = monotonic() - connect_start
                disconnect_time_of_day = strftime("%I:%M:%S %p", localtime())

                print(f"[{disconnect_time_of_day}] Client {addr} disconnected.")
                print(f"Total connection duration: {duration:.2f} seconds")


# question for myself, what kind of behavior do I need the server/socket to handle?
# What assumptions is my server currently making about the client?
