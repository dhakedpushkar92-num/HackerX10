import socket
import sys
from config.settings import COLORS

def print_banner():
    """Print HackerX10 banner"""
    banner = f"""
{COLORS['CYAN']}
    ╔═══════════════════════════════════════════════════════╗
    ║          HACKERX10 - Network Security Tools           ║
    ║              Educational Tool for Learning             ║
    ║                 v1.0 - Beta Release                    ║
    ╚═══════════════════════════════════════════════════════╝
{COLORS['RESET']}
    """
    print(banner)

def print_menu():
    """Print main menu"""
    menu = f"""
{COLORS['YELLOW']}[NETWORK SECURITY TOOLS MENU]{COLORS['RESET']}

{COLORS['GREEN']}1.{COLORS['RESET']} Port Scanner
{COLORS['GREEN']}2.{COLORS['RESET']} DNS Lookup
{COLORS['GREEN']}3.{COLORS['RESET']} Ping Utility
{COLORS['GREEN']}4.{COLORS['RESET']} Traceroute
{COLORS['GREEN']}5.{COLORS['RESET']} IP Geolocation
{COLORS['GREEN']}6.{COLORS['RESET']} Whois Lookup
{COLORS['GREEN']}7.{COLORS['RESET']} HTTP Header Analyzer
{COLORS['GREEN']}8.{COLORS['RESET']} Network Interface Info
{COLORS['GREEN']}9.{COLORS['RESET']} About
{COLORS['GREEN']}0.{COLORS['RESET']} Exit

"""
    print(menu)

def print_success(message):
    """Print success message"""
    print(f"{COLORS['GREEN']}[+]{COLORS['RESET']} {message}")

def print_error(message):
    """Print error message"""
    print(f"{COLORS['RED']}[-]{COLORS['RESET']} {message}")

def print_info(message):
    """Print info message"""
    print(f"{COLORS['BLUE']}[*]{COLORS['RESET']} {message}")

def print_warning(message):
    """Print warning message"""
    print(f"{COLORS['YELLOW']}[!]{COLORS['RESET']} {message}")

def is_valid_ip(ip):
    """Validate IP address"""
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            num = int(part)
            if num < 0 or num > 255:
                return False
        except ValueError:
            return False
    return True

def is_valid_domain(domain):
    """Validate domain name"""
    try:
        socket.gethostbyname(domain)
        return True
    except socket.gaierror:
        return False

def get_ip_from_domain(domain):
    """Get IP from domain name"""
    try:
        ip = socket.gethostbyname(domain)
        return ip
    except socket.gaierror:
        return None
