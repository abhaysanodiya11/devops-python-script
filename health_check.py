import subprocess
import requests
import logging
import boto3
import argparse

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("health_report.log"),
        logging.StreamHandler()
    ]
)

parser = argparse.ArgumentParser(description="DevOps Health Check Tool")
parser.add_argument("--threshold", type=int, default=80,
                    help="Disk usage threshold percentage")
parser.add_argument("--url", type=str,
                    default="https://jsonplaceholder.typicode.com/posts/1",
                    help="Service Url to check")
args = parser.parse_args()

def check_disk(threshold):
    logging.info("Checking Disk usage..")
    result = subprocess.run(["df", "-h", "/"], capture_output=True, text=True)

    if result.returncode != 0:
        logging.error("Failed to run disk check.")
        return
    
    lines = result.stdout.strip().split("\n")
    usage_line = lines[1]
    percentage = usage_line.split()[4]
    usage_number = int(percentage.replace("%", ""))

    if usage_number > threshold:
        logging.warning(f"Disk Usage HIGH: {percentage}")
    else:
        logging.info(f"Disk Usage Healthy: {percentage}")

def check_service(url):
    logging.info(f"Checking Seervice: {url}")
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            logging.info(f"Service UP: {url}")
        else:
            logging.warning(f"Service issue: {url} - Status {response.status_code}")
    except requests.exceptions.ConnectionError:
        logging.error(f"Cannot connect to {url}")
    except requests.exceptions.Timeout:
        logging.error(f"TImeout: {url}")

def check_aws():
    logging.info("Checking AWS S# Buckets...")
    try:
        client = boto3.client("s3", region_name="us-east-1")
        response = client.list_buckets()
        buckets = response["Buckets"]
        logging.info(f"AWS S3: Found {len(buckets)} bucket(s)")
    except Exception as e:
        logging.error(f"AWS check failed: {e}")

logging.info("=== Health Check Started ===")
check_disk(args.threshold)
check_service(args.url)
check_aws()
logging.info("=== Health Check Finished ===")
