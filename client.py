import socket
import threading

def receive_messages(client_socket): # Function to recieve messages in background
    while True:
        try:
            response = client_socket.recv(1024).decode("utf-8")
            if response.lower() == "closed":
                break
            print(f"\n{response}\nEnter message: ", end="")
        except:
            break

def run_client():
    # create a socket object
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server_ip = "127.0.0.1"  # replace with the server's IP address
    server_port = 8000  # replace with the server's port number
    
    # establish connection with server
    client.connect((server_ip, server_port))

    try:
        # Start thread to receive messages
        receive_thread = threading.Thread(target=receive_messages, args=(client,))
        receive_thread.daemon = True
        receive_thread.start()
        
        print("Connected to chat! Type messages and press Enter.")
        
        while True:
            # get input message from user and send it to the server
            msg = input("Enter message: ")
            client.send(msg.encode("utf-8")[:1024])

            # receive message from the server
            response = client.recv(1024)
            response = response.decode("utf-8")

            # if server sent us "closed" in the payload, we break out of
            # the loop and close our socket
            if response.lower() == "closed":
                break

            print(f"Received: {response}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        # close client socket (connection to the server)
        client.close()
        print("Connection to server closed")

run_client()
