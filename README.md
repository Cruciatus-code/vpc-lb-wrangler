<div align="center">

# VPC LB Wrangler

### Automate, simplify, and shine: manage IBM Cloud VPCs and load balancers from your terminal

![Python](https://img.shields.io/badge/python-3.8%2B-3776AB?logo=python&logoColor=white)
![IBM Cloud](https://img.shields.io/badge/IBM%20Cloud-VPC%20API-052FAD)
![SDK](https://img.shields.io/badge/SDK-ibm--vpc-blue)

</div>

---

## What is this?

Managing cloud infrastructure through the console means a lot of menus and clicks just to answer a simple question. These small Python scripts give you the answers in seconds:

- What VPCs do I have in this region?
- What load balancers do I have, and are they active?
- Is this specific load balancer healthy?

They use the official [`ibm-vpc`](https://pypi.org/project/ibm-vpc/) Python SDK.

## Scripts

| Script | What it does |
|---|---|
| [`list_vpcs.py`](list_vpcs.py) | Lists every VPC in a region with its ID, name and status |
| [`list_vpc_lbs.py`](list_vpc_lbs.py) | Lists every VPC load balancer in a region with its ID, name and provisioning status |
| [`lb_status.py`](lb_status.py) | Shows the operating and provisioning status of one load balancer. Exits with code `1` if it is not online and active, so it works in monitoring scripts |
| [`vpc_common.py`](vpc_common.py) | Shared helper for region selection and authentication |

## Setup

```bash
git clone https://github.com/Cruciatus-code/vpc-lb-wrangler.git
cd vpc-lb-wrangler

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Create an API key in the IBM Cloud console under **Manage > Access (IAM) > API keys**. The key needs at least **Viewer** access to VPC Infrastructure Services. Then export it:

```bash
export IBMCLOUD_API_KEY="your_api_key_here"
```

Never hard-code the key in a script or commit it to Git.

## Usage

### Choose a region

Every script picks the region in this order:

1. The `--region` argument
2. The `REGION` environment variable
3. An interactive menu

Supported regions: `us-south`, `us-east`, `br-sao`, `ca-tor`, `eu-es`, `eu-de`, `eu-gb`, `au-syd`, `jp-tok`, `jp-osa`, `in-che`.

### List VPCs

```
$ python3 list_vpcs.py --region us-south
VPC ID: r006-aaaa-1111, Name: prod-vpc, Status: available
VPC ID: r006-bbbb-2222, Name: test-vpc, Status: available
2 VPC(s) found.
```

### List load balancers

```
$ python3 list_vpc_lbs.py --region us-south
Load Balancer ID: abcd-1234, Name: test-alb1, Status: active
Load Balancer ID: efgh-5678, Name: test-alb2, Status: active
2 load balancer(s) found.
```

Run it without `--region` to get the menu:

```
$ python3 list_vpc_lbs.py
Please choose the region from below:
1. us-south
2. us-east
...
11. in-che
Enter the number of your choice: 1
You chose: us-south
```

### Check one load balancer

```
$ python3 lb_status.py <load-balancer-id> --region us-south
Load Balancer ID: s1234-abafcd-1234-abcdefg
Name: 328fe58a-us-south.lb.appdomain.cloud
Operating Status: online
Provisioning Status: active
```

Use the exit code in scripts:

```bash
python3 lb_status.py <load-balancer-id> --region us-south || echo "Load balancer needs attention"
```

The IDs and names above are examples, not real resources.

## Configuration

| Variable | Required | Description |
|---|---|---|
| `IBMCLOUD_API_KEY` | Yes | IBM Cloud API key |
| `REGION` | No | Default region, used when `--region` is not given |

## Repo layout

```
vpc-lb-wrangler/
├── vpc_common.py
├── list_vpcs.py
├── list_vpc_lbs.py
├── lb_status.py
├── requirements.txt
├── .github/ISSUE_TEMPLATE/   # feedback / suggestion / question forms
└── README.md
```

## Feedback, suggestions and questions

Found a bug, have an idea, or want another script added? **[Open an issue](../../issues/new/choose)** and pick a template. Each one is labelled automatically so it's easy to triage:

| I want to... | Template | Label |
|---|---|---|
| Share feedback | Feedback | `feedback` |
| Suggest a feature or a new script | Suggestion | `suggestion` |
| Ask a question | Question | `question` |

You can also add or change labels yourself from the sidebar of any issue. Please never paste your API key in an issue.

---

<div align="center">

Made by **Lavisha**

</div>
