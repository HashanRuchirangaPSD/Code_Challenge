import csv
import requests
import logging

API_ENDPOINT = "https://example.com/api/create_user"
ERROR_LOG_FILE = "error_log.txt"
REQUIRED_FIELDS = ["email"]


def setup_logging():
    """Setup logging to write errors into a file."""
    logging.basicConfig(
        filename=ERROR_LOG_FILE,
        level=logging.ERROR,
        format="%(asctime)s - %(levelname)s - %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )


def read_csv(file_path):
    """Read CSV file and return list of rows (as dictionaries)."""
    with open(file_path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def validate_row(row):
    """Check if required fields exist and not empty."""
    for field in REQUIRED_FIELDS:
        if not row.get(field):
            logging.error(f"Skipping row due to missing {field}: {row}")
            return False
    return True


def create_user(row):
    """Send POST request to create a user. Returns True if success, False otherwise."""
    try:
        response = requests.post(API_ENDPOINT, json=row)
        if response.status_code == 201:
            print(f"User created: {row['email']}")
            return True
        else:
            logging.error(f"Failed to create user {row['email']} - Status: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        logging.error(f"Network error for {row.get('email')}: {e}")
        return False


def process_users(file_path="users.csv"):
    """Main process to read, validate, and create users."""
    setup_logging()
    rows = read_csv(file_path)

    for row in rows:
        if not validate_row(row):
            continue  # Skip invalid rows
        create_user(row)


if __name__ == "__main__":
    process_users("users.csv")