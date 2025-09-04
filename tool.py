#!/usr/bin/env python3
import os
import sys

# Tool list
TOOLS = {
    "1": ("Nmap", "apt install -y nmap"),
    "2": ("SQLMap", "apt install -y sqlmap"),
    "3": ("Metasploit", "pkg install -y unstable-repo && pkg install -y metasploit"),
    "4": ("Hydra", "apt install -y hydra"),
    "5": ("Nikto", "apt install -y nikto"),
}

def banner():
    print("""
====================================
   Lazymux Clone by Rituraj_Python
   Made with ❤️ in Termux
====================================
    """)

def menu():
    print("Select an option:\n")
    for key, (name, _) in TOOLS.items():
        print(f"{key}. Install {name}")
    print("@. Install All Tools")
    print("0. Exit")

def install_tool(choice):
    if choice in TOOLS:
        name, cmd = TOOLS[choice]
        print(f"\n[+] Installing {name}...\n")
        os.system(cmd)
        print(f"\n[✓] {name} Installed!\n")
    elif choice == "@":
        for key, (name, cmd) in TOOLS.items():
            print(f"\n[+] Installing {name}...\n")
            os.system(cmd)
            print(f"[✓] {name} Installed!\n")
    else:
        print("\n[-] Invalid choice\n")

def main():
    banner()
    while True:
        menu()
        choice = input("\nlzmx > set_install ")
        if choice == "0":
            print("\nExiting... 👋\n")
            sys.exit()
        else:
            install_tool(choice)

if __name__ == "__main__":
    main()
