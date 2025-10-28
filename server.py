import socket
import threading


def handle_client(client_socket, addr):
    """Handles communication with a connected client."""
    try:
        while True:
            # Receive and decode client messages
            request = client_socket.recv(1024).decode("utf-8")
            if request.lower() == "close":
                client_socket.send("closed".encode("utf-8"))
                break
            print(f"Received from {addr[0]}:{addr[1]}: {request}")
            # Send response back to client
            response = "accepted"
            client_socket.send(response.encode("utf-8"))
    except Exception as e:
        print(f"Error when handling client {addr[0]}:{addr[1]}: {e}")
    finally:
        client_socket.close()
        print(f"Connection to client {addr[0]}:{addr[1]} closed")


def run_server():
    """Starts the TCP server and listens for incoming connections."""
    server_ip = "127.0.0.1"  # Server IP address
    port = 8000  # Server port number

    try:
        # Create a TCP socket
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        # Bind the socket to the host and port
        server.bind((server_ip, port))
        # Listen for incoming connections
        server.listen()
        print(f"Server listening on {server_ip}:{port}")

        while True:
            # Accept a client connection
            client_socket, addr = server.accept()
            print(f"Accepted connection from {addr[0]}:{addr[1]}")
            # Start a new thread to handle the client
            thread = threading.Thread(target=handle_client, args=(client_socket, addr))
            thread.start()

    except Exception as e:
        print(f"Server error: {e}")
    finally:
        server.close()
        print("Server socket closed.")


if __name__ == "__main__":
    run_server()

