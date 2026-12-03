    from pynput import keyboard
import socket
import time


def client_program():
    #host = socket.gethostname()  # as both code is running on same pc
    #print(host)
    print("trying to connect to server")
    host = "192.168.1.138"
    port = 12345  # socket server port number

    client_socket = socket.socket()  # instantiate
    client_socket.connect((host, port))  # connect to the server

    print("waiting for keyboard input")
    while keyboard.read_key() != 'q':

        if keyboard.is_pressed('a'):
            client_socket.send('a'.encode())  # send message
            time.sleep(0.1)
        if keyboard.is_pressed('d'):
            client_socket.send('d'.encode())  # send message
            time.sleep(0.1)
        if keyboard.is_pressed('s'):
            client_socket.send('s'.encode())  # send message
            time.sleep(0.1)
        if keyboard.is_pressed('w'):
            client_socket.send('w'.encode())  # send message
            time.sleep(0.1)

    client_socket.close()  # close the connection


recording = False
v = [0]
m = 0

def start_recording():
    recording = True
    m = time.time()

def stop_recording():
    recording = False
    print("Stopped recording")

def on_press(key):
    if key == 'e':
        if recording:
            stop_recording()
        else:
            start_recording()
    elif key == keyboard.Key.space and recording:
        v.append(time.time() - m)


listener = keyboard.Listener(on_press=on_press)
listener.start()
listener.join() # This will prevent main process to end

if __name__ == '__main__':
    #client_program()
    pass