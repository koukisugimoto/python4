def crisis_handler(filename: str, is_routine: bool = False) -> None:
    if is_routine:
        print(f"ROUTINE ACCESS: Attempting access to '{filename}'...")
    else:
        print(f"CRISIS ALERT: Attempting access to '{filename}'...")

    try:
        with open(filename, "r") as f:
            data = f.read().strip()

    except FileNotFoundError:
        print("RESPONSE: Archive not found in storage matrix")
        print("STATUS: Crisis handled, system stable\n")

    except PermissionError:
        print("RESPONSE: Security protocols deny access")
        print("STATUS: Crisis handled, security maintained\n")

    except Exception as e:
        print("RESPONSE: Unexpected system anomaly "
              f"detected ({type(e).__name__})")
        print("STATUS: Crisis handled, system stable\n")

    else:
        print(f"SUCCESS: Archive recovered - ''{data}''")
        print("STATUS: Normal operations resumed\n")


if __name__ == "__main__":
    print("=== CYBER ARCHIVES CRISIS RESPONSE SYSTEM ===\n")

    crisis_handler("lost_archive.txt")
    crisis_handler("classified_vault.txt")
    crisis_handler("standard_archive.txt", is_routine=True)

    print("All crisis scenarios handled successfully. Archives secure.")
