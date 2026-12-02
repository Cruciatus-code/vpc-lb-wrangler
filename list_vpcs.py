#!/usr/bin/env python3
"""List all VPCs in a region.

Usage:
    export IBMCLOUD_API_KEY="..."
    python3 list_vpcs.py --region us-south
    python3 list_vpcs.py                 # asks you to pick a region
"""
import argparse

from ibm_vpc.vpc_v1 import VpcsPager

from vpc_common import REGIONS, choose_region, get_vpc_service


def main():
    parser = argparse.ArgumentParser(description="List VPCs in a region.")
    parser.add_argument("--region", choices=REGIONS, help="IBM Cloud region (default: REGION env var or menu)")
    args = parser.parse_args()

    service = get_vpc_service(choose_region(args.region))
    vpcs = VpcsPager(client=service, limit=50).get_all()

    if not vpcs:
        print("No VPCs found.")
        return
    for vpc in vpcs:
        print(f"VPC ID: {vpc['id']}, Name: {vpc['name']}, Status: {vpc['status']}")
    print(f"{len(vpcs)} VPC(s) found.")


if __name__ == "__main__":
    main()
