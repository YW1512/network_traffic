def load_file(file_path):
    with open(file_path, 'r') as file:
        return [line.strip().split(sep=',') for line in file.readlines()]


def extract_external_ips(log_list):
    return [log for log in log_list \
            if not (log[1].startswith('192.168.') or log[1].startswith('10.'))]