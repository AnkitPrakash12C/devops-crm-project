import subprocess
import sys

def run_command(command, description):
    print(f"\n========================================")
    print(f"[+] {description}...")
    print(f"========================================\n")
    try:
        # shell=True runs the command natively in the terminal
        # No stdout capture, so live logs print directly to your screen
        subprocess.run(command, shell=True, check=True)
    except subprocess.CalledProcessError as e:
        print(f"\n[-] FAILED: {description}")
        print(f"[-] Command '{command}' exited with error code {e.returncode}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\n[+] Process stopped by user (Ctrl+C).")
        sys.exit(0)

def main():
    print("Starting Local Setup Automation for Twenty CRM...")

    # The exact steps required by SETUP.md
    steps = [
        ("yarn install", "Installing dependencies (Yarn 4)"),
        ("yarn twenty docker:start", "Starting local Twenty server via Docker"),
        ("yarn twenty dev", "Starting the development server (Press Ctrl+C to stop)")
    ]

    for cmd, desc in steps:
        run_command(cmd, desc)

if __name__ == "__main__":
    main()