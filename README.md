# Uptime Checker

A Python-based website monitoring tool that checks the availability of multiple websites, measures their response times, reports HTTP status codes and maintains a persistent history of monitoring runs.

The application can run locally or inside a Docker container, providing a consistent runtime environment.

## Features

- Reads website URLs from an external `sites.txt` file.
- Sends HTTP GET requests using Python Requests.
- Measures website response times in milliseconds.
- Classifies websites as UP or DOWN.
- Handles connection errors, DNS failures and request timeouts.
- Continues monitoring when individual websites are unreachable.
- Supports formatted table and JSON output.
- Uses `argparse` for command-line arguments.
- Records monitoring results with UTC timestamps.
- Maintains historical monitoring records in JSON format.
- Recovers from missing or corrupted history files.
- Supports environment variables for runtime configuration.
- Containerised using Docker.
- Uses Docker bind mounts for persistent storage and external configuration.
- Returns appropriate exit codes for automation and CI/CD integration.

## Project Structure

```text
uptime-checker/
├── check.py
├── sites.txt
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
├── README.md
├── results/
│   └── history.json
└── screenshots/
    └── uptime-checker-results.png
```

Note: The `results/` directory is generated at runtime and excluded from Git tracking.

## Prerequisites

### Local Execution

- Python 3.14.11
- Git
- Visual Studio Code or another code editor
- Active internet connection

### Docker Execution

- Docker Desktop or Docker Engine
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

The application supports the following environment variables:

| Variable | Default | Description |
|---|---|---|
| `TIMEOUT` | `5` | Request timeout in seconds |
| `SITES_FILE` | Project directory `/sites.txt` | Website configuration file path |
| `RESULTS_FILE` | Project directory `/results/history.json` | Monitoring history file path |

These settings can be changed without modifying the application source code.

## Local Usage

### Standard Output

```bash
python check.py
```

Displays monitoring results in a formatted table.

### JSON Output

```bash
python check.py --json
```

Displays monitoring results in JSON format.

### Command-Line Help

```bash
python check.py --help
```

### Change the Request Timeout

Git Bash:

```bash
TIMEOUT=2 python check.py
```

PowerShell:

```powershell
$env:TIMEOUT="2"
python check.py
```

## Monitoring History

Every monitoring execution is recorded in:

```text
results/history.json
```

Each monitoring record contains:

- Monitoring timestamp in UTC.
- Website URL.
- Availability status.
- HTTP status code.
- Response time in milliseconds.

The application loads existing history, appends the latest monitoring run and saves the updated JSON file.

If the history file does not exist, the application creates it.

If the history file contains invalid JSON, the application displays a warning and starts a new history.

## Docker Implementation

The application is containerised using Docker to provide a consistent runtime environment.

### Build the Docker Image

From the project root:

```bash
docker build -t uptimewatch .
```

Verify the image:

```bash
docker images
```

### Run the Container

The following command uses Windows PowerShell:

```powershell
docker run --rm --mount "type=bind,source=$($PWD.Path)\results,target=/app/results" uptimewatch
```

The container executes the uptime checker and saves monitoring history to the host machine.

### Persistent Storage with Docker Volumes

The application uses a bind mount to persist monitoring history.

```text
Host machine                    Docker container

./results       <----------->    /app/results
```

The bind mount ensures monitoring records remain available on the host machine, even after the container is removed.

The `--rm` option automatically removes the stopped container. It does not delete files stored in the mounted host directory.

### Runtime Environment Variables

Change the request timeout without rebuilding the Docker image:

```powershell
docker run --rm -e TIMEOUT=2 --mount "type=bind,source=$($PWD.Path)\results,target=/app/results" uptimewatch
```

The application uses the supplied timeout value when executing HTTP requests.

### Mount External Configuration

The `sites.txt` file can also be mounted into the container:

```powershell
docker run --rm -e TIMEOUT=2 --mount "type=bind,source=$($PWD.Path)\results,target=/app/results" --mount "type=bind,source=$($PWD.Path)\sites.txt,target=/app/sites.txt,readonly" uptimewatch
```

This allows website configuration to be changed on the host machine without rebuilding the Docker image.

### Verify Persistent History

Run the container multiple times:

```powershell
docker run --rm --mount "type=bind,source=$($PWD.Path)\results,target=/app/results" uptimewatch
```

Inspect the history:

```powershell
Get-Content .\results\history.json
```

Each execution should add a new monitoring record.

## Monitoring Logic

The application uses the following classification rules:

| Condition | Classification |
|---|---|
| HTTP status below 400 | UP |
| HTTP status 400 or above | DOWN |
| Connection failure | DOWN |
| DNS resolution failure | DOWN |
| Request timeout | DOWN |

Each HTTP request uses a configurable timeout, defaulting to five seconds.

**Note:** The application uses HTTP response status codes to determine availability. It does not perform a comprehensive assessment of the monitored application's internal health.

## Exit Codes

| Exit Code | Meaning |
|---|---|
| 0 | All websites are UP |
| 1 | One or more websites are DOWN |

Check the exit code in Git Bash:

```bash
echo $?
```

These exit codes allow the application to communicate monitoring results to shell scripts and CI/CD pipelines.

## Screenshots

The screenshots below demonstrate the application's execution in table and JSON formats, including the exit code.

<img width="1424" height="957" alt="Uptime Checker table output" src="https://github.com/user-attachments/assets/7289752d-1b9b-4b81-b7ea-52555abea924" />

<img width="1208" height="926" alt="Uptime Checker JSON output" src="https://github.com/user-attachments/assets/83e4bbe3-fe81-4e80-8c75-055df6aa6258" />

Additional screenshots are available in the `screenshots/` directory.

## Technologies

- Python 3.14
- Requests
- argparse
- JSON
- Docker
- Git and GitHub

## Future Improvements

- Concurrent website monitoring.
- CSV export for monitoring history.
- Integration with Amazon CloudWatch.
- Automated notifications for website availability incidents.
- Scheduled monitoring using a container orchestration platform.

## Author

Samuel Oladimeji