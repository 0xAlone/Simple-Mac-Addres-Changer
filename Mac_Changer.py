import subprocess
import optparse
import re

def get_arguments():
    parser = optparse.OptionParser()
    parser.add_option("-i", "--interface", dest="interface", help="Interface to change its MAC address")
    parser.add_option("-m", "--mac", dest="mac_address", help="New MAC address")
    (options, arguments) = parser.parse_args()
    if not options.interface:
        parser.error("[-] Please specify an interface, use --help for more info.")
    elif not options.mac_address:
        parser.error("[-] Please specify a new mac address, use --help for more info.")
    return options

def change_mac(interface, mac_address):
    subprocess.call(["ifconfig", interface,"down"])
    subprocess.call(["ifconfig",interface,"hw","ether",mac_address])
    subprocess.call(["ifconfig",interface,"up"])

def get_current_mac(interface):
    ifconfig_result = subprocess.check_output(["ifconfig", interface], text=True)
    mac_grab = re.search(r'\w\w:\w\w:\w\w:\w\w:\w\w:\w\w', ifconfig_result)
    if mac_grab:
        return mac_grab.group(0)
    else:
        print("[-] Could not read MAC Address.")

options = get_arguments()
current_mac = get_current_mac(options.interface)
if not current_mac == None:
    print(f"Current MAC = {str(current_mac)}")
change_mac(options.interface,options.mac_address)
current_mac = get_current_mac(options.interface)
if current_mac == options.mac_address:
    print(f"[+] MAC address was successfully changed to {current_mac} for {options.interface}")
else:
    print("[-] MAC address did not get changed.")