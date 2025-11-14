import socket
from json_tools import get_active_hosts
from address_class import Address
from server import DEFAULT_TIMEOUT_FOR_WAITING_CONNECTION

client_connector: socket.socket = socket.socket()

def print_connections(hosts: list[Address]):
    for host, index in enumerate(hosts):
        print(f'Connection {index}: {host}')

def get_valid_host(hosts: list[Address]) -> int:

    valid_host_selected: bool = False
    selected_host_index: int | None = None
    
    while (not valid_host_selected):
        try:
            print_connections(hosts)
            selected_host_index = int(input(f'Select a connection [{0}-{len(current_active_hosts) - 1} (inclusive)]: '))
            if (selected_host_index < 0 and selected_host_index > len(current_active_hosts) - 1):
                raise ValueError
            else:
                valid_host_selected = True
        except ValueError as error:
            print('Please select a valid host')

    return selected_host_index if selected_host_index != None else -1

if __name__ == '__main__':
    
    connection_established: bool = False

    while (not connection_established):
        current_active_hosts: list[Address] = get_active_hosts()
        if (len(current_active_hosts) == 0):
            print('There are no active hosts. Try again soon.')
            exit()
        
        host_selection: int = get_valid_host(current_active_hosts)
        try:

            selected_host: Address = current_active_hosts[host_selection]
            selected_address: tuple[str, int | None] = (selected_host['host'], selected_host['port'])
            
            print(f'Attempting to connect to {selected_address}')
            
            client_connector.settimeout(DEFAULT_TIMEOUT_FOR_WAITING_CONNECTION)
            client_connector.connect(selected_address)
        except TimeoutError as timeout:
            print('Attempted connection timed out!')
            exit()


        connection_established = True