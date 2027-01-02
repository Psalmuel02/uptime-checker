# Uptime Checker

A Python-based website monitoring tool that checks the availability of multiple websites, measures their response times and reports their HTTP status codes.

## Features

- Reads website URLs from an external `sites.txt` file.
- Sends HTTP GET requests using Python Requests.
- Measures website response times in milliseconds.
- Classifies websites as UP or DOWN.
- Handles connection errors, DNS failures and request timeouts.
- Continues monitoring even when individual websites are unreachable.
- Supports formatted table and JSON output.
- Uses `argparse` to handle command-line arguments.
- Returns appropriate exit codes for automation and CI/CD integration.

## Project Structure

```text
uptime-checker/
├── check.py
├── sites.txt
├── requirements.txt
├── README.md
├── .gitignore
└── screenshots/
    └── uptime-checker-results.png
```

## Prerequisites

- Python 3.14.11 (version used during development)
- Git
- Visual Studio Code or another code editor
- Active internet connection

## Installation

Clone the repository:

```bash
git clone https://github.com/Psalmuel02/uptime-checker.git
cd uptime-checker
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows Git Bash:

```bash
source venv/Scripts/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Configuration

Add the websites you want to monitor to `sites.txt`, with one URL per line.

Example:

```text
https://www.google.com
https://www.github.com
https://www.python.org
```

## Usage

### Standard Output

Run the uptime checker to display monitoring results in a formatted table:

```bash
python check.py
```

### JSON Output

Use the `--json` argument to display monitoring results in JSON format:

```bash
python check.py --json
```

Example output:

```json
[
    {
        "url": "https://www.google.com",
        "status": "UP",
        "status_code": 200,
        "response_time": 645.72
    },
    {
        "url": "https://httpbin.org/status/404",
        "status": "DOWN",
        "status_code": 404,
        "response_time": 918.89
    }
]
```

### Command-Line Help

Display available command-line arguments:

```bash
python check.py --help
```

## Monitoring Logic

The application uses the following classification rules:

| Condition | Classification |
|---|---|
| HTTP status below 400 | UP |
| HTTP status 400 or above | DOWN |
| Connection failure | DOWN |
| DNS resolution failure | DOWN |
| Request timeout | DOWN |

Each request uses a five-second timeout.

**Note:** The application uses HTTP response status codes to determine availability. It does not perform a comprehensive assessment of the monitored application's internal health.

## Screenshots
The screenshot shows the output in table and JSON format, and also the exit code

<<<<<<< HEAD
Screenshots demonstrating the application's execution and monitoring results are available in the `screenshots/` directory.
=======
<img width="1424" height="957" alt="image" src="https://github.com/user-attachments/assets/7289752d-1b9b-4b81-b7ea-52555abea924" />
<img width="1208" height="926" alt="image" src="https://github.com/user-attachments/assets/83e4bbe3-fe81-4e80-8c75-055df6aa6258" />
>>>>>>> eb55a883be373ecbd9816e3b364611b756d112c9

## Exit Codes

The application returns the following exit codes:

| Exit Code | Meaning |
|---|---|
| 0 | All websites are UP |
| 1 | One or more websites are DOWN |

Check the exit code in Git Bash:

```bash
echo $?
```

These exit codes allow the application to communicate monitoring results to shell scripts and CI/CD pipelines.

## Technologies

- Python
- Requests
- argparse
- JSON
- Git and GitHub

## Future Improvements

- Configurable request timeout.
- Concurrent website monitoring.
- Historical uptime tracking.
- Integration with Amazon CloudWatch.

## Author

Samuel Oladimeji