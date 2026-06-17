import subprocess
import platform
import socket
from utils.helpers import print_success, print_error, print_info, print_warning
from config.settings import COLORS

class NetworkTools:
    @staticmethod
    def ping(host, count=4):
        """Ping a host"""
        print_info(f"Pinging {host}...")
        
        if platform.system().lower() == 'windows':
            cmd = f"ping -n {count} {host}"
        else:
            cmd = f"ping -c {count} {host}"
        
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            output = result.stdout
            if result.returncode == 0:
                print_success(f"{host} is reachable")
                print(output)
            else:
                print_error(f"{host} is not reachable")
        except Exception as e:
            print_error(f"Error pinging {host}: {str(e)}")

    @staticmethod
    def traceroute(host, max_hops=30):
        """Traceroute to a host"""
        print_info(f"Tracing route to {host}...")
        
        if platform.system().lower() == 'windows':
            cmd = f"tracert -h {max_hops} {host}"
        else:
            cmd = f"traceroute -m {max_hops} {host}"
        
        try:
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            output = result.stdout
            if output:
                print_success(f"Traceroute results:")
                print(output)
            else:
                print_error("Traceroute failed")
        except Exception as e:
            print_error(f"Error tracing route to {host}: {str(e)}")

    @staticmethod
    def get_network_interfaces():
        """Get network interface information"""
        print_info("Network Interfaces:")
        try:
            if platform.system().lower() == 'windows':
                cmd = "ipconfig"
            else:
                cmd = "ifconfig" if platform.system().lower() != 'darwin' else "ifconfig"
            
            result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
            print(result.stdout)
        except Exception as e:
            print_error(f"Error getting network interfaces: {str(e)}")

    @staticmethod
    def whois_lookup(domain):
        """Whois lookup"""
        print_info(f"Performing Whois lookup on {domain}...")
        
        try:
            result = subprocess.run(f"whois {domain}", shell=True, capture_output=True, text=True)
            if result.stdout:
                print_success(f"Whois results for {domain}:")
                print(result.stdout[:1000])  # Print first 1000 chars
            else:
                print_error("Whois lookup failed")
        except Exception as e:
            print_error(f"Error performing whois lookup: {str(e)}")

    @staticmethod
    def nslookup(domain):
        """NSLookup"""
        print_info(f"Performing NSLookup on {domain}...")
        
        try:
            result = subprocess.run(f"nslookup {domain}", shell=True, capture_output=True, text=True)
            if result.stdout:
                print_success(f"NSLookup results:")
                print(result.stdout)
            else:
                print_error("NSLookup failed")
        except Exception as e:
            print_error(f"Error performing nslookup: {str(e)}")
