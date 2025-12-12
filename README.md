# Log Analyzer

A simple Python-based log analysis tool that parses log files and summarizes
the number of INFO, WARNING, and ERROR messages. The application is
containerized using Docker for reproducible execution across environments.

---

## Features
- Parses plain-text log files
- Counts log levels (INFO, WARNING, ERROR)
- Runs as a standalone Python script
- Fully containerized using Docker

---

## Project Structure
```
log-analyzer/
├── main.py          # Python script for log analysis
├── sample.log       # Sample log file
├── Dockerfile       # Docker configuration
├── requirements.txt # Python dependencies
└── .gitignore       # Git ignore rules
```

## Usage (Local Python)

Run the script locally using Python:

```bash
python main.py
```

Expected output:
```
Log Analysis Summary:
INFO: 4
WARNING: 2
ERROR: 2
```

## Usage (Docker)

Build the Docker image:
```bash
docker build -t log-analyzer .
```

Run the container:
```bash
docker run --rm log-analyzer
```

## Technologies Used
- Python 3
- Docker
- Git & GitHub
- Linux / Unix

## Author
Faruk Hossain  
GitHub: https://github.com/FarukHossainphy
