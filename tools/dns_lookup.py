import socket
from utils.helpers import print_success, print_error, print_info, print_warning
from config.settings import COLORS

class DNSLookup:
    def __init__(self, domain):
        self.domain = domain
        self.results = {}

    def lookup_a(self):
        """Lookup A record (IPv4)"""
        try:
            ip = socket.gethostbyname(self.domain)
            self.results['A'] = ip
            print_success(f"A Record: {ip}")
            return ip
        except socket.gaierror:
            print_error(f"Could not resolve A record for {self.domain}")
            return None

    def lookup_cname(self):
        """Lookup CNAME record"""
        try:
            cname, aliaslist, addresslist = socket.gethostbyname_ex(self.domain)
            self.results['CNAME'] = cname
            print_success(f"CNAME: {cname}")
            return cname
        except socket.gaierror:
            print_error(f"Could not resolve CNAME for {self.domain}")
            return None

    def lookup_all(self):
        """Lookup all address info"""
        try:
            addr_info = socket.getaddrinfo(self.domain, None)
            print_info(f"\nAddress Information for {self.domain}:")
            for info in addr_info:
                family, type_, proto, canonname, sockaddr = info
                ip = sockaddr[0]
                print_success(f"IP: {ip} (Family: {family})")
                if ip not in self.results.get('All', []):
                    if 'All' not in self.results:
                        self.results['All'] = []
                    self.results['All'].append(ip)
            return self.results.get('All', [])
        except socket.gaierror as e:
            print_error(f"Error looking up {self.domain}: {str(e)}")
            return []

    def reverse_lookup(self, ip):
        """Reverse DNS lookup"""
        try:
            hostname, aliaslist, addresslist = socket.gethostbyaddr(ip)
            print_success(f"Hostname: {hostname}")
            self.results['Reverse'] = hostname
            return hostname
        except socket.herror:
            print_warning(f"No reverse DNS record found for {ip}")
            return None

    def full_lookup(self):
        """Perform full DNS lookup"""
        print_info(f"\n{'='*50}")
        print_info(f"DNS Lookup Results for: {self.domain}")
        print_info(f"{'='*50}\n")
        
        self.lookup_a()
        self.lookup_cname()
        self.lookup_all()
        
        return self.results
