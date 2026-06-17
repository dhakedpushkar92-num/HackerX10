#!/usr/bin/env python3
"""
HackerX10 - Educational Network Security Tool
Main application interface
"""

import sys
import os
from utils.helpers import (
    print_banner, print_menu, print_success, print_error, 
    print_info, print_warning, is_valid_ip, is_valid_domain, get_ip_from_domain
)
from tools.port_scanner import PortScanner
from tools.dns_lookup import DNSLookup
from tools.network_tools import NetworkTools
from tools.web_tools import WebTools
from config.settings import COLORS

class HackerX10:
    def __init__(self):
        self.running = True

    def port_scanner_menu(self):
        """Port Scanner Menu"""
        print_info("\n=== PORT SCANNER ===")
        target = input("Enter target IP/Domain: ").strip()
        
        if not target:
            print_error("Target cannot be empty")
            return
        
        # If domain, get IP
        if not is_valid_ip(target):
            if is_valid_domain(target):
                ip = get_ip_from_domain(target)
                if ip:
                    target = ip
                else:
                    print_error(f"Could not resolve domain: {target}")
                    return
            else:
                print_error("Invalid target")
                return
        
        print_info("\nScanning options:")
        print("1. Scan common ports")
        print("2. Scan custom range")
        choice = input("Select option (1-2): ").strip()
        
        if choice == '1':
            scanner = PortScanner(target)
            scanner.scan(num_threads=10)
        elif choice == '2':
            try:
                start = int(input("Start port: "))
                end = int(input("End port: "))
                if start < 1 or end > 65535 or start > end:
                    print_error("Invalid port range")
                    return
                scanner = PortScanner(target)
                scanner.scan_range(start, end, num_threads=10)
            except ValueError:
                print_error("Invalid input")
        else:
            print_error("Invalid choice")

    def dns_lookup_menu(self):
        """DNS Lookup Menu"""
        print_info("\n=== DNS LOOKUP ===")
        domain = input("Enter domain name: ").strip()
        
        if not domain:
            print_error("Domain cannot be empty")
            return
        
        dns = DNSLookup(domain)
        dns.full_lookup()

    def ping_menu(self):
        """Ping Menu"""
        print_info("\n=== PING UTILITY ===")
        host = input("Enter host IP/Domain: ").strip()
        
        if not host:
            print_error("Host cannot be empty")
            return
        
        try:
            count = int(input("Number of packets (default 4): ") or "4")
            NetworkTools.ping(host, count)
        except ValueError:
            print_error("Invalid input")

    def traceroute_menu(self):
        """Traceroute Menu"""
        print_info("\n=== TRACEROUTE ===")
        host = input("Enter host IP/Domain: ").strip()
        
        if not host:
            print_error("Host cannot be empty")
            return
        
        try:
            hops = int(input("Max hops (default 30): ") or "30")
            NetworkTools.traceroute(host, hops)
        except ValueError:
            print_error("Invalid input")

    def ip_geolocation_menu(self):
        """IP Geolocation Menu"""
        print_info("\n=== IP GEOLOCATION ===")
        ip = input("Enter IP address: ").strip()
        
        if not ip:
            print_error("IP cannot be empty")
            return
        
        if not is_valid_ip(ip):
            print_error("Invalid IP address")
            return
        
        print_info(f"Looking up geolocation for {ip}...")
        print_warning("Note: Requires internet connection and working API")
        
        try:
            import requests
            response = requests.get(f"http://ip-api.com/json/{ip}", timeout=5)
            data = response.json()
            
            if data['status'] == 'success':
                print_success("\nGeolocation Information:")
                print(f"  Country: {data.get('country', 'N/A')}")
                print(f"  Region: {data.get('regionName', 'N/A')}")
                print(f"  City: {data.get('city', 'N/A')}")
                print(f"  Latitude: {data.get('lat', 'N/A')}")
                print(f"  Longitude: {data.get('lon', 'N/A')}")
                print(f"  ISP: {data.get('isp', 'N/A')}")
            else:
                print_error("Could not retrieve geolocation")
        except Exception as e:
            print_error(f"Error: {str(e)}")

    def whois_lookup_menu(self):
        """Whois Lookup Menu"""
        print_info("\n=== WHOIS LOOKUP ===")
        domain = input("Enter domain/IP: ").strip()
        
        if not domain:
            print_error("Domain/IP cannot be empty")
            return
        
        NetworkTools.whois_lookup(domain)

    def http_header_menu(self):
        """HTTP Header Analyzer Menu"""
        print_info("\n=== HTTP HEADER ANALYZER ===")
        url = input("Enter URL (e.g., example.com): ").strip()
        
        if not url:
            print_error("URL cannot be empty")
            return
        
        WebTools.analyze_headers(url)

    def network_info_menu(self):
        """Network Interface Info Menu"""
        print_info("\n=== NETWORK INTERFACE INFO ===")
        NetworkTools.get_network_interfaces()

    def about(self):
        """About HackerX10"""
        about_text = f"""
{COLORS['CYAN']}╔═══════════════════════════════════════════════════════╗
║          ABOUT HACKERX10                              ║
╚═══════════════════════════════════════════════════════╝{COLORS['RESET']}

HackerX10 is an educational network security tool for learning
network reconnaissance and cybersecurity concepts.

{COLORS['YELLOW']}FEATURES:{COLORS['RESET']}
✓ Port Scanning
✓ DNS Lookup
✓ Ping Utility
✓ Traceroute
✓ IP Geolocation
✓ Whois Lookup
✓ HTTP Header Analysis
✓ Network Interface Information

{COLORS['YELLOW']}⚠️  DISCLAIMER:{COLORS['RESET']}
This tool is for EDUCATIONAL PURPOSES ONLY.
Unauthorized access to computer systems is ILLEGAL.
Only use on systems you own or have explicit permission to test.

{COLORS['YELLOW']}AUTHOR:{COLORS['RESET']} Dhaked Pushkar
{COLORS['YELLOW']}VERSION:{COLORS['RESET']} 1.0 (Beta)

{COLORS['YELLOW']}RESOURCES:{COLORS['RESET']}
• OWASP: https://owasp.org
• TryHackMe: https://tryhackme.com
• HackTheBox: https://www.hackthebox.com
"""
        print(about_text)

    def run(self):
        """Main application loop"""
        print_banner()
        
        while self.running:
            print_menu()
            choice = input("Select an option: ").strip()
            
            if choice == '1':
                self.port_scanner_menu()
            elif choice == '2':
                self.dns_lookup_menu()
            elif choice == '3':
                self.ping_menu()
            elif choice == '4':
                self.traceroute_menu()
            elif choice == '5':
                self.ip_geolocation_menu()
            elif choice == '6':
                self.whois_lookup_menu()
            elif choice == '7':
                self.http_header_menu()
            elif choice == '8':
                self.network_info_menu()
            elif choice == '9':
                self.about()
            elif choice == '0':
                print_info("\nThank you for using HackerX10!")
                print_warning("Remember: Use your skills ethically and legally!\n")
                self.running = False
            else:
                print_error("Invalid choice. Please try again.")
            
            if self.running and choice != '9' and choice != '0':
                input("\nPress Enter to continue...")

if __name__ == "__main__":
    try:
        app = HackerX10()
        app.run()
    except KeyboardInterrupt:
        print_warning("\n\nProgram interrupted by user")
        sys.exit(0)
    except Exception as e:
        print_error(f"Fatal error: {str(e)}")
        sys.exit(1)
