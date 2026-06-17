# HackerX10 Configuration Settings

# Color Configuration
COLORS = {
    'RED': '\033[91m',
    'GREEN': '\033[92m',
    'YELLOW': '\033[93m',
    'BLUE': '\033[94m',
    'CYAN': '\033[96m',
    'WHITE': '\033[97m',
    'RESET': '\033[0m'
}

# Network Configuration
DEFAULT_TIMEOUT = 5
DEFAULT_PORT_RANGE = (1, 1024)
COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 143, 443, 445, 3306, 3389, 5432, 8080, 8443]

# API Configuration
GEOIP_API = "http://ip-api.com/json/"
WHOIS_API = "https://whois.arin.net/rest/ip/"

# Scanning Configuration
MAX_THREADS = 10
RETRIES = 3
