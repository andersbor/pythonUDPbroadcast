from socket import *

PORT = 17000

sock_receiver = socket(AF_INET, SOCK_DGRAM)
sock_receiver.bind(('', PORT))
print(f'Listening for UDP messages on port {PORT}')

while True:
    msg, clientAdr = sock_receiver.recvfrom(3000)
    message_str: str = msg.decode()
    print(f'Message from {clientAdr}: {message_str}')
    # broadcast is one way traffic; no response is sent back