#!/usr/bin/env python3
"""Create non-consumable in-app products from tools/products.csv in App Store Connect and Google Play.

    python3 tools/create_iap.py gamebook_archion gamebook_gulasspagety            # dry run: what would be created
    python3 tools/create_iap.py gamebook_archion gamebook_gulasspagety --apply    # create (skips existing ones)
    ... --only asc | --only play

env: APP_STORE_CONNECT_API_KEY_PATH (fastlane api_key json, key with write access),
     SUPPLY_JSON_KEY (Play service account json). ASC client: tools/asc.py; Play token: Store/store-ops/scripts/play_pull.py, else google-auth.
In CI: .github/workflows/store-iap.yml (Actions → Store IAP → Run; apply=false is the dry run).
ASC: NON_CONSUMABLE (Family Sharing: the API refuses it, switch it on by hand), cs + en-US localization, every territory, USD base price from the CSV.
The review screenshot (docs/store-products.md step 5) still has to be added by hand before submitting.
Play: one-time product (monetization API), purchase option 'buy' (legacy compatible), en-US + cs-CZ listing,
USD price converted to every region by Play, active.
"""

import argparse
import csv
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STORE = ROOT.parent / "Store" / "store-ops" / "scripts"
BUNDLE = PACKAGE = "com.ol1n.webtoon"


def products(ids):
    rows = {r["product_id"]: r for r in csv.DictReader((ROOT / "tools/products.csv").open())}
    if missing := [i for i in ids if i not in rows]:
        sys.exit(f"not in tools/products.csv: {missing}")
    return [rows[i] for i in ids]


def asc_create(rows, apply):
    sys.path.insert(0, str(STORE))
    sys.path.insert(0, str(ROOT / "tools"))  # tools/asc.py (copy of Store/store-ops/scripts/asc.py) wins
    import asc

    app = asc.app_id(BUNDLE)
    for v in asc.call(f"/v1/apps/{app}/appStoreVersions?limit=5")["data"]:
        print(f"asc version {v['attributes']['platform']} {v['attributes']['versionString']}: {v['attributes']['appStoreState']}")
    existing, url = {}, f"/v1/apps/{app}/inAppPurchasesV2?limit=200"
    while url:
        r = asc.call(url)
        existing |= {x["attributes"]["productId"]: x["id"] for x in r["data"]}
        url = r.get("links", {}).get("next")
    for p in rows:
        pid = p["product_id"]
        iap = existing.get(pid)
        if iap:  # finish one a failed run left half made (no localization / availability / price)
            locs = {x["attributes"]["locale"] for x in asc.call(f"/v2/inAppPurchases/{iap}/inAppPurchaseLocalizations")["data"]}
            try:
                has_avail = bool(asc.call(f"/v2/inAppPurchases/{iap}/iapPriceSchedule").get("data"))
            except RuntimeError:
                has_avail = False
            if {"cs", "en-US"} <= locs and has_avail:
                print(f"asc {pid}: exists, skipped")
                continue
            print(f"asc {pid}: exists ({iap}), finishing: localizations {sorted(locs)}, price schedule {has_avail}")
        else:
            locs = set()
            print(f"asc {pid}: create NON_CONSUMABLE {p['price_usd']} USD, cs '{p['name_cs']}', en '{p['name_en']}'")
        if not apply:
            continue
        if not iap:
            iap = asc.call("/v2/inAppPurchases", "POST", {"data": {
                "type": "inAppPurchases",
                "attributes": {"name": pid, "productId": pid, "inAppPurchaseType": "NON_CONSUMABLE"},
                "relationships": {"app": {"data": {"type": "apps", "id": app}}}}})["data"]["id"]
        for locale, name, desc in (("cs", p["name_cs"], p["description_cs"]), ("en-US", p["name_en"], p["description_en"])):
            if locale in locs:
                continue
            asc.call("/v1/inAppPurchaseLocalizations", "POST", {"data": {
                "type": "inAppPurchaseLocalizations", "attributes": {"locale": locale, "name": name, "description": desc},
                "relationships": {"inAppPurchaseV2": {"data": {"type": "inAppPurchases", "id": iap}}}}})
        terr, url = [], "/v1/territories?limit=200"
        while url:
            r = asc.call(url)
            terr += [{"type": "territories", "id": t["id"]} for t in r["data"]]
            url = r.get("links", {}).get("next")
        asc.call("/v1/inAppPurchaseAvailabilities", "POST", {"data": {
            "type": "inAppPurchaseAvailabilities", "attributes": {"availableInNewTerritories": True},
            "relationships": {"inAppPurchase": {"data": {"type": "inAppPurchases", "id": iap}},
                              "availableTerritories": {"data": terr}}}})
        point, url = None, f"/v2/inAppPurchases/{iap}/pricePoints?filter[territory]=USA&limit=200"
        while url and not point:
            r = asc.call(url)
            point = next((x["id"] for x in r["data"] if x["attributes"]["customerPrice"] == p["price_usd"]), None)
            url = r.get("links", {}).get("next")
        if not point:
            sys.exit(f"asc {pid}: no USA price point {p['price_usd']}")
        asc.call("/v1/inAppPurchasePriceSchedules", "POST", {
            "data": {"type": "inAppPurchasePriceSchedules", "relationships": {
                "inAppPurchase": {"data": {"type": "inAppPurchases", "id": iap}},
                "baseTerritory": {"data": {"type": "territories", "id": "USA"}},
                "manualPrices": {"data": [{"type": "inAppPurchasePrices", "id": "${p0}"}]}}},
            "included": [{"type": "inAppPurchasePrices", "id": "${p0}", "attributes": {"startDate": None},
                          "relationships": {"inAppPurchasePricePoint": {"data": {"type": "inAppPurchasePricePoints", "id": point}}}}]})
        print(f"asc {pid}: created ({iap}); add the review screenshot before submitting")


def play_token(key):
    try:
        sys.path.insert(0, str(STORE))
        from play_pull import token
        return token(key)
    except ImportError:  # no Store checkout: google-auth (uv run --with google-auth --with requests)
        from google.auth.transport.requests import Request
        from google.oauth2 import service_account
        c = service_account.Credentials.from_service_account_file(
            key, scopes=["https://www.googleapis.com/auth/androidpublisher"])
        c.refresh(Request())
        return c.token


def play_create(rows, apply):
    """Play monetization API (oneTimeProducts); the legacy inappproducts API answers 403 'migrate'."""
    tok = play_token(os.environ["SUPPLY_JSON_KEY"])
    base = f"https://androidpublisher.googleapis.com/androidpublisher/v3/applications/{PACKAGE}"

    def call(path, method="GET", body=None):
        req = urllib.request.Request(base + path, json.dumps(body).encode() if body is not None else None,
                                     {"Authorization": "Bearer " + tok, "Content-Type": "application/json"}, method=method)
        try:
            return json.load(urllib.request.urlopen(req))
        except urllib.error.HTTPError as e:
            if e.code == 404 and method == "GET":
                return None
            raise SystemExit(f"play {method} {path}: {e.code} {e.read().decode()[:600]}")

    for p in rows:
        pid = p["product_id"]
        if call(f"/oneTimeProducts/{pid}"):
            print(f"play {pid}: exists, skipped")
            continue
        print(f"play {pid}: create one-time product {p['price_usd']} USD, cs '{p['name_cs']}', en '{p['name_en']}'")
        if not apply:
            continue
        usd = float(p["price_usd"])
        conv = call("/pricing:convertRegionPrices", "POST", {"price": {
            "currencyCode": "USD", "units": str(int(usd)), "nanos": round((usd - int(usd)) * 1e9)}})
        regions = [{"regionCode": code, "price": v["price"], "availability": "AVAILABLE"}
                   for code, v in sorted(conv["convertedRegionPrices"].items())]
        version = conv.get("regionVersion", {}).get("version", "2022/02")
        body = {"packageName": PACKAGE, "productId": pid,
                "listings": [{"languageCode": "en-US", "title": p["name_en"], "description": p["description_en"]},
                             {"languageCode": "cs-CZ", "title": p["name_cs"], "description": p["description_cs"]}],
                "purchaseOptions": [{"purchaseOptionId": "buy", "buyOption": {"legacyCompatible": True},
                                     "regionalPricingAndAvailabilityConfigs": regions}]}
        call("/oneTimeProducts:batchUpdate", "POST", {"requests": [{  # single PATCH answers an HTML 404
            "oneTimeProduct": body, "updateMask": "listings,purchaseOptions",
            "regionsVersion": {"version": version}, "allowMissing": True}]})
        call(f"/oneTimeProducts/{pid}/purchaseOptions:batchUpdateStates", "POST", {"requests": [
            {"activatePurchaseOptionRequest": {"packageName": PACKAGE, "productId": pid, "purchaseOptionId": "buy"}}]})
        print(f"play {pid}: created and active ({len(regions)} regions)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("ids", nargs="+")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--only", choices=["asc", "play"])
    args = ap.parse_args()
    rows = products(args.ids)
    if args.only != "play":
        asc_create(rows, args.apply)
    if args.only != "asc":
        play_create(rows, args.apply)


if __name__ == "__main__":
    main()
