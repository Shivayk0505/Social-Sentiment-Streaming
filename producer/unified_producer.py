import subprocess
import sys
import time
import os

# -------------------------------
# CONFIG
# -------------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # producer folder
SOURCES = [
    "producer_twitter_tavily.py",
    "producer_tavily_web.py",
    "producer_reddit_html.py",
]


# -------------------------------
# RUN A SINGLE PRODUCER
# -------------------------------

def run_source(script_name, company):
    script_path = os.path.join(BASE_DIR, script_name)

    print("\n==============================")
    print(f"Running {script_name} for company: {company}")
    print("==============================")

    try:
        result = subprocess.run(
            [sys.executable, script_path, company],
            capture_output=True,
            text=True,
            timeout=90,  # prevent hanging
        )

        if result.stdout:
            print(result.stdout)

        if result.stderr:
            print("[stderr]", result.stderr)

        if result.returncode != 0:
            print(f"[ERROR] {script_name} exited with {result.returncode}")

    except subprocess.TimeoutExpired:
        print(f"[TIMEOUT] {script_name} exceeded 90s.")

    except Exception as e:
        print(f"[CRASH] {script_name} crashed:", e)


# -------------------------------
# RUN ALL PRODUCERS
# -------------------------------

def unified_run(company="tesla"):
    print("\n🔥 [Unified Producer] Starting ingestion for:", company)
    start = time.time()

    for script in SOURCES:
        run_source(script, company)
        time.sleep(1)  # stability

    print("\n🔥 [Unified Producer] Completed ALL sources.")
    print(f"Total Time: {time.time() - start:.2f} sec")
    print("==============================================")


# -------------------------------
# MAIN
# -------------------------------

if __name__ == "__main__":
    company = sys.argv[1] if len(sys.argv) > 1 else "tesla"
    unified_run(company.lower())
