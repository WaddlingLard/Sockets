import socket
import threading
from json_tools import save_connection
from address_class import Address

DEFAULT_NUMBER_OF_ACTIVE_CONNECTIONS: int = 5
DEFAULT_TIMEOUT_FOR_WAITING_CONNECTION: int = 10

host_name: str | None = None
port_number: int | None = None

# Create the socket
server_connector: socket.socket = socket.socket()
server_address: Address | None = None

current_connection: socket.socket | None = None
current_connections: list[socket.socket] | None = None
current_hosted_address: Address | None = None

def get_new_host() -> Address:

    new_port = None
    new_host = None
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

    return { 'host': new_host, 'port': new_port }

if __name__ == '__main__':

    connection_established = False
    
    try:
        server_address = get_new_host()

        print('New Address: ', server_address)
        print('Attempting to connect to the address...')
        
        while (not connection_established):
            try:
                if (server_address == None):
                    raise Exception('Failed to get the new server address!')

                server_connector.bind((server_address['host'], server_address['port']))
                server_connector.listen(DEFAULT_NUMBER_OF_ACTIVE_CONNECTIONS) # Allow for 5 (DEFAULT_NUMBER_OF_ACTIVE_CONNECTIONS) unaccepted connections before rejecting
                connection_established = True
            except socket.gaierror as error:
                print('Failed to connect to the address, getting new address!')
            except Exception as error:
                print('Failed to get the address, attempting a new retrieval')

        # For now this is a single connection implementation
        print(f'Connection Established on port: {server_address['port']}')

        # Save this address for clients to access locally
        save_connection(server_address)

        # Set timeout for waiting on connection
        server_connector.settimeout(DEFAULT_TIMEOUT_FOR_WAITING_CONNECTION)
        
        # Attempt to connect to user
        try:
            print('Waiting for client connection...')
            current_connection, current_hosted_address = server_connector.accept()
        except socket.timeout as timeout:
            print('Connection Timed Out!')
            exit()

        print(f'Server hosting now on: {current_hosted_address}')

    except KeyboardInterrupt as interrupt:
        if (connection_established and current_connection != None):
            current_connection.close()