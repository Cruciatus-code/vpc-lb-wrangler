#!/usr/bin/env python3
"""Check the status of a single VPC load balancer.

Usage:
    export IBMCLOUD_API_KEY="..."
    python3 lb_status.py <load-balancer-id> --region us-south
    python3 lb_status.py <load-balancer-id>      # asks you to pick a region

Exit code is 0 if the load balancer is online and active, 1 otherwise.
"""
import argparse
import sys

from vpc_common import REGIONS, choose_region, get_vpc_service


def main():
    parser = argparse.ArgumentParser(description="Show the status of a VPC load balancer.")
    parser.add_argument("load_balancer_id", help="load balancer ID (UUID)")
    parser.add_argument("--region", choices=REGIONS, help="IBM Cloud region (default: REGION env var or menu)")
    args = parser.parse_args()

    service = get_vpc_service(choose_region(args.region))
    try:
        lb = service.get_load_balancer(args.load_balancer_id).get_result()
    except Exception as err:
        sys.exit(f"Failed to retrieve load balancer status: {err}")

    print(f"Load Balancer ID: {lb['id']}")
    print(f"Name: {lb['hostname']}")
    print(f"Operating Status: {lb['operating_status']}")
    print(f"Provisioning Status: {lb['provisioning_status']}")

    healthy = lb["operating_status"] == "online" and lb["provisioning_status"] == "active"
    sys.exit(0 if healthy else 1)


if __name__ == "__main__":
    main()
