"""Zero-dependency HTTP REST API, Auth Session, File Vault & UI server for BazarChalo."""

from __future__ import annotations

import argparse
import base64
import json
import mimetypes
import os
import sqlite3
import sys
from http import HTTPStatus
from http.cookies import SimpleCookie
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Any, Callable, Dict, Optional, Tuple
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from backend import db, v2_services, v3_features, v4_hierarchy, v4_features

ADMIN_HTML_PATH = Path(__file__).resolve().parent / "admin.html"
PUBLIC_HTML_PATH = Path(__file__).resolve().parent / "public.html"
DASHBOARD_HTML_PATH = Path(__file__).resolve().parent / "dashboard.html"
ABOUT_HTML_PATH = Path(__file__).resolve().parent / "about.html"
BLOG_HTML_PATH = Path(__file__).resolve().parent / "blog.html"
REVIEWS_HTML_PATH = Path(__file__).resolve().parent / "reviews.html"
ASSETS_DIR = Path(__file__).resolve().parent / "assets"


def _opt_int(val: Optional[str]) -> Optional[int]:
    if val is None or val == "":
        return None
    return int(val)


def _with_conn(db_path: Path, fn: Callable[[sqlite3.Connection], Any]) -> Any:
    conn = db.get_connection(db_path)
    try:
        return fn(conn)
    finally:
        conn.close()


def _extract_token(headers: Optional[Dict[str, str]] = None, explicit_token: Optional[str] = None) -> Optional[str]:
    if explicit_token:
        return explicit_token.strip()
    if not headers:
        return None
    auth = headers.get("Authorization") or headers.get("authorization") or ""
    if auth.lower().startswith("bearer "):
        return auth[7:].strip()
    cookie_hdr = headers.get("Cookie") or headers.get("cookie") or ""
    if cookie_hdr:
        jar = SimpleCookie()
        jar.load(cookie_hdr)
        if "bc_session" in jar:
            return jar["bc_session"].value
    return None


def _json_resp(status: int, payload: Any, extra_headers: Optional[Dict[str, str]] = None) -> Tuple[int, str, bytes, Dict[str, str]]:
    return status, "application/json; charset=utf-8", json.dumps(payload, ensure_ascii=False).encode("utf-8"), (extra_headers or {})


def _decode_file_payload(payload: Dict[str, Any]) -> Tuple[bytes, str, str]:
    filename = Path(payload.get("filename") or "receipt.txt").name
    content_b64 = payload.get("content_base64") or ""
    if "," in content_b64 and content_b64.startswith("data:"):
        content_b64 = content_b64.split(",", 1)[1]
    if content_b64:
        raw_bytes = base64.b64decode(content_b64)
    elif payload.get("content_text") is not None:
        raw_bytes = str(payload["content_text"]).encode("utf-8")
    else:
        raise ValueError("file content (content_base64 or content_text) is required")
    mime_type = payload.get("mime_type") or mimetypes.guess_type(filename)[0] or "application/octet-stream"
    return raw_bytes, filename, mime_type


def dispatch_get(
    db_path: Path,
    raw_path: str,
    token: Optional[str] = None,
) -> Tuple[int, str, bytes, Dict[str, str]]:
    """Handle GET routing in-process so HTTP server and unit tests share one code path."""
    parsed = urlparse(raw_path)
    path = parsed.path
    qs = {k: v[0] for k, v in parse_qs(parsed.query).items()}

    if path in ("/", "/directory"):
        return HTTPStatus.OK, "text/html; charset=utf-8", PUBLIC_HTML_PATH.read_bytes(), {}
    if path in ("/about", "/purpose"):
        return HTTPStatus.OK, "text/html; charset=utf-8", ABOUT_HTML_PATH.read_bytes(), {}
    if path == "/blog":
        return HTTPStatus.OK, "text/html; charset=utf-8", BLOG_HTML_PATH.read_bytes(), {}
    if path == "/reviews":
        return HTTPStatus.OK, "text/html; charset=utf-8", REVIEWS_HTML_PATH.read_bytes(), {}
    if path in ("/dashboard", "/login"):
        return HTTPStatus.OK, "text/html; charset=utf-8", DASHBOARD_HTML_PATH.read_bytes(), {}
    if path == "/admin":
        return HTTPStatus.OK, "text/html; charset=utf-8", ADMIN_HTML_PATH.read_bytes(), {}

    if path.startswith("/uploads/"):
        safe_name = Path(path.replace("/uploads/", "", 1)).name
        file_path = db.UPLOAD_DIR / safe_name
        if not file_path.is_file():
            return _json_resp(HTTPStatus.NOT_FOUND, {"error": "File not found"})
        mime = mimetypes.guess_type(safe_name)[0] or "application/octet-stream"
        return HTTPStatus.OK, mime, file_path.read_bytes(), {}

    if path.startswith("/assets/"):
        safe_name = Path(path.replace("/assets/", "", 1)).name
        file_path = ASSETS_DIR / safe_name
        if not file_path.is_file():
            return _json_resp(HTTPStatus.NOT_FOUND, {"error": "Asset not found"})
        mime = mimetypes.guess_type(safe_name)[0] or "application/octet-stream"
        return HTTPStatus.OK, mime, file_path.read_bytes(), {}

    if path.startswith("/api/bills/") and path.endswith("/download"):
        parts = path.strip("/").split("/")
        bill_id = int(parts[2])

        def _download(conn: sqlite3.Connection) -> Tuple[int, str, bytes, Dict[str, str]]:
            viewer = db.get_user_from_token(conn, token)
            if not viewer:
                return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Login required to download bills"})
            bill = db.get_bill_row(conn, bill_id)
            if not bill:
                return _json_resp(HTTPStatus.NOT_FOUND, {"error": "Bill not found"})
            allowed = (
                viewer["role"] in ("super_admin", "shop_manager")
                or bill["customer_user_id"] == viewer["id"]
                or bill["uploaded_by_user_id"] == viewer["id"]
                or (viewer.get("vendor_id") and bill["vendor_id"] == viewer["vendor_id"])
            )
            if not allowed:
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Access denied to this bill"})
            file_path = db.UPLOAD_DIR / Path(bill["stored_filename"]).name
            if not file_path.is_file():
                return _json_resp(HTTPStatus.NOT_FOUND, {"error": "Stored bill file missing"})
            db.log_activity(conn, viewer["id"], "bill_download", f"Downloaded bill #{bill_id} ({bill['original_filename']})")
            return (
                HTTPStatus.OK,
                bill["mime_type"] or "application/octet-stream",
                file_path.read_bytes(),
                {"Content-Disposition": f'attachment; filename="{bill["original_filename"]}"'},
            )

        return _with_conn(db_path, _download)

    def _run_api(conn: sqlite3.Connection) -> Tuple[int, str, bytes, Dict[str, str]]:
        viewer = db.get_user_from_token(conn, token)

        if path == "/api/auth/me":
            return _json_resp(HTTPStatus.OK, {"user": viewer})
        if path == "/api/dashboard":
            if not viewer:
                return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Authentication required"})
            return _json_resp(HTTPStatus.OK, db.get_role_dashboard(conn, viewer))
        if path == "/api/notifications":
            if not viewer:
                return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Authentication required"})
            return _json_resp(HTTPStatus.OK, v2_services.list_user_notifications(conn, viewer["id"]))
        if path == "/api/plans":
            return _json_resp(HTTPStatus.OK, db.list_subscription_plans(conn))
        if path == "/api/overview":
            return _json_resp(HTTPStatus.OK, db.get_overview(conn))
        if path == "/api/pillars":
            return _json_resp(HTTPStatus.OK, db.list_pillars(conn))
        if path == "/api/categories":
            if viewer and qs.get("q"):
                db.log_activity(conn, viewer["id"], "search", f"Searched categories: {qs['q']}")
            return _json_resp(HTTPStatus.OK, db.list_categories(conn, pillar_slug=qs.get("pillar"), geo_scope=qs.get("geo"), q=qs.get("q")))
        if path == "/api/subcategories":
            return _json_resp(HTTPStatus.OK, db.list_sub_categories(conn, category_id=_opt_int(qs.get("category_id")), category_slug=qs.get("category_slug")))
        if path == "/api/regions":
            return _json_resp(HTTPStatus.OK, db.list_regions(conn, section=qs.get("section"), state=qs.get("state"), highlighted_only=qs.get("highlighted") == "1"))
        if path == "/api/vendors":
            if viewer and qs.get("q"):
                db.log_activity(conn, viewer["id"], "query", f"Queried vendors: {qs['q']}")
            return _json_resp(
                HTTPStatus.OK,
                db.list_vendors(
                    conn,
                    category_id=_opt_int(qs.get("category_id")),
                    region_id=_opt_int(qs.get("region_id")),
                    section=qs.get("section"),
                    buying_mode=qs.get("buying_mode"),
                    q=qs.get("q"),
                    viewer=viewer,
                    enforce_subscription=(qs.get("public") == "1" or (viewer is not None and viewer["role"] == "customer")),
                ),
            )
        if path == "/api/vendor/details" or path == "/api/storefront":
            vid = _opt_int(qs.get("id") or qs.get("vendor_id"))
            if not vid:
                return _json_resp(HTTPStatus.BAD_REQUEST, {"error": "vendor_id is required"})
            vlist = db.list_vendors(conn, viewer=viewer, enforce_subscription=(viewer is None or viewer["role"] == "customer"))
            vendor_card = next((v for v in vlist if v["id"] == vid), None)
            prods = conn.execute("SELECT * FROM vendor_products WHERE vendor_id = ? ORDER BY id DESC", (vid,)).fetchall()
            gal = conn.execute("SELECT * FROM vendor_gallery WHERE vendor_id = ? ORDER BY id DESC", (vid,)).fetchall()
            acts = conn.execute("SELECT * FROM vendor_activity_logs WHERE vendor_id = ? ORDER BY id DESC LIMIT 15", (vid,)).fetchall()
            return _json_resp(HTTPStatus.OK, {
                "vendor": vendor_card,
                "products": [dict(r) for r in prods],
                "gallery": [dict(r) for r in gal],
                "activity_logs": [dict(r) for r in acts],
            })
        if path == "/api/orders":
            if not viewer:
                return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Login required"})
            return _json_resp(HTTPStatus.OK, v2_services.list_orders_for_viewer(conn, viewer))
        if path == "/api/admin/messaging":
            if not viewer or viewer["role"] != "super_admin":
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Super Admin required"})
            return _json_resp(HTTPStatus.OK, {
                "settings": v2_services.get_messaging_settings(conn, mask_secrets=True),
                "templates": v2_services.list_message_templates(conn),
                "outbox": [dict(r) for r in conn.execute("SELECT * FROM notification_outbox ORDER BY id DESC LIMIT 40").fetchall()],
            })
        if path == "/api/experts":
            return _json_resp(HTTPStatus.OK, db.list_experts(conn, service_scope=qs.get("scope"), pillar_id=_opt_int(qs.get("pillar_id"))))
        if path == "/api/requests":
            if viewer and viewer["role"] == "customer":
                return _json_resp(HTTPStatus.OK, db.list_requests(conn, customer_user_id=viewer["id"]))
            if viewer and viewer["role"] == "shop_manager":
                return _json_resp(HTTPStatus.OK, db.list_requests(conn, manager_user_id=viewer["id"]))
            return _json_resp(HTTPStatus.OK, db.list_requests(conn))

        # ── V3/V4: Segments, Occasions, Purposes, Smart Search, Checklists, Activity ──
        if path == "/api/v4/stats":
            v4_hierarchy.ensure_v4_schema_and_seed(conn)
            return _json_resp(HTTPStatus.OK, v4_hierarchy.get_hierarchy_stats(conn))
        if path == "/api/v4/segments":
            v4_hierarchy.ensure_v4_schema_and_seed(conn)
            return _json_resp(HTTPStatus.OK, v4_hierarchy.list_segments(conn, lang=qs.get("lang", "en")))
        if path == "/api/v4/events":
            v4_hierarchy.ensure_v4_schema_and_seed(conn)
            return _json_resp(HTTPStatus.OK, v4_hierarchy.list_events(conn, segment_slug=qs.get("segment", ""), lang=qs.get("lang", "en")))
        if path == "/api/v4/tree":
            v4_hierarchy.ensure_v4_schema_and_seed(conn)
            data = v4_hierarchy.get_event_tree(conn, qs.get("event", ""), lang=qs.get("lang", "en"))
            if not data:
                return _json_resp(HTTPStatus.NOT_FOUND, {"error": "Event not found"})
            return _json_resp(HTTPStatus.OK, data)
        if path == "/api/occasions":
            lang = qs.get("lang", "en")
            v4_hierarchy.ensure_v4_schema_and_seed(conn)
            evs = [e for e in v4_hierarchy.list_events(conn, lang=lang) if e["type"] == "occasion"]
            return _json_resp(HTTPStatus.OK, evs)
        if path == "/api/purposes":
            lang = qs.get("lang", "en")
            v4_hierarchy.ensure_v4_schema_and_seed(conn)
            evs = [e for e in v4_hierarchy.list_events(conn, lang=lang) if e["type"] == "purpose"]
            return _json_resp(HTTPStatus.OK, evs)
        if path == "/api/occasion-items":
            slug = qs.get("slug", "")
            lang = qs.get("lang", "en")
            v4_hierarchy.ensure_v4_schema_and_seed(conn)
            data = v4_hierarchy.get_event_tree(conn, slug, lang) or v3_features.get_occasion_items(slug, lang)
            if not data:
                return _json_resp(HTTPStatus.NOT_FOUND, {"error": "Not found"})
            return _json_resp(HTTPStatus.OK, data)
        if path == "/api/search/autocomplete":
            q = qs.get("q", "")
            lang = qs.get("lang", "en")
            limit = int(qs.get("limit", "15"))
            v4_hierarchy.ensure_v4_schema_and_seed(conn)
            results = v4_hierarchy.sql_autocomplete(conn, q, lang, limit)
            if viewer and q:
                v3_features.log_search(conn, viewer["id"], q, lang, len(results))
            return _json_resp(HTTPStatus.OK, {"query": q, "results": results})
        if path == "/api/my/activity":
            if not viewer:
                return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Login required"})
            return _json_resp(HTTPStatus.OK, {
                "activity": v3_features.get_recent_activity(conn, viewer["id"]),
                "searches": v3_features.get_recent_searches(conn, viewer["id"]),
            })
        if path == "/api/my/checklists":
            if not viewer:
                return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Login required"})
            return _json_resp(HTTPStatus.OK, v3_features.list_checklists(conn, viewer["id"]))
        if path == "/api/my/checklist":
            if not viewer:
                return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Login required"})
            cid = int(qs.get("id", "0"))
            cl = v3_features.get_checklist(conn, cid, viewer["id"])
            if not cl:
                return _json_resp(HTTPStatus.NOT_FOUND, {"error": "Not found"})
            return _json_resp(HTTPStatus.OK, cl)
        if path == "/api/reviews":
            return _json_resp(HTTPStatus.OK, v3_features.list_reviews(conn))
        if path == "/api/v4/map-data":
            v4_features.ensure_v4_ext_schema(conn)
            lat = float(qs.get("lat", "28.6139"))
            lng = float(qs.get("lng", "77.2090"))
            return _json_resp(HTTPStatus.OK, v4_features.get_map_points(conn, lat, lng))
        if path == "/api/v4/match-vendors":
            v4_features.ensure_v4_ext_schema(conn)
            return _json_resp(HTTPStatus.OK, v4_features.match_vendors_for_event(conn, qs.get("slug", "")))
        if path == "/api/vendor/checklist-map":
            if not viewer or not viewer.get("vendor_id"):
                return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Vendor login required"})
            v4_features.ensure_v4_ext_schema(conn)
            return _json_resp(HTTPStatus.OK, v4_features.get_vendor_checklist_items(conn, viewer["vendor_id"]))
        if path == "/api/seo":
            v4_features.ensure_v4_ext_schema(conn)
            return _json_resp(HTTPStatus.OK, v4_features.get_seo_settings(conn))

        return _json_resp(HTTPStatus.NOT_FOUND, {"error": f"Route not found: {path}"})

    try:
        return _with_conn(db_path, _run_api)
    except Exception as exc:
        return _json_resp(HTTPStatus.BAD_REQUEST, {"error": str(exc)})


def dispatch_post(
    db_path: Path,
    raw_path: str,
    payload: Dict[str, Any],
    token: Optional[str] = None,
) -> Tuple[int, str, bytes, Dict[str, str]]:
    """Handle POST routing in-process so HTTP server and unit tests share one code path."""
    path = urlparse(raw_path).path

    if path == "/api/ingest":
        from scripts import ingest_authorized

        provider = (payload.get("provider") or "").strip()
        try:
            if provider == "osm_batch":
                result = ingest_authorized.run_batch_osm(db_path, limit_per_hub=int(payload.get("limit", 15)))
            elif provider == "photon_batch":
                result = ingest_authorized.run_batch_photon(db_path, limit_per_hub=int(payload.get("limit", 15)))
            elif provider == "google_places":
                result = ingest_authorized.ingest_records(
                    db_path,
                    ingest_authorized.fetch_google_places(payload["query"], payload["category_slug"], payload["hub_name"], (payload.get("api_key") or "").strip()),
                )
            elif provider == "mappls":
                result = ingest_authorized.ingest_records(
                    db_path,
                    ingest_authorized.fetch_mappls_places(payload["query"], payload["category_slug"], payload["hub_name"], (payload.get("api_key") or "").strip()),
                )
            else:
                raise ValueError("provider must be one of: osm_batch, photon_batch, google_places, mappls")
            return _json_resp(HTTPStatus.OK, result)
        except Exception as exc:
            return _json_resp(HTTPStatus.BAD_REQUEST, {"error": str(exc)})

    def _run_post(conn: sqlite3.Connection) -> Tuple[int, str, bytes, Dict[str, str]]:
        viewer = db.get_user_from_token(conn, token)

        if path == "/api/auth/register":
            user, new_tok = db.register_user(conn, payload)
            v2_services.notify_all_channels(
                conn,
                "welcome_registration",
                user=user,
                context={"name": user["full_name"], "username": user.get("username") or user["email"]},
                lang=payload.get("lang", "en"),
                action_type="welcome",
            )
            return _json_resp(
                HTTPStatus.CREATED,
                {"user": user, "token": new_tok},
                {"Set-Cookie": f"bc_session={new_tok}; Path=/; HttpOnly; SameSite=Lax"},
            )
        if path == "/api/auth/login":
            user, new_tok = db.login_user(conn, payload.get("email", ""), payload.get("password", ""))
            return _json_resp(
                HTTPStatus.OK,
                {"user": user, "token": new_tok},
                {"Set-Cookie": f"bc_session={new_tok}; Path=/; HttpOnly; SameSite=Lax"},
            )
        if path == "/api/auth/logout":
            if token:
                db.delete_session(conn, token)
            return _json_resp(HTTPStatus.OK, {"ok": True}, {"Set-Cookie": "bc_session=; Path=/; Max-Age=0"})
        if path == "/api/auth/send-otp":
            res = v2_services.send_otp(conn, payload.get("phone", ""), payload.get("purpose", "verify_phone"), payload.get("lang", "en"))
            return _json_resp(HTTPStatus.OK, res)
        if path == "/api/auth/verify-otp":
            res = v2_services.verify_otp(conn, payload.get("phone", ""), payload.get("code", ""), user_id=(viewer["id"] if viewer else None))
            return _json_resp(HTTPStatus.OK, res)

        if path == "/api/categories":
            return _json_resp(HTTPStatus.CREATED, db.add_category(conn, payload))
        if path == "/api/subcategories":
            return _json_resp(HTTPStatus.CREATED, db.add_sub_category(conn, payload))
        if path == "/api/regions":
            return _json_resp(HTTPStatus.CREATED, db.add_region(conn, payload))
        if path == "/api/vendors":
            return _json_resp(HTTPStatus.CREATED, db.add_vendor(conn, payload))
        if path == "/api/experts":
            return _json_resp(HTTPStatus.CREATED, db.add_expert(conn, payload))
        if path == "/api/requests":
            uid = viewer["id"] if viewer else None
            req_row = db.add_concierge_request(conn, payload, customer_user_id=uid)
            v2_services.notify_all_channels(
                conn,
                "query_followup",
                user=viewer,
                phone=payload.get("customer_phone", ""),
                email=payload.get("customer_email", ""),
                context={"name": payload.get("customer_name") or "Guest", "topic": payload.get("notes") or "Guided Market Tour"},
                lang=payload.get("lang", "en"),
                action_type="tour_request",
            )
            return _json_resp(HTTPStatus.CREATED, req_row)

        if not viewer:
            return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Login required"})

        if path == "/api/notifications/read":
            v2_services.mark_notifications_read(conn, viewer["id"])
            return _json_resp(HTTPStatus.OK, {"ok": True})

        if path == "/api/subscriptions":
            sub = db.create_subscription(conn, viewer["id"], payload)
            return _json_resp(HTTPStatus.CREATED, sub)

        if path == "/api/admin/plans":
            if viewer["role"] != "super_admin":
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Super Admin required"})
            return _json_resp(HTTPStatus.OK, db.update_subscription_plan(conn, payload))

        if path == "/api/admin/assign":
            if viewer["role"] != "super_admin":
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Super Admin required"})
            return _json_resp(HTTPStatus.OK, db.assign_shop_manager(conn, int(payload["request_id"]), int(payload["manager_user_id"])))

        if path == "/api/admin/approve-visit":
            if viewer["role"] != "super_admin":
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Super Admin required"})
            return _json_resp(HTTPStatus.OK, db.approve_visit(conn, int(payload["visit_id"]), viewer["id"], payload.get("decision", "approved")))

        if path == "/api/admin/create-user":
            if viewer["role"] != "super_admin":
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Super Admin required"})
            email = (payload.get("email") or "").strip().lower()
            raw_pw = payload.get("password") or ""
            full_name = (payload.get("full_name") or "").strip()
            role = (payload.get("role") or "customer").strip()
            if not email or not raw_pw or not full_name:
                raise ValueError("email, password, full_name required")
            with conn:
                cur = conn.execute(
                    "INSERT INTO users (email, phone, full_name, password_hash, role, vendor_id) VALUES (?, ?, ?, ?, ?, ?)",
                    (email, (payload.get("phone") or "").strip(), full_name, db.hash_password(raw_pw), role, int(payload["vendor_id"]) if payload.get("vendor_id") else None),
                )
            return _json_resp(HTTPStatus.CREATED, db.get_user_by_id(conn, cur.lastrowid))

        if path == "/api/visits":
            if viewer["role"] not in ("shop_manager", "super_admin"):
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Shop Manager role required"})
            mgr_id = int(payload.get("manager_user_id") or viewer["id"])
            if viewer["role"] == "shop_manager":
                mgr_id = viewer["id"]
            return _json_resp(HTTPStatus.CREATED, db.add_or_update_visit(conn, mgr_id, payload))

        if path == "/api/vendor/products":
            if viewer["role"] not in ("vendor", "super_admin"):
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Vendor role required"})
            vid = viewer["vendor_id"] if viewer["role"] == "vendor" else int(payload["vendor_id"])
            if not vid:
                raise ValueError("No vendor profile linked to account")
            return _json_resp(HTTPStatus.CREATED, db.add_vendor_product(conn, vid, payload))

        if path == "/api/vendor/activity":
            if viewer["role"] not in ("vendor", "super_admin"):
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Vendor role required"})
            vid = viewer["vendor_id"] if viewer["role"] == "vendor" else int(payload["vendor_id"])
            return _json_resp(HTTPStatus.CREATED, db.add_vendor_activity(conn, vid, payload.get("update_type", "offer"), payload.get("message", "")))

        if path == "/api/vendor/gallery":
            if viewer["role"] not in ("vendor", "super_admin"):
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Vendor role required"})
            vid = viewer["vendor_id"] if viewer["role"] == "vendor" else int(payload["vendor_id"])
            raw_bytes, filename, _ = _decode_file_payload(payload)
            return _json_resp(HTTPStatus.CREATED, db.add_vendor_gallery_item(conn, vid, raw_bytes, filename, payload.get("caption", "")))

        if path == "/api/orders":
            if viewer["role"] not in ("customer", "super_admin"):
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Customer account required to initiate vendor orders"})
            ord_res = v2_services.create_customer_order(conn, viewer["id"], payload)
            v2_services.notify_all_channels(
                conn,
                "vendor_order_pending_shopman",
                user=viewer,
                context={"order_id": ord_res["id"], "vendor_name": ord_res.get("vendor_name", "Vendor"), "amount": ord_res.get("total_net_inr", 0)},
                action_type="order_created",
            )
            return _json_resp(HTTPStatus.CREATED, ord_res)

        if path == "/api/orders/approve-payment":
            try:
                res = v2_services.approve_order_payment(conn, int(payload["order_id"]), viewer, payload.get("notes", ""))
                cust = db.get_user_by_id(conn, res["customer_user_id"]) if res.get("customer_user_id") else None
                v2_services.notify_all_channels(
                    conn,
                    "shopman_payment_approved",
                    user=cust,
                    context={"name": (cust or {}).get("full_name", "Customer"), "order_id": res["id"], "vendor_name": res.get("vendor_name", "Vendor"), "amount": res.get("total_net_inr", 0)},
                    action_type="order_approved",
                )
                return _json_resp(HTTPStatus.OK, res)
            except PermissionError as exc:
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": str(exc)})

        if path == "/api/orders/pay":
            try:
                res = v2_services.pay_approved_order(conn, int(payload["order_id"]), viewer["id"])
                v2_services.notify_all_channels(
                    conn,
                    "order_paid_confirmation",
                    user=viewer,
                    context={"name": viewer["full_name"], "order_id": res["id"], "vendor_name": res.get("vendor_name", "Vendor"), "amount": res.get("total_net_inr", 0)},
                    action_type="order_paid",
                )
                return _json_resp(HTTPStatus.OK, res)
            except PermissionError as exc:
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": str(exc)})

        if path == "/api/admin/messaging/settings":
            if viewer["role"] != "super_admin":
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Super Admin required"})
            return _json_resp(HTTPStatus.OK, v2_services.update_messaging_settings(conn, payload))

        if path == "/api/admin/messaging/template":
            if viewer["role"] != "super_admin":
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Super Admin required"})
            return _json_resp(HTTPStatus.OK, v2_services.upsert_message_template(conn, payload))

        if path == "/api/admin/messaging/test-send":
            if viewer["role"] != "super_admin":
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Super Admin required"})
            return _json_resp(HTTPStatus.OK, v2_services.trigger_template_message(
                conn,
                payload.get("template_key", "welcome_registration"),
                payload.get("recipient", viewer["email"]),
                payload.get("context") or {"name": viewer["full_name"], "username": viewer.get("username", "superadmin"), "otp": "482910"},
                lang=payload.get("lang", "en"),
            ))

        if path == "/api/bills":
            raw_bytes, filename, mime = _decode_file_payload(payload)
            cust_id = viewer["id"] if viewer["role"] == "customer" else (int(payload["customer_user_id"]) if payload.get("customer_user_id") else None)
            ven_id = viewer["vendor_id"] if viewer["role"] == "vendor" else (int(payload["vendor_id"]) if payload.get("vendor_id") else None)
            bill = db.add_bill_receipt(
                conn,
                uploaded_by_user_id=viewer["id"],
                raw_bytes=raw_bytes,
                filename=filename,
                mime_type=mime,
                customer_user_id=cust_id,
                vendor_id=ven_id,
                request_id=int(payload["request_id"]) if payload.get("request_id") else None,
                bill_number=payload.get("bill_number", ""),
                amount_inr=float(payload.get("amount_inr") or 0),
                notes=payload.get("notes", ""),
            )
            return _json_resp(HTTPStatus.CREATED, bill)

        # ── V3: Checklists & Activity ──
        if path == "/api/my/checklists":
            if not viewer:
                return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Login required"})
            v3_features.ensure_v3_schema(conn)
            slug = payload.get("slug", "")
            ctype = payload.get("type", "occasion")
            delivery = payload.get("delivery_mode", "self")
            result = v3_features.create_checklist(conn, viewer["id"], slug, ctype, delivery)
            v2_services.notify_all_channels(
                conn,
                "checklist_saved",
                user=viewer,
                context={"name": viewer["full_name"], "event_name": slug, "item_count": len(result.get("items") or []), "mode": delivery},
                action_type="checklist_saved",
            )
            return _json_resp(HTTPStatus.CREATED, result)
        if path == "/api/my/checklist/update":
            if not viewer:
                return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Login required"})
            cid = int(payload.get("id", 0))
            checked = payload.get("checked_items", [])
            delivery = payload.get("delivery_mode")
            notes = payload.get("notes")
            result = v3_features.update_checklist(conn, cid, viewer["id"], checked, delivery, notes)
            v3_features.log_activity(conn, viewer["id"], "checklist_updated", str(cid))
            return _json_resp(HTTPStatus.OK, result)
        if path == "/api/my/activity/log":
            if not viewer:
                return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Login required"})
            v3_features.log_activity(conn, viewer["id"], payload.get("action", "page_view"), payload.get("detail", ""))
            return _json_resp(HTTPStatus.OK, {"ok": True})
        if path == "/api/reviews":
            v3_features.ensure_v3_schema(conn)
            res = v3_features.add_review(
                conn,
                reviewer_name=payload.get("reviewer_name", ""),
                city=payload.get("city", ""),
                category=payload.get("category", "General"),
                rating=int(payload.get("rating", 5)),
                title=payload.get("title", ""),
                comment=payload.get("comment", ""),
            )
            return _json_resp(HTTPStatus.CREATED, res)
        if path == "/api/vendor/checklist-map":
            if not viewer or not viewer.get("vendor_id"):
                return _json_resp(HTTPStatus.UNAUTHORIZED, {"error": "Vendor login required"})
            v4_features.ensure_v4_ext_schema(conn)
            return _json_resp(HTTPStatus.OK, v4_features.set_vendor_checklist_items(
                conn, viewer["vendor_id"], payload.get("event_slug", ""), payload.get("items", [])
            ))
        if path == "/api/admin/seo":
            if not viewer or viewer["role"] != "super_admin":
                return _json_resp(HTTPStatus.FORBIDDEN, {"error": "Super Admin required"})
            v4_features.ensure_v4_ext_schema(conn)
            return _json_resp(HTTPStatus.OK, v4_features.update_seo_settings(conn, payload))

        return _json_resp(HTTPStatus.NOT_FOUND, {"error": f"Route not found: {path}"})

    try:
        return _with_conn(db_path, _run_post)
    except (ValueError, json.JSONDecodeError, sqlite3.IntegrityError) as exc:
        return _json_resp(HTTPStatus.BAD_REQUEST, {"error": str(exc)})


class ConciergeHandler(BaseHTTPRequestHandler):
    """REST, Auth, Upload Vault & UI request handler backed by SQLite."""

    db_path: Path = db.DEFAULT_DB_PATH

    def log_message(self, format: str, *args: Any) -> None:
        if getattr(self.server, "verbose", True):
            super().log_message(format, *args)

    def _send_raw(self, status: int, content_type: str, body: bytes, extra_headers: Optional[Dict[str, str]] = None) -> None:
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        for k, v in (extra_headers or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        token = _extract_token(dict(self.headers))
        status, ctype, body, hdrs = dispatch_get(self.db_path, self.path, token=token)
        self._send_raw(status, ctype, body, hdrs)

    def do_POST(self) -> None:
        token = _extract_token(dict(self.headers))
        length = int(self.headers.get("Content-Length", "0"))
        try:
            body_dict = json.loads(self.rfile.read(length).decode("utf-8")) if length > 0 else {}
        except json.JSONDecodeError as exc:
            self._send_raw(HTTPStatus.BAD_REQUEST, "application/json; charset=utf-8", json.dumps({"error": str(exc)}).encode("utf-8"))
            return
        status, ctype, body, hdrs = dispatch_post(self.db_path, self.path, body_dict, token=token)
        self._send_raw(status, ctype, body, hdrs)


def create_server(host: str = "127.0.0.1", port: int = 8787, db_path: Path = db.DEFAULT_DB_PATH, verbose: bool = True) -> ThreadingHTTPServer:
    class CustomHandler(ConciergeHandler):
        pass

    CustomHandler.db_path = Path(db_path)
    server = ThreadingHTTPServer((host, port), CustomHandler)
    server.verbose = verbose  # type: ignore[attr-defined]
    return server


def main() -> None:
    env_port = os.environ.get("PORT")
    default_host = "0.0.0.0" if env_port else "127.0.0.1"
    default_port = int(env_port) if env_port else 8787

    parser = argparse.ArgumentParser(description="Run the BazarChalo API, Auth & UI Server.")
    parser.add_argument("--host", default=default_host)
    parser.add_argument("--port", type=int, default=default_port)
    parser.add_argument("--db", type=Path, default=db.DEFAULT_DB_PATH)
    args = parser.parse_args()

    conn = db.get_connection(args.db)
    try:
        db.init_schema(conn)
        if conn.execute("SELECT COUNT(*) FROM pillars").fetchone()[0] == 0:
            db.seed_master_data(conn)
        else:
            db.seed_plans_and_demo_accounts(conn)
    finally:
        conn.close()

    server = create_server(host=args.host, port=args.port, db_path=args.db)
    print(f"BazarChalo Backend running at http://{args.host}:{args.port}/ (DB: {args.db})")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down.")
        server.server_close()


if __name__ == "__main__":
    main()
