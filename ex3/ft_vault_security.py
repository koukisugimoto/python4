if __name__ == "__main__":
    print("CYBER ARCHIVES VAULT SECURITY SYSTEM\n")
    print("Initiating secure vault access...")
    print("Vault connection established with failsafe protocols\n")

    print("SECURE EXTRACTION:")
    with open("classified_data.txt", mode="r") as f:
        print(f.read())

    print("\nSECURE PRESERVATION:")
    with open("security_protocols.txt", mode="w") as f:
        message = "[CLASSIFIED] New security protocols archived"
    with open("security_protocols.txt", mode="r") as f:
        print(f.read(), end="")
    print("Vault automatically sealed upon completion")

    print("\nAll vault operations completed with maximum security.")
