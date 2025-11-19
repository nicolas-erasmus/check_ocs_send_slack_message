#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Simple script to list scheduled observations in the OCS queue.
"""

from aeonlib.ocs import Location
from aeonlib.ocs.saao.facility import SAAOFacility
from aeonlib.conf import Settings
import json
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")

# Load credentials
with open("key.json", "r") as f:
    keys = json.load(f)

ocs_api_token = keys.get("ocs_api_token")
ocs_proposal_id = keys.get("ocs_proposal_id")

# Setup OCS facility
ocs_settings = Settings()
ocs_settings.saao_token = ocs_api_token
saao = SAAOFacility(settings=ocs_settings)

response = saao.client.get(
    "requestgroups/"
)
data = response.json()  # dict

request_groups = data["results"]  # this is the list of request groups

submitter = "ep_robot"
# state = "COMPLETED"
state = "PENDING"
name = ""  # or exact match

# Filter request groups
filtered_groups = [
    rg for rg in request_groups
    if rg.get("submitter") == submitter
    and rg.get("state") == state
    and name in rg.get("name", "")
]

print(len(filtered_groups), f"request groups matching filters")
for rg in filtered_groups:
    print(f"ID: {rg['id']}, Name: {rg['name']}, State: {rg['state']}")
