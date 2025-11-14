import json
from address_class import Address

open_connections_filename: str = 'open_connections.json'
active_connections: list[Address] = []

def is_connection_new(connection: Address, list_of_connections: list[Address]):
    for saved_connection in list_of_connections:
        if (saved_connection['host'] == connection['host'] and saved_connection['port'] == connection['port']):
            return False
    return True

def save_connection(connection: Address, active_connections_file: str = open_connections_filename):
    if (not is_connection_new(connection, active_connections)):
        print('Connection already exists!')
        return
    
    # Save new hosted connection
    active_connections.append(connection)
    with open(active_connections_file, 'w') as file_descriptor:
        json.dump(active_connections, file_descriptor)
        file_descriptor.write('\n')

def get_active_hosts(active_connections_file: str = open_connections_filename) -> list[Address]:
    active_hosts: list[Address] = []
    with open(active_connections_file, 'r') as file_descriptor:
        # raw_data: list[str] = file_descriptor.readlines()
        # for lines in range(len(raw_data)):
        active_hosts.extend(json.load(file_descriptor))
    return active_hosts