import socket

target_ip = "127.0.0.1"
port = 4444

# create sender object
sender = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sender.connect((target_ip, port))
while True:
    message = input("Enter message to send:")
    sender.send(message.encode())

    response = sender.recv(1024)
    if not response:
        break
    print(f"response:{response.decode()}")

sender.close()
input("Press Enter to exit....")
