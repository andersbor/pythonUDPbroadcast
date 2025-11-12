from socket import *
import time

BROADCAST_IP = '255.255.255.255' #special IP address for broadcast
PORT = 17000

sock_sender = socket(AF_INET, SOCK_DGRAM)
sock_sender.setsockopt(SOL_SOCKET, SO_BROADCAST, 1)

for i in range(10):
    message: str = f"broadcast message {i}"
    sock_sender.sendto(message.encode(), (BROADCAST_IP, PORT))
    time.sleep(2) # sleep for 2 seconds between messages

sock_sender.close()