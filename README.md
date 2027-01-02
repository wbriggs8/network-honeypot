# IN PROGRESS

## Future Plans:
Network honeypot built using Python and containerized using Docker.

Honeypot simulates an exposed AWS-hosted Ollama / LLM inference server that leaks fake AWS credentials

Plans to train a ML model to identify the traffic and acts on it similar to an IPS + IDS or GuardDuty + Lambda type of function.



## Progress:
# What the project is right now:
A local TCP server that accepts a client connection, receives and then echoes data, observes the connections behavior, enforces inactivity handling and disconnects after a certain passed inactivity threshold, measures connection duration, and exposes basic telemetry data in the terminal. The actual detection-engine architecture comes next in the future

# Not implemented yet: 
Docker isolation • structured JSON logging • detection engine/rules • concurrency • AWS deployment • anomaly detection

# Architecture 
![alt text](Images/image-3.png)

# Notes
Created and configured socket as a server and a socket as a client, used local host port 127.0.0.1 and a free port (2222)
configured server/socket to accept IPv4 TCP traffic from the client
utilized server/socket to listen and accept traffic, reads and writes up to 1024 bytes from a TCP stream
once it is empty, the connection ends and the server/socket is closed

Configured timeouts for client to disconnect after a certain time of duration, cleaned up code for error handling and created test_client.py for testing client connections to the server.

Added features that tests the time the client connects, the time the client disconnects and the duration of how long they were connected for. 

Next step is message framing: Delimiter-based framing vs Length-prefix framing vs Fixed-length framing
![alt text](Images/timeout_duration.png)
![alt text](Images/image-2.png)
![alt text](Images/image-1.png)
base connection

Keep learning the socket library as I go 