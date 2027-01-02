from pathlib import Path
from datetime import datetime, timezone
import requests
import time
import sys
import json
import argparse
import os

# Application configuration
BASE_DIR = Path(__file__).resolve().parent

TIMEOUT = float(os.getenv("TIMEOUT", "5"))

SITES_FILE = Path(
    os.getenv("SITES_FILE", str(BASE_DIR / "sites.txt"))
)

RESULTS_FILE = Path(
    os.getenv("RESULTS_FILE", str(BASE_DIR / "results/history.json"))
)

def load_sites():
    with open(SITES_FILE, "r", encoding="utf-8") as file:
        sites = [line.strip() for line in file if line.strip()]

    return sites

def load_history():
    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    if not RESULTS_FILE.exists():
        return []

    try:
        with open(RESULTS_FILE, "r", encoding="utf-8") as file:
            history = json.load(file)

        if not isinstance(history, list):
            raise ValueError("History file must contain a JSON list.")

        return history

    except (json.JSONDecodeError, ValueError):
        print(
            "Warning: History file is invalid. Starting a new history.",
            file=sys.stderr
        )

        return []


def save_history(results):
    history = load_history()

    run_record = {
        "run_at": datetime.now(timezone.utc).isoformat(),
        "results": results
    }

    history.append(run_record)

    RESULTS_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(RESULTS_FILE, "w", encoding="utf-8") as file:
        json.dump(history, file, indent=4)

def check_site(url):
    start_time = time.perf_counter()

    try:
        response = requests.get(url, timeout=TIMEOUT)
        elapsed_time = (time.perf_counter() - start_time) * 1000

        status_code = response.status_code

        if status_code < 400:
            status = "UP"
        else:
            status = "DOWN"

        return {
            "url": url,
            "status": status,
            "status_code": status_code,
            "response_time": round(elapsed_time, 2)
        }

    except requests.exceptions.RequestException:
        elapsed_time = (time.perf_counter() - start_time) * 1000

        return {
            "url": url,
            "status": "DOWN",
            "status_code": "N/A",
            "response_time": round(elapsed_time, 2)
        }


def display_table(results):
    print("\nUPTIME CHECKER")
    print("-" * 85)
    print(f"{'WEBSITE':<45} {'STATUS':<10} {'CODE':<10} {'TIME (ms)':<12}")
    print("-" * 85)

    for result in results:
        print(
            f"{result['url']:<45} "
            f"{result['status']:<10} "
            f"{result['status_code']:<10} "
            f"{result['response_time']:<12}"
        )

    print("-" * 85)


def main():
    parser = argparse.ArgumentParser(
        description="Check website availability and response times."
    )

    parser.add_argument(
        "--json",
        action="store_true",
        help="Display monitoring results in JSON format."
    )

    args = parser.parse_args()

    sites = load_sites()
    results = []

    for site in sites:
        result = check_site(site)
        results.append(result)

    save_history(results)

    if args.json:
        print(json.dumps(results, indent=4))
    else:
        display_table(results)

        any_down = any(
            result["status"] == "DOWN" for result in results
        )

        if any_down:
            print("Result: One or more websites are DOWN.")
        else:
            print("Result: All websites are UP.")

    any_down = any(
        result["status"] == "DOWN" for result in results
    )

    if any_down:
        sys.exit(1)

    sys.exit(0)


if __name__ == "__main__":
    main()
