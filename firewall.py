import random

# Step 1: Generate fake IP
def generate_ip():
    return f"192.168.1.{random.randint(1, 255)}"

# Step 2: Simple firewall rules
firewall_rules = {
    "192.168.1.10": "ALLOW",
    "192.168.1.20": "ALLOW",
    "192.168.1.50": "BLOCK",
    "192.168.1.100": "BLOCK"
}

# Step 3: Check rule
def check_firewall(ip):
    return firewall_rules.get(ip, "ALLOW")

# Step 4: Main simulation
def main():
    for i in range(10):
        ip = generate_ip()
        action = check_firewall(ip)

        print(f"IP: {ip} | ACTION: {action}")

if __name__ == "__main__":
    main()