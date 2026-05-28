import time
import urllib.request
import urllib.error
import logging
import datetime

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

WEBAPP_URL = "http://webapp:5000/"

def run_client():
    logging.info(" cha buit 52 ")
    while True:
        try:
            req = urllib.request.Request(WEBAPP_URL, method="GET")
            with urllib.request.urlopen(req, timeout=5) as response:
                status = response.status
                data = response.read().decode("utf-8")
                logging.info(f" wel Status: {status} | Response: {data}")
        except urllib.error.URLError as e:
            logging.warning(f" bruh, fail: {e.reason}. Retry is soon")
        except Exception as e:
            logging.error(f" i think error is {e}")

        time.sleep(5)
if __name__ == "__main__":
    run_client()
