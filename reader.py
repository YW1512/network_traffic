def load_file(file_path):
    with open(file_path, 'r') as file:
        return [line.strip().split(sep=',') for line in file.readlines()]

for i in load_file('network_traffic.log'):
    print(i)