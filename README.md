# DevOps Python Automation Scripts

A collection of Python automation scripts built for real DevOps workflows —
combining subprocess, requests, boto3, logging, and argparse.

---

## health_check.py

A multi-function health check tool that monitors disk usage, service 
availability, and AWS cloud resources — all from a single script.

### What it checks

  | Check  |  Tool Used | Action |

| Disk usage | subprocess (df -h) | Warns if usage exceeds threshold |
| HTTP service | requests | Warns if status is not 200 |
| AWS S3 buckets | boto3 | Lists all buckets for visibility |

All output is logged with timestamps and severity levels to a `.log` file.

---

### Requirements

```bash
pip install boto3 requests
```

AWS credentials must be configured:
```bash
aws configure
```

---

### Usage

```bash
python health_check.py --threshold 80 --url http://localhost:5000
```

### Arguments

| Argument | Default | Description |
|---|---|---|
| `--threshold` | 80 | Disk usage % that triggers a warning |
| `--url` | http://localhost:5000 | Service URL to health check |

---

### Sample Output (log file)
