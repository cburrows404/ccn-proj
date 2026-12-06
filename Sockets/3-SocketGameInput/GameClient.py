import keyboard
import socket
import time

def alt_k():
    print('pressed: alt+k')
    
    i = 1
    paused = False

def alt_q(): 
    global exit  # need it to assign `True` to global/external variable instead of creating local variable

    print('pressed: alt+q')
    
    exit = True

def alt_s():
    print('pressed: alt+s')

def client_program():
    print("trying to connect to server")
    # get the host ip
    host = socket.gethostbyname(socket.gethostname())  # as both codes are running on same pc
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    # s.connect(("100.70.52.174",80))
    # host = s.getsockname()[0]
    host = "100.70.52.174"
    s.close()
    port = 5000  # socket server port number

    client_socket = socket.socket()  # instantiate
    client_socket.connect((host, port))  # connect to the server

    print("waiting for keyboard input")
    playing = True
    while playing:
        keyboard.add_hotkey('alt+k', alt_k)
        keyboard.add_hotkey('alt+q', alt_q)
        keyboard.add_hotkey('alt+s', alt_s)

        if keyboard.is_pressed('a'):
            client_socket.send('a'.encode())  # send message
            time.sleep(0.03)
        if keyboard.is_pressed('d'):
            client_socket.send('d'.encode())  # send message
            time.sleep(0.03)
        if keyboard.is_pressed('s'):
            client_socket.send('s'.encode())  # send message
            time.sleep(0.03)
        if keyboard.is_pressed('w'):
            client_socket.send('w'.encode())  # send message
            time.sleep(0.03)
        if keyboard.is_pressed('q'):
            playing = False
            client_socket.send('q'.encode())  # send message
            
    client_socket.close()  # close the connection


if __name__ == '__main__':
    client_program()