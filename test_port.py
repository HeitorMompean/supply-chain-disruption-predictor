import socket

def check_port(port):
    """Check if a port is available"""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        result = sock.bind(('0.0.0.0', port))
        sock.close()
        return True
    except OSError as e:
        print(f"Port {port} is not available: {e}")
        return False

# Test ports 8000 and 8501
port_8000_available = check_port(8000)
port_8501_available = check_port(8501)

print(f"Port 8000 available: {port_8000_available}")
print(f"Port 8501 available: {port_8501_available}")

if port_8000_available and port_8501_available:
    print("Both ports are available. Services should be able to start.")
else:
    print("Some ports are not available. This could be the issue.")