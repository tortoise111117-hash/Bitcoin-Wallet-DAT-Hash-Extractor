
import sys
import subprocess
import os

def wallet_to_hash(wallet_file):
    if not os.path.isfile(wallet_file):
        print("Error: wallet.dat file not found")
        return

    script = os.path.join(
        os.path.dirname(os.path.abspath(__file__)),
        "bitcoin2john.py"
    )

    if not os.path.isfile(script):
        print("Error: bitcoin2john.py not found")
        return

    try:
        result = subprocess.run(
            [sys.executable, script, wallet_file],
            capture_output=True,
            text=True,
            check=True
        )

        output = result.stdout.strip()

        if not output:
            print("No hash extracted.")
            return

        output_file = wallet_file + ".hash"

        with open(output_file, "w", encoding="utf-8") as f:
            f.write(output + "\n")

        print("Hash extracted successfully!")
        print("Output:", output_file)

    except subprocess.CalledProcessError as e:
        print("Extraction failed:", e.stderr)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python wallet2hash.py wallet.dat")
    else:
        wallet_to_hash(sys.argv[1])
