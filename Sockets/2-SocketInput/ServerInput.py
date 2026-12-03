import socket

def Server():
    playing = True
    # get the hostname
    host = socket.gethostbyname(socket.gethostname())
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    host = s.getsockname()[0]
    s.close()
    print(host) # has the ip address fo
    port = 5000  # initiate port no above 1024

    server_socket = socket.socket()  # get instance
    # look closely. The bind() function takes tuple as argument
    server_socket.bind((host, port))  # bind host address and port together
    print("Server enabled...")
    # configure how many client the server can listen simultaneously
    server_socket.listen(2)
    conn, address = server_socket.accept()  # accept new connection
    print("Connection from: " + str(address))    
    while playing:        
        # receive data stream. it won't accept data packet greater than 1024 bytes
        data = conn.recv(1024).decode()
        if not data:
            # if data is not received break
            break
        
        
        if(data == 'w'):
            print("from connected user: " + str(data))
        if(data == 's'):
            print("from connected user: " + str(data))
        if(data == 'a'):
            print("from connected user: " + str(data))
        if(data == 'd'):
            print("from connected user: " + str(data))
        if(data == 'q'):
            print("from connected user: " + str(data))
            playing = False
            print("quitting game")
    conn.close()  # close the connection

Server()