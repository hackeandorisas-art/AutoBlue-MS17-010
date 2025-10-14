# Ejecuta esto en la TERMINAL BASH, no en Python
cat > ghostcat_test.py << 'EOF'
#!/usr/bin/env python3
import socket
import sys

def test_ghostcat(target, ajp_port, web_port=80):
    print(f"[+] Testing GhostCat on {target}:{ajp_port}")
    
    # Test AJP connectivity
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(10)
        sock.connect((target, ajp_port))
        print(f"[+] AJP port {ajp_port} is open")
        sock.close()
    except Exception as e:
        print(f"[-] AJP port {ajp_port} error: {e}")
        return False
    
    # Test web service
    try:
        import urllib.request
        response = urllib.request.urlopen(f"http://{target}:{web_port}", timeout=10)
        print(f"[+] Web service found on port {web_port}")
        return True
    except Exception as e:
        print(f"[-] No web service on port {web_port}: {e}")
        return False

if __name__ == "__main__":
    test_ghostcat("172.28.113.28", 8009, 80)
EOF
