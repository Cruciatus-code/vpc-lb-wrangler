#!/usr/bin/env python3
"""List all VPC load balancers in a region.

Usage:
    export IBMCLOUD_API_KEY="..."
    python3 list_vpc_lbs.py --region us-south
    python3 list_vpc_lbs.py              # asks you to pick a region
"""
import argparse

from ibm_vpc.vpc_v1 import LoadBalancersPager

from vpc_common import REGIONS, choose_region, get_vpc_service


def main():
    parser = argparse.ArgumentParser(description="List VPC load balancers in a region.")
    parser.add_argument("--region", choices=REGIONS, help="IBM Cloud region (default: REGION env var or menu)")
    args = parser.parse_args()

    service = get_vpc_service(choose_region(args.region))
    load_balancers = LoadBalancersPager(client=service, limit=50).get_all()

    if not load_balancers:
        print("No load balancers found.")
        return
    for lb in load_balancers:
        print(f"Load Balancer ID: {lb['id']}, Name: {lb['name']}, Status: {lb['provisioning_status']}")
    print(f"{len(load_balancers)} load balancer(s) found.")


if __name__ == "__main__":
    main()
