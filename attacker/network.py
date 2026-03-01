import sys
from scapy.all import ARP, Ether, srp

TIMEOUT = 2


def get_mac(ip: str) -> str:
	ethernet = Ether(dst="ff:ff:ff:ff:ff")
	arp_request = ARP(pdst=ip)
	packet = ethernet / arp_request

	answered, _ = srp(packet, timeout=TIMEOUT, verbose=False)
	if answered:
		return answered[0][1].hwsrc
	
	raise RuntimeError(f"It was not possible get the MAC address from {ip}")


#test
if __name__ == "__main__":
	ip = "172.18.0.1"
	mac = get_mac(ip)
	print(f"MAC:{mac} of the {ip}")
	