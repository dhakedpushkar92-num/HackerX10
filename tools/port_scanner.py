import socket
import threading
from queue import Queue
from config.settings import COLORS, DEFAULT_TIMEOUT, COMMON_PORTS
from utils.helpers import print_success, print_error, print_info, print_warning

class PortScanner:
    def __init__(self, target, ports=None, timeout=DEFAULT_TIMEOUT):
        self.target = target
        self.ports = ports or COMMON_PORTS
        self.timeout = timeout
        self.open_ports = []
        self.lock = threading.Lock()
        self.queue = Queue()

    def scan_port(self, port):
        """Scan a single port"""
        try:
            socket.setdefaulttimeout(self.timeout)
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            result = sock.connect_ex((self.target, port))
            sock.close()

            if result == 0:
                with self.lock:
                    self.open_ports.append(port)
                    service_name = self.get_service_name(port)
                    print_success(f"Port {port} is OPEN ({service_name})")
        except socket.error as e:
            print_error(f"Error scanning port {port}: {str(e)}")

    def get_service_name(self, port):
        """Get service name for a port"""
        services = {
            21: "FTP", 22: "SSH", 23: "Telnet", 25: "SMTP",
            53: "DNS", 80: "HTTP", 110: "POP3", 143: "IMAP",
            443: "HTTPS", 445: "SMB", 3306: "MySQL", 3389: "RDP",
            5432: "PostgreSQL", 8080: "HTTP-Alt", 8443: "HTTPS-Alt"
        }
        return services.get(port, "Unknown")

    def worker(self):
        """Worker thread for scanning"""
        while True:
            port = self.queue.get()
            if port is None:
                break
            self.scan_port(port)
            self.queue.task_done()

    def scan(self, num_threads=10):
        """Start scanning"""
        print_info(f"Starting port scan on {self.target}...")
        print_info(f"Scanning {len(self.ports)} ports...\n")

        # Add ports to queue
        for port in self.ports:
            self.queue.put(port)

        # Create threads
        threads = []
        for _ in range(num_threads):
            t = threading.Thread(target=self.worker)
            t.start()
            threads.append(t)

        # Wait for queue to be processed
        self.queue.join()

        # Stop workers
        for _ in range(num_threads):
            self.queue.put(None)
        for t in threads:
            t.join()

        print_info(f"\nScan completed!")
        print_success(f"Found {len(self.open_ports)} open port(s)")
        return self.open_ports

    def scan_range(self, start_port, end_port, num_threads=10):
        """Scan a range of ports"""
        self.ports = list(range(start_port, end_port + 1))
        return self.scan(num_threads)
