# IN PROGRESS

## Future Plans:
Network honeypot using HTTP OR SSH connection all built using Python and containerized using Docker.

Plans to train a ML model to identify the traffic and acts on it similar to an IPS + IDS or GuardDuty + Lambda type of function.

Start with HTTP honeypot and later transition to track SSH traffic once I'm more skilled

## Progress:
Created and configured socket as a server and a socket as a client, used local host port 127.0.0.1 and a free port (2222)
configured server/socket to accept IPv4 TCP traffic from the client
utilized server/socket to listen and accept traffic, reads and writes up to 1024 bytes from a TCP stream
once it is empty, the connection ends and the server/socket is closed

![alt text](Images/image.png)
![alt text](Images/image-2.png)
![alt text](Images/image-1.png)
base connection

Keep learning the socket library as I go 