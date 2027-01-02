import socket
from time import localtime, monotonic, strftime

# think of a socket as an endpoint for sending and receiving bytes
HOST = "127.0.0.1"
PORT = 2222
IDLE_TIMEOUT = 10.0
RECV_SIZE = 1024
BACKLOG = 1

def handle_client(conn, addr):
    connect_start = monotonic()
    connect_time_of_day = strftime("%I:%M:%S %p", localtime())
            
    with conn:
        print(f"[{connect_time_of_day}] Client {addr} connected.")
        conn.settimeout(IDLE_TIMEOUT)
                
        try:
            while True:
                data = conn.recv(RECV_SIZE)  # how many bytes do I want read at a time goes back to question below
                if not data: break
                    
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

def run_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # - stops WinError 10048 because when a tcp server shuts down, the port is unusable for a certain amount of time
            # binds the host and port to the server
            server.bind((HOST, PORT))
            # tells the server to listen on port 2222, maybe set a timed queue? decision for later
            server.listen(BACKLOG)
            print(f"Listening on {HOST}:{PORT}...")

            while True:
                conn, addr = server.accept()
                handle_client(conn, addr)

if __name__ == "__main__":
    run_server()

# question for myself, what kind of behavior do I need the server/socket to handle?
# What assumptions is my server currently making about the client?
