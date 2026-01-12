#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Mon Jan 12 17:45:59 2026

@author: korr
"""

import requests
import json

def parse(rawData: bytes):
    payload = json.loads(rawData)
    items = payload["data"]  
    return items

def detectChange(old_items, new_items):
    old_ids = {item["userAssetId"] for item in old_items}
    new_ids = {item["userAssetId"] for item in new_items}

    added_ids = new_ids - old_ids
    removed_ids = old_ids - new_ids

    added = [item for item in new_items if item["userAssetId"] in added_ids]
    removed = [item for item in old_items if item["userAssetId"] in removed_ids]

    return added, removed


userID = 363042553
url = f"https://inventory.roblox.com/v1/users/{userID}/assets/collectibles"

data = requests.get(url)
items = parse(data.content)

print(f"Loaded {len(items)} items")

# add detect change stuff
# im going bed.
