"""Authorized & open-data vendor ingestion CLI (CSV, Google Places API, Mappls API, OpenStreetMap Overpass)."""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend import db

# Curated market/industrial bounding boxes (south, west, north, east) + target category & hub
PUBLIC_HUB_RECIPES: List[Tuple[str, str, str, Tuple[float, float, float, float], str]] = [
    ("Chandni Chowk & Kinari Bazar", "bridal-lehenga-trousseau", "cloth|jewelry|boutique|tailor", (28.649, 77.222, 28.659, 77.236), "both"),
    ("Sadar Bazar", "diwali-deepawali-shopping", "variety_store|gift|kitchenware|houseware|wholesale", (28.654, 77.207, 28.663, 77.219), "bulk"),
    ("Karol Bagh & Gaffar Market", "groom-sherwani-safa-accessories", "clothes|jewelry|electronics|mobile_phone", (28.646, 77.184, 28.656, 77.196), "both"),
    ("Lajpat Nagar Central Market", "everyday-menswear-womenswear-kidswear", "clothes|shoes|boutique|tailor", (28.564, 77.237, 28.574, 77.248), "retail"),
    ("Kirti Nagar Furniture & Marble Hub", "home-furniture-mattresses", "furniture|interior_decoration|kitchen", (28.641, 77.136, 28.652, 77.152), "both"),
    ("Nehru Place", "personal-tech-laptops-mobiles", "computer|electronics|mobile_phone", (28.545, 77.248, 28.553, 77.256), "both"),
    ("MG Road Furniture, Lighting & Marble Hub", "bespoke-solid-wood-designer-furniture", "furniture|lighting|bathroom_furnishing|carpet", (28.476, 77.078, 28.486, 77.108), "both"),
    ("Okhla Industrial Area (Phase I-III)", "commercial-printing-press-offset-flex-uv", "industrial|printing|electronics|packaging", (28.516, 77.265, 28.546, 77.292), "bulk"),
    ("Peenya Engineering, CNC & Automation Hub", "cnc-lathe-mechanical-engineering-workshop", "industrial|hardware|machinery|engineering", (13.018, 77.495, 13.042, 77.528), "bulk"),
    ("Surat Textile & Diamond Machinery Hub", "textile-weaving-dyeing-garment-factory", "fabric|clothes|wholesale|textile", (21.178, 72.830, 21.198, 72.852), "bulk"),
]


def ingest_records(db_path: Path, records: Iterable[Dict[str, Any]]) -> Dict[str, int]:
    """Insert validated vendor records cleanly into SQLite."""
    conn = db.get_connection(db_path)
    inserted = 0
    skipped = 0
    try:
        for rec in records:
            try:
                db.add_vendor(conn, rec)
                inserted += 1
            except Exception:
                skipped += 1
    finally:
        conn.close()
    return {"inserted": inserted, "skipped": skipped}


def load_csv_records(csv_path: Path, default_source: str) -> List[Dict[str, Any]]:
    """Read normalized vendor records from a UTF-8 CSV file."""
    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        records = []
        for row in reader:
            records.append({
                "name": row.get("name", ""),
                "category_slug": row.get("category_slug", ""),
                "hub_name": row.get("hub_name", ""),
                "address": row.get("address", ""),
                "phone": row.get("phone", ""),
                "whatsapp": row.get("whatsapp", ""),
                "website": row.get("website", ""),
                "gstin": row.get("gstin", ""),
                "buying_mode": row.get("buying_mode", "both"),
                "price_tier": row.get("price_tier", "mid"),
                "source": row.get("source") or default_source,
                "external_place_id": row.get("external_place_id", ""),
                "verified": row.get("verified", "0") in ("1", "true", "True", "yes"),
                "notes": row.get("notes", ""),
            })
        return records


def fetch_google_places(query: str, category_slug: str, hub_name: str, api_key: str) -> List[Dict[str, Any]]:
    """Fetch vendor listings via official Google Places API (New) searchText endpoint."""
    req = Request(
        "https://places.googleapis.com/v1/places:searchText",
        data=json.dumps({"textQuery": query, "languageCode": "en"}).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "X-Goog-Api-Key": api_key,
            "X-Goog-FieldMask": "places.id,places.displayName,places.formattedAddress,places.nationalPhoneNumber,places.websiteUri",
        },
        method="POST",
    )
    with urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    out = []
    for place in payload.get("places", []):
        out.append({
            "name": (place.get("displayName") or {}).get("text", ""),
            "category_slug": category_slug,
            "hub_name": hub_name,
            "address": place.get("formattedAddress", ""),
            "phone": place.get("nationalPhoneNumber", ""),
            "website": place.get("websiteUri", ""),
            "source": "google_places",
            "external_place_id": f"gp:{place.get('id', '')}",
            "verified": False,
            "notes": f"Imported from Google Places query: {query}",
        })
    return out


def fetch_mappls_places(query: str, category_slug: str, hub_name: str, token: str) -> List[Dict[str, Any]]:
    """Fetch vendor listings via official Mappls Text Search API."""
    url = f"https://atlas.mappls.com/api/places/textsearch/json?{urlencode({'query': query})}"
    req = Request(url, headers={"Authorization": f"Bearer {token}"})
    with urlopen(req, timeout=20) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    out = []
    for item in payload.get("suggestedLocations", []):
        out.append({
            "name": item.get("placeName", ""),
            "category_slug": category_slug,
            "hub_name": hub_name,
            "address": item.get("placeAddress", ""),
            "source": "mappls",
            "external_place_id": f"mappls:{item.get('eLoc', '')}",
            "verified": False,
            "notes": f"Imported from Mappls query: {query}",
        })
    return out


def fetch_osm_overpass(
    hub_name: str,
    category_slug: str,
    shop_regex: str,
    bbox: Tuple[float, float, float, float],
    buying_mode: str = "both",
    limit: int = 25,
) -> List[Dict[str, Any]]:
    """Fetch open-data (ODbL) named businesses from OpenStreetMap Overpass API without requiring an API key."""
    s, w, n, e = bbox
    overpass_ql = (
        f"[out:json][timeout:10];"
        f"(node[\"name\"][\"shop\"~\"{shop_regex}\"]({s},{w},{n},{e});"
        f"node[\"name\"][\"industrial\"]({s},{w},{n},{e}););"
        f"out {limit};"
    )
    payload = None
    last_err: Optional[Exception] = None
    for endpoint in ("https://overpass.kumi.systems/api/interpreter", "https://overpass-api.de/api/interpreter"):
        req = Request(
            endpoint,
            data=urlencode({"data": overpass_ql}).encode("utf-8"),
            headers={"User-Agent": "ShoppingConcierge/1.0 (open-data directory builder)"},
            method="POST",
        )
        try:
            with urlopen(req, timeout=15) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
            break
        except Exception as exc:
            last_err = exc
    if payload is None:
        raise RuntimeError(str(last_err))

    out = []
    for el in payload.get("elements", []):
        tags = el.get("tags") or {}
        name = (tags.get("name") or "").strip()
        if not name:
            continue
        addr_parts = [tags.get("addr:housenumber", ""), tags.get("addr:street", ""), tags.get("addr:suburb", ""), tags.get("addr:city", "")]
        address = ", ".join(p for p in addr_parts if p).strip() or hub_name
        out.append({
            "name": name,
            "category_slug": category_slug,
            "hub_name": hub_name,
            "address": address,
            "phone": tags.get("phone") or tags.get("contact:phone") or "",
            "website": tags.get("website") or tags.get("contact:website") or "",
            "buying_mode": buying_mode,
            "source": "osm_overpass",
            "external_place_id": f"osm:{el.get('type', 'node')}:{el.get('id')}",
            "verified": False,
            "notes": f"OSM tag: shop={tags.get('shop', '') or tags.get('industrial', '')}".strip(),
        })
    return out


def fetch_photon_osm(
    hub_name: str,
    category_slug: str,
    bbox: Tuple[float, float, float, float],
    buying_mode: str = "both",
    limit: int = 15,
) -> List[Dict[str, Any]]:
    """Fetch bounded Indian open-data POIs via Photon (komoot.io) using strict bbox filtering."""
    s, w, n, e = bbox
    lat = (s + n) / 2.0
    lon = (w + e) / 2.0
    url = "https://photon.komoot.io/api/?" + urlencode({
        "q": hub_name.split("&")[0].strip(),
        "lat": round(lat, 5),
        "lon": round(lon, 5),
        "osm_tag": "shop",
        "limit": limit,
    })
    req = Request(url, headers={"User-Agent": "ShoppingConcierge/1.0 (open-data directory builder)"})
    with urlopen(req, timeout=12) as resp:
        payload = json.loads(resp.read().decode("utf-8"))

    out = []
    # Expand bbox slightly (+0.04 deg ~ 4km) so matching district shops are captured without pulling other cities
    pad = 0.04
    for feat in payload.get("features", []):
        props = feat.get("properties") or {}
        coords = (feat.get("geometry") or {}).get("coordinates") or []
        if props.get("countrycode") != "IN" or len(coords) < 2:
            continue
        plon, plat = float(coords[0]), float(coords[1])
        if not ((s - pad) <= plat <= (n + pad) and (w - pad) <= plon <= (e + pad)):
            continue
        name = (props.get("name") or "").strip()
        if not name:
            continue
        addr = ", ".join(str(props[k]) for k in ("street", "locality", "district", "city", "state") if props.get(k))
        out.append({
            "name": name,
            "category_slug": category_slug,
            "hub_name": hub_name,
            "address": addr or hub_name,
            "buying_mode": buying_mode,
            "source": "osm_overpass",
            "external_place_id": f"osm:{props.get('osm_type', 'N')}:{props.get('osm_id')}",
            "verified": False,
            "notes": f"OpenStreetMap POI ({props.get('osm_value', 'shop')})",
        })
    return out


def run_batch_photon(db_path: Path, limit_per_hub: int = 15) -> Dict[str, Any]:
    """Run fast bounded Photon open-data import across curated Indian hubs."""
    total_inserted = 0
    total_skipped = 0
    errors: List[str] = []
    for hub_name, cat_slug, _regex, bbox, buying_mode in PUBLIC_HUB_RECIPES:
        try:
            records = fetch_photon_osm(hub_name, cat_slug, bbox, buying_mode=buying_mode, limit=limit_per_hub)
            res = ingest_records(db_path, records)
            total_inserted += res["inserted"]
            total_skipped += res["skipped"]
        except Exception as exc:
            errors.append(f"{hub_name}: {exc}")
    return {"inserted": total_inserted, "skipped": total_skipped, "errors": errors}


def run_batch_osm(db_path: Path, limit_per_hub: int = 15) -> Dict[str, Any]:
    """Populate initial open-data public listings across curated NCR & Pan-India hubs."""
    total_inserted = 0
    total_skipped = 0
    errors: List[str] = []
    for hub_name, cat_slug, shop_regex, bbox, buying_mode in PUBLIC_HUB_RECIPES:
        try:
            records = fetch_osm_overpass(hub_name, cat_slug, shop_regex, bbox, buying_mode=buying_mode, limit=limit_per_hub)
            res = ingest_records(db_path, records)
            total_inserted += res["inserted"]
            total_skipped += res["skipped"]
        except Exception as exc:
            errors.append(f"{hub_name}: {exc}")
    return {"inserted": total_inserted, "skipped": total_skipped, "errors": errors}


def main() -> None:
    parser = argparse.ArgumentParser(description="Import vendors via CSV, Google Places, Mappls, or OpenStreetMap Overpass.")
    parser.add_argument("--mode", choices=["csv", "google_places", "mappls", "osm_batch", "photon_batch"], required=True)
    parser.add_argument("--db", type=Path, default=db.DEFAULT_DB_PATH)
    parser.add_argument("--file", type=Path, help="Path to CSV file when --mode csv")
    parser.add_argument("--source", default="trade_association", help="Vendor source label for CSV")
    parser.add_argument("--query", help="Search query for Google Places / Mappls")
    parser.add_argument("--category", help="Target category slug")
    parser.add_argument("--hub", help="Target hub_name from regions table")
    parser.add_argument("--limit", type=int, default=15, help="Max results per hub in osm_batch")
    args = parser.parse_args()

    if args.mode == "osm_batch":
        print(json.dumps(run_batch_osm(args.db, limit_per_hub=args.limit), ensure_ascii=False))
        return
    if args.mode == "photon_batch":
        print(json.dumps(run_batch_photon(args.db, limit_per_hub=args.limit), ensure_ascii=False))
        return

    if args.mode == "csv":
        if not args.file:
            raise SystemExit("--file is required for --mode csv")
        records = load_csv_records(args.file, args.source)
    elif args.mode == "google_places":
        api_key = os.environ.get("GOOGLE_PLACES_API_KEY", "")
        if not api_key or not args.query or not args.category or not args.hub:
            raise SystemExit("Set GOOGLE_PLACES_API_KEY and pass --query, --category, --hub")
        records = fetch_google_places(args.query, args.category, args.hub, api_key)
    else:
        token = os.environ.get("MAPPLS_ACCESS_TOKEN", "")
        if not token or not args.query or not args.category or not args.hub:
            raise SystemExit("Set MAPPLS_ACCESS_TOKEN and pass --query, --category, --hub")
        records = fetch_mappls_places(args.query, args.category, args.hub, token)

    summary = ingest_records(args.db, records)
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
