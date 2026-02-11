def load_file(file_path):
    with open(file_path, 'r') as file:
        return [line.strip().split(sep=',') for line in file.readlines()]


def extract_external_ips(log_list, *, only_ip=False):
    if only_ip:
        return [log[1] for log in log_list \
                if not (log[1].startswith('192.168.') or log[1].startswith('10.'))]

    else:
        return [log for log in log_list \
                if not (log[1].startswith('192.168.') or log[1].startswith('10.'))]


def extract_sensitive_ports(log_list):
    return [log for log in log_list if log[3] in ['22', '23', '3389']]

def extract_large_packet(log_list):
    return [log for log in log_list if int(log[5]) > 5000]


def lable_large_packet(log_list):
    return [log + ["LARRGE"] if int(log[5]) > 5000 else log + ["NORMAL"] for log in log_list]
