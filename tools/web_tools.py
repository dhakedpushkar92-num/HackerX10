import requests
import socket
from utils.helpers import print_success, print_error, print_info, print_warning
from config.settings import COLORS, DEFAULT_TIMEOUT

class WebTools:
    @staticmethod
    def analyze_headers(url):
        """Analyze HTTP headers"""
        if not url.startswith(('http://', 'https://')):
            url = f"https://{url}"
        
        print_info(f"Analyzing headers for {url}...")
        
        try:
            response = requests.head(url, timeout=DEFAULT_TIMEOUT, allow_redirects=True)
            print_success(f"Status Code: {response.status_code}\n")
            
            print_info("HTTP Headers:")
            for header, value in response.headers.items():
                print(f"  {header}: {value}")
            
            # Check security headers
            print_info("\nSecurity Headers Check:")
            security_headers = [
                'X-Frame-Options',
                'X-Content-Type-Options',
                'Strict-Transport-Security',
                'Content-Security-Policy',
                'X-XSS-Protection'
            ]
            
            for header in security_headers:
                if header in response.headers:
                    print_success(f"✓ {header}: {response.headers[header]}")
                else:
                    print_warning(f"✗ {header}: Not found")
        
        except requests.exceptions.Timeout:
            print_error(f"Timeout connecting to {url}")
        except requests.exceptions.ConnectionError:
            print_error(f"Connection error to {url}")
        except Exception as e:
            print_error(f"Error: {str(e)}")

    @staticmethod
    def get_ssl_info(domain):
        """Get SSL certificate information"""
        print_info(f"Getting SSL info for {domain}...")
        
        try:
            url = f"https://{domain}"
            response = requests.get(url, timeout=DEFAULT_TIMEOUT, verify=False)
            
            if hasattr(response, 'raw'):
                cert = response.raw.connection.sock.getpeercert()
                print_success(f"SSL Certificate Info:")
                for key, value in cert.items():
                    print(f"  {key}: {value}")
            else:
                print_warning("Could not retrieve certificate info")
        
        except Exception as e:
            print_error(f"Error getting SSL info: {str(e)}")

    @staticmethod
    def check_website_status(url):
        """Check website status"""
        if not url.startswith(('http://', 'https://')):
            url = f"https://{url}"
        
        print_info(f"Checking status of {url}...")
        
        try:
            response = requests.get(url, timeout=DEFAULT_TIMEOUT)
            if response.status_code == 200:
                print_success(f"Website is UP - Status Code: {response.status_code}")
            else:
                print_warning(f"Website returned status code: {response.status_code}")
            
            print_info(f"Response time: {response.elapsed.total_seconds():.2f} seconds")
        
        except requests.exceptions.ConnectionError:
            print_error(f"Website is DOWN - Connection error")
        except requests.exceptions.Timeout:
            print_error(f"Website is DOWN - Timeout")
        except Exception as e:
            print_error(f"Error: {str(e)}")
