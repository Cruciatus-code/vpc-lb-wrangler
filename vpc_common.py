"""Shared helpers: region selection and authenticated VPC client."""
import logging
import os
import sys

from ibm_cloud_sdk_core.authenticators import IAMAuthenticator
from ibm_vpc import VpcV1

REGIONS = [
    "us-south", "us-east", "br-sao", "ca-tor",
    "eu-es", "eu-de", "eu-gb", "au-syd",
    "jp-tok", "jp-osa", "in-che",
]

# Keep SDK logging quiet
logging.basicConfig(level=logging.WARNING)
logging.getLogger("ibm-cloud-sdk-core").setLevel(logging.WARNING)
logging.getLogger("urllib3").setLevel(logging.WARNING)


def choose_region(region=None):
    """Return a region from the argument, the REGION env var, or an interactive menu."""
    region = region or os.getenv("REGION")
    if region:
        if region not in REGIONS:
            sys.exit(f"Unknown region '{region}'. Choose one of: {', '.join(REGIONS)}")
        return region

    print("Please choose the region from below:")
    for i, name in enumerate(REGIONS, start=1):
        print(f"{i}. {name}")
    try:
        choice = int(input("Enter the number of your choice: "))
    except ValueError:
        sys.exit("Invalid choice. Please enter a number.")
    if not 1 <= choice <= len(REGIONS):
        sys.exit(f"Invalid choice. Please enter a number between 1 and {len(REGIONS)}.")
    print(f"You chose: {REGIONS[choice - 1]}")
    return REGIONS[choice - 1]


def get_vpc_service(region):
    """Authenticate with the API key from IBMCLOUD_API_KEY and target the region."""
    api_key = os.getenv("IBMCLOUD_API_KEY")
    if not api_key:
        sys.exit("Set the IBMCLOUD_API_KEY environment variable first.")
    service = VpcV1(authenticator=IAMAuthenticator(api_key))
    service.set_service_url(f"https://{region}.iaas.cloud.ibm.com/v1")
    return service
