import socket
from json_tools import save_connection

host_name = None
port_number = None

# Create the socket
server_connector = socket.socket()
server_address = None

def get_new_host() -> tuple[str, int]:
    is_valid_port = False

    new_host = input('New Host to Service From: ')

    while (not is_valid_port):
        try:
            new_port = int(input('What Port to Pair With: '))
            if (new_port < 1 or new_port > 1000): # Arbitrary but just a range for now
                raise ValueError
            else:
                is_valid_port = True
        except ValueError as error:
            print('Please input a valid port number (1-1000)')
            pass

    return (new_host, new_port)

if __name__ == '__main__':
    print('Hello World!')
    address = get_new_host()
    print('New Address: ', address)