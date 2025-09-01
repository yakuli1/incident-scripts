#!/usr/bin/env python3
import sys, xml.etree.ElementTree as ET
if len(sys.argv) < 2:
    print("Kullanım: nmap_md.py scan.xml > report.md"); sys.exit(1)
root = ET.parse(sys.argv[1]).getroot()
print("# Nmap Report\n")
for host in root.findall('host'):
    a = host.find("address[@addrtype='ipv4']")
    ip = a.get('addr') if a is not None else 'unknown'
    st = host.find('status').get('state')
    print(f"## Host: {ip} ({st})\n")
    ports = host.find('ports'); rows = []
    if ports is not None:
        for p in ports.findall('port'):
            portid = p.get('portid'); proto = p.get('protocol')
            state = p.find('state').get('state')
            svc = p.find('service')
            name = svc.get('name') if svc is not None else ''
            prod = (svc.get('product') or ''); ver = (svc.get('version') or '')
            extra = (svc.get('extrainfo') or '')
            detail = ' '.join(x for x in [prod, ver, extra] if x)
            rows.append((portid, proto, state, name, detail))
    if rows:
        print("| Port | Proto | State | Service | Detail |")
        print("|---:|:---:|:---:|:---|:---|")
        for r in rows: print(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} |")
        print()
    else:
        print("_No ports section_\n")
