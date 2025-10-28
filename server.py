import socket
import threading

# GLobal list to track all connected clients
clients = []
clients_lock = threading.Lock() # For thread safety

def broadcast_message(message, sender_socket=None):  # Broadcast function
    """Send message to all connected clients except sender"""
    with clients_lock:
        # Create a copy to avoid issues during iteration
        clients_copy = clients.copy()
    
    for client in clients_copy:
        # Don't send the message back to the sender
        if client != sender_socket:
            try:
                client.send(message.encode("utf-8"))
            except:
                # Remove broken connections
                with clients_lock:
                    if client in clients:
                        clients.remove(client)

def handle_client(client_socket, addr):
    #Handles communication with a connected client.
    try:
        # Add client to list
        with clients_lock:
            clients.append(client_socket)
         
        # Notify all that a new user has joined   
        broadcast_message(f"User {addr[1]} joined the chat!", client_socket)
        while True:
            # Receive and decode client messages
            request = client_socket.recv(1024).decode("utf-8")
            if request.lower() == "close":
                client_socket.send("closed".encode("utf-8"))
                break
            
            print(f"Received from {addr}: {request}")
            
            # Broadcast message
            broadcast_message(f"User {addr[1]}: {request}", client_socket)
            
    except Exception as e:
        print(f"Error: {addr[0]}:{addr[1]}: {e}")
    finally:
        # Remove client from list
        with clients_lock:
            if client_socket in clients:
                clients.remove(client_socket)
        
        # Broadcast that user has left
        broadcast_message(f"User {addr[1]} left the chat!")
        
        client_socket.close()
        print(f"Connection to {addr} closed")

def run_server():
    #Starts the TCP server and listens for incoming connections.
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

