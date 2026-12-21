import socket

# Server IP address and port number
HOST = "127.0.0.1"
PORT = 5050

# Create a TCP socket
client_socket = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

try:
    # Connect to DNS server
    client_socket.connect((HOST, PORT))

    # Get domain name from user
    domain = input("Enter domain name: ")

    # Send domain name to server
    client_socket.sendall(domain.encode())

    # Receive response from server
    response = client_socket.recv(1024).decode()

    print("Server Response:", response)

except ConnectionRefusedError:
    print("Error: DNS Server is not running.")

finally:
    client_socket.close()