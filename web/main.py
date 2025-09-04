from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import socket
import os

def wake_on_lan(mac_address: str, ip_address: str, port: int = 9):
    # Create the magic packet
    mac_bytes = bytes.fromhex(mac_address.replace("-", "").replace(":", ""))
    magic_packet = b"\xff" * 6 + mac_bytes * 16
    
    # Create a UDP socket and send the magic packet
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        sock.sendto(magic_packet, (ip_address, port))

        
app = FastAPI()

@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <h1>PC is Offline</h1>
    <a href="/wake">Wake it up</a>
    """

@app.get("/wake")
async def wake():
    MAC_ADDRESS = os.environ.get("TARGET_MAC", "00:00:00:00:00:00")
    BROADCAST = os.environ.get("BROADCAST", "192.168.1.255")
    wake_on_lan(MAC_ADDRESS, BROADCAST)
    print("WOKEN")
    return {"status": "Wake-on-LAN signal sent"}
