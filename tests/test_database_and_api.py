"""Automated tests for BazarChalo schema, 4-role dashboards, subscription gating, vehicles, and bills vault."""

from __future__ import annotations

import base64
import json
import tempfile
import unittest
from pathlib import Path

from backend import db, server
from scripts import ingest_authorized


class BazarChaloTest(unittest.TestCase):
    def setUp(self) -> None:
        self.tmpdir = tempfile.TemporaryDirectory()
        self.db_path = Path(self.tmpdir.name) / "test_concierge.db"
        self._orig_upload_dir = db.UPLOAD_DIR
        db.UPLOAD_DIR = Path(self.tmpdir.name) / "uploads"

        conn = db.get_connection(self.db_path)
        try:
            self.overview = db.seed_master_data(conn)
        finally:
            conn.close()

    def tearDown(self) -> None:
        db.UPLOAD_DIR = self._orig_upload_dir
        self.tmpdir.cleanup()

    def _get(self, path: str, token: str = ""):
        status, _, raw, hdrs = server.dispatch_get(self.db_path, path, token=token or None)
        return int(status), json.loads(raw.decode("utf-8")), hdrs

    def _post(self, path: str, payload: dict, token: str = ""):
        status, _, raw, hdrs = server.dispatch_post(self.db_path, path, payload, token=token or None)
        return int(status), json.loads(raw.decode("utf-8")), hdrs

    def test_seeded_scale_and_required_domains(self) -> None:
        self.assertEqual(self.overview["pillars"], 5)
        self.assertGreaterEqual(self.overview["categories"], 150)
        self.assertGreaterEqual(self.overview["sub_categories"], 600)
        sections = self.overview["regions_by_section"]
        self.assertGreaterEqual(sections["delhi_ncr"], 20)
        self.assertGreaterEqual(sections["pan_india"], 20)
        self.assertGreaterEqual(sections["international"], 5)

        conn = db.get_connection(self.db_path)
        try:
            cat_names = {c["name_en"] for c in db.list_categories(conn)}
            for expected in (
                "Diwali & Deepawali Shopping",
                "Kitty Party & Ladies Club Shopping",
                "Mundan Sanskar (First Haircut Ceremony)",
                "Antyeshti / Antim Sanskar (Cremation & Death Rites)",
                "Ganesh Puja Mega Pandal Setup",
                "Durga Puja Pandal & Cultural Event",
                "Chemical Plant & Reactor Setup (Pan-India)",
                "Rice Mill & Paddy Processing Plant",
                "New Restaurant & Cloud Kitchen Full Setup",
                "Restaurant / Factory Closure & Liquidation",
            ):
                self.assertIn(expected, cat_names)
        finally:
            conn.close()

    def test_public_pages_and_directory_filters(self) -> None:
        for route, text in (
            ("/", "Bazar"),
            ("/dashboard", "4-Role"),
            ("/admin", "Master Taxonomy & Directory Admin"),
        ):
            status, _, html, _ = server.dispatch_get(self.db_path, route)
            self.assertEqual(int(status), 200)
            self.assertIn(text, html.decode("utf-8"))

        status, gujarat_hubs, _ = self._get("/api/regions?section=pan_india&state=Gujarat")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(gujarat_hubs), 4)

        status, cats, _ = self._get("/api/categories?q=Chemical")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(cats), 1)

    def test_four_roles_subscription_gating_visits_and_bills(self) -> None:
        # 1. Seed a normal vendor + an industrial vendor as Super Admin
        _, admin_login, _ = self._post("/api/auth/login", {"email": "admin@bazarchalo.com", "password": "Admin@123"})
        admin_tok = admin_login["token"]

        _, cat_diwali, _ = self._get("/api/categories?q=Diwali")
        _, cat_chem, _ = self._get("/api/categories?q=Chemical")
        _, hub_ncr, _ = self._get("/api/regions?section=delhi_ncr")
        _, hub_guj, _ = self._get("/api/regions?section=pan_india&state=Gujarat")

        _, v_norm, _ = self._post("/api/vendors", {
            "name": "Shree Ganesh Lights Emporium",
            "category_id": cat_diwali[0]["id"],
            "region_id": hub_ncr[0]["id"],
            "phone": "9810001111",
            "address": "Shop 12, Bhagirath Palace",
            "verified": True,
        }, token=admin_tok)

        _, v_ind, _ = self._post("/api/vendors", {
            "name": "Ankleshwar Reactors Pvt Ltd",
            "category_id": cat_chem[0]["id"],
            "region_id": hub_guj[0]["id"],
            "phone": "9825002222",
            "address": "Plot 44, GIDC Ankleshwar",
            "verified": True,
        }, token=admin_tok)

        # 2. Register customer and check vendor contacts are MASKED prior to subscription
        st, cust_reg, _ = self._post("/api/auth/register", {
            "full_name": "Neha Gupta",
            "phone": "9876543210",
            "email": "neha@example.com",
            "password": "Pass@123",
            "role": "customer",
        })
        self.assertEqual(st, 201)
        cust_tok = cust_reg["token"]
        cust_id = cust_reg["user"]["id"]

        _, masked_list, _ = self._get("/api/vendors?public=1", token=cust_tok)
        self.assertTrue(all(not v["unlocked"] for v in masked_list))
        self.assertIn("subscription required", masked_list[0]["phone"])

        # 3. Normal subscription unlocks normal vendor, keeps industrial vendor locked
        st, _, _ = self._post("/api/subscriptions", {"plan_code": "normal", "amount_paid_inr": 999}, token=cust_tok)
        self.assertEqual(st, 201)

        _, after_normal, _ = self._get("/api/vendors?public=1", token=cust_tok)
        by_name = {v["name"]: v for v in after_normal}
        self.assertTrue(by_name["Shree Ganesh Lights Emporium"]["unlocked"])
        self.assertEqual(by_name["Shree Ganesh Lights Emporium"]["phone"], "9810001111")
        self.assertFalse(by_name["Ankleshwar Reactors Pvt Ltd"]["unlocked"])

        # 4. Industrial subscription unlocks industrial vendor too
        self._post("/api/subscriptions", {"plan_code": "industrial", "amount_paid_inr": 4999}, token=cust_tok)
        _, after_ind, _ = self._get("/api/vendors?public=1", token=cust_tok)
        by_name_2 = {v["name"]: v for v in after_ind}
        self.assertTrue(by_name_2["Ankleshwar Reactors Pvt Ltd"]["unlocked"])
        self.assertEqual(by_name_2["Ankleshwar Reactors Pvt Ltd"]["phone"], "9825002222")

        # 5. Customer requests Shopman + Commercial Vehicle with pickup/drop/time
        st, hire_req, _ = self._post("/api/requests", {
            "customer_name": "Neha Gupta",
            "customer_phone": "9876543210",
            "category_id": cat_chem[0]["id"],
            "region_id": hub_guj[0]["id"],
            "pickup_location": "Noida Sec 18 Metro",
            "drop_location": "Ankleshwar GIDC",
            "preferred_time": "2026-12-01 09:00",
            "vehicle_required": "commercial",
        }, token=cust_tok)
        self.assertEqual(st, 201)
        self.assertEqual(hire_req["vehicle_required"], "commercial")

        # 6. Super Admin assigns Shop Manager; Shop Manager sees ONLY assigned request & logs visit
        _, dash_admin, _ = self._get("/api/dashboard", token=admin_tok)
        mgr_id = dash_admin["shop_managers"][0]["id"]
        self._post("/api/admin/assign", {"request_id": hire_req["id"], "manager_user_id": mgr_id}, token=admin_tok)

        _, mgr_login, _ = self._post("/api/auth/login", {"email": "shopman@bazarchalo.com", "password": "Shopman@123"})
        mgr_tok = mgr_login["token"]
        _, mgr_dash, _ = self._get("/api/dashboard", token=mgr_tok)
        self.assertEqual(len(mgr_dash["assigned_requests"]), 1)

        st, visit, _ = self._post("/api/visits", {
            "request_id": hire_req["id"],
            "vendor_id": v_ind["id"],
            "started_at": "09:15 AM",
            "ended_at": "02:30 PM",
            "work_done": "Reviewed SS316 reactor quote and factory warranty",
            "customer_feedback": "Excellent negotiation support",
            "feedback_rating": 5,
        }, token=mgr_tok)
        self.assertEqual(st, 201)
        self._post("/api/admin/approve-visit", {"visit_id": visit["id"], "decision": "approved"}, token=admin_tok)

        # 7. Vendor adds product, photo gallery, activity log & uploads bill; Customer downloads bill
        st, ven_user, _ = self._post("/api/admin/create-user", {
            "full_name": "Ganesh Partner",
            "email": "ganesh@partner.in",
            "password": "Vendor@123",
            "role": "vendor",
            "vendor_id": v_norm["id"],
        }, token=admin_tok)
        self.assertEqual(st, 201)
        _, ven_login, _ = self._post("/api/auth/login", {"email": "ganesh@partner.in", "password": "Vendor@123"})
        ven_tok = ven_login["token"]

        self._post("/api/vendor/products", {"sku": "LED-01", "title": "Chandelier 24-Arm", "price_inr": 18500, "offer_badge": "10% OFF"}, token=ven_tok)
        self._post("/api/vendor/gallery", {
            "filename": "shop.png",
            "content_base64": base64.b64encode(b"fake-png-bytes").decode(),
            "caption": "Showroom Front",
        }, token=ven_tok)
        st, bill, _ = self._post("/api/bills", {
            "customer_user_id": cust_id,
            "bill_number": "INV-2026-88",
            "amount_inr": 18500,
            "filename": "invoice_88.txt",
            "content_base64": base64.b64encode(b"BazarChalo Verified Receipt INV-2026-88 INR 18500").decode(),
            "notes": "Paid at shop counter",
        }, token=ven_tok)
        self.assertEqual(st, 201)

        dl_status, _, dl_bytes, dl_hdrs = server.dispatch_get(self.db_path, f"/api/bills/{bill['id']}/download", token=cust_tok)
        self.assertEqual(int(dl_status), 200)
        self.assertIn(b"INV-2026-88", dl_bytes)
        self.assertIn("invoice_88.txt", dl_hdrs["Content-Disposition"])

        # Customer dashboard shows full login/search/hire/download audit trail
        _, cust_dash, _ = self._get("/api/dashboard", token=cust_tok)
        actions = {a["action_type"] for a in cust_dash["activity_logs"]}
        self.assertTrue({"register", "subscription", "hire", "bill_download"}.issubset(actions))

    def test_csv_authorized_ingestion(self) -> None:
        csv_file = Path(self.tmpdir.name) / "sample_vendors.csv"
        csv_file.write_text(
            "name,category_slug,hub_name,address,phone,buying_mode,price_tier,verified\n"
            "Kinari Craft Emporium,diwali-deepawali-shopping,Chandni Chowk & Kinari Bazar,Kinari Bazar Old Delhi,9810000002,both,mid,1\n",
            encoding="utf-8",
        )
        records = ingest_authorized.load_csv_records(csv_file, "trade_association")
        summary = ingest_authorized.ingest_records(self.db_path, records)
        self.assertEqual(summary, {"inserted": 1, "skipped": 0})

    def test_v2_username_otp_storefront_payment_lock_and_messaging(self) -> None:
        # 1. Static logo asset serves properly
        st, ctype, raw, _ = server.dispatch_get(self.db_path, "/assets/logo.jpg")
        self.assertEqual(int(st), 200)
        self.assertIn("image", ctype)
        self.assertGreater(len(raw), 1000)

        # 2. Unique username registration + login with username
        st, reg, _ = self._post("/api/auth/register", {
            "full_name": "Priya Verma",
            "username": "priya.v2026",
            "email": "priya@v2.in",
            "phone": "9811223344",
            "password": "Pass@123",
            "role": "customer",
        })
        self.assertEqual(st, 201)
        self.assertEqual(reg["user"]["username"], "priya.v2026")
        cust_tok = reg["token"]

        st, dup, _ = self._post("/api/auth/register", {
            "full_name": "Duplicate User",
            "username": "priya.v2026",
            "email": "other@v2.in",
            "password": "Pass@123",
            "role": "customer",
        })
        self.assertEqual(st, 400)

        st, uname_login, _ = self._post("/api/auth/login", {"email": "priya.v2026", "password": "Pass@123"})
        self.assertEqual(st, 200)
        self.assertEqual(uname_login["user"]["id"], reg["user"]["id"])

        # 3. Phone OTP send + verify marks account verified
        st, otp_sent, _ = self._post("/api/auth/send-otp", {"phone": "9811223344", "lang": "hi"}, token=cust_tok)
        self.assertEqual(st, 200)
        self.assertTrue(otp_sent["sent"])
        self.assertIn("preview_otp", otp_sent)
        st, otp_ok, _ = self._post("/api/auth/verify-otp", {"phone": "9811223344", "code": otp_sent["preview_otp"]}, token=cust_tok)
        self.assertEqual(st, 200)
        self.assertTrue(otp_ok["verified"])
        _, me, _ = self._get("/api/auth/me", token=cust_tok)
        self.assertEqual(me["user"]["phone_verified"], 1)

        # 4. Vendor Storefront + Mandatory Shopman Approval before Online Payment
        _, admin_login, _ = self._post("/api/auth/login", {"email": "admin@bazarchalo.com", "password": "Admin@123"})
        admin_tok = admin_login["token"]
        _, cat_lighting, _ = self._get("/api/categories?q=Light")
        _, hub_ncr, _ = self._get("/api/regions?section=delhi_ncr")
        _, v_resp, _ = self._post("/api/vendors", {
            "name": "Heritage Lehenga Emporium",
            "category_id": cat_lighting[0]["id"],
            "region_id": hub_ncr[0]["id"],
            "buying_mode": "retail",
            "phone": "9910099100",
        })
        _, ven_user, _ = self._post("/api/admin/create-user", {
            "full_name": "Emporium Owner",
            "email": "emp@vendor.in",
            "password": "Vendor@123",
            "role": "vendor",
            "vendor_id": v_resp["id"],
        }, token=admin_tok)
        _, ven_login, _ = self._post("/api/auth/login", {"email": "emp@vendor.in", "password": "Vendor@123"})
        _, sku, _ = self._post("/api/vendor/products", {
            "title": "Zardosi Crimson Lehenga",
            "price_inr": 100000,
            "sale_price_inr": 82000,
            "offer_badge": "18% OFF",
        }, token=ven_login["token"])

        st, sf, _ = self._get(f"/api/storefront?vendor_id={v_resp['id']}", token=cust_tok)
        self.assertEqual(st, 200)
        self.assertFalse(sf["vendor"]["unlocked"])
        self.assertGreaterEqual(len(sf["products"]), 1)

        # Customer creates order -> starts strictly locked ('pending_shopman_approval')
        st, order, _ = self._post("/api/orders", {
            "vendor_id": v_resp["id"],
            "items": [{"product_id": sku["id"], "qty": 1}],
        }, token=cust_tok)
        self.assertEqual(st, 201)
        self.assertEqual(order["payment_gate"], "pending_shopman_approval")
        self.assertEqual(order["total_net_inr"], 82000)

        # Direct payment by customer MUST fail (403) before Shopman approval
        st, blocked, _ = self._post("/api/orders/pay", {"order_id": order["id"]}, token=cust_tok)
        self.assertEqual(st, 403)

        # Shop Manager approves & unlocks payment; then customer pays successfully
        _, mgr_login, _ = self._post("/api/auth/login", {"email": "shopman@bazarchalo.com", "password": "Shopman@123"})
        st, unlocked, _ = self._post("/api/orders/approve-payment", {"order_id": order["id"], "notes": "Cloth checked"}, token=mgr_login["token"])
        self.assertEqual(st, 200)
        self.assertEqual(unlocked["payment_gate"], "shopman_approved")

        st, paid, _ = self._post("/api/orders/pay", {"order_id": order["id"]}, token=cust_tok)
        self.assertEqual(st, 200)
        self.assertEqual(paid["payment_gate"], "paid")

        # 5. Super Admin Messaging Settings & Templates
        st, msg_data, _ = self._get("/api/admin/messaging", token=admin_tok)
        self.assertEqual(st, 200)
        self.assertGreaterEqual(len(msg_data["templates"]), 7)
        st, saved_set, _ = self._post("/api/admin/messaging/settings", {
            "sms_provider": "msg91",
            "sms_api_key": "secret-msg91-key-1234",
            "whatsapp_provider": "meta_cloud",
        }, token=admin_tok)
        self.assertEqual(st, 200)
        self.assertTrue(saved_set["has_sms_api_key"])
        self.assertTrue(saved_set["sms_api_key"].startswith("••••"))


if __name__ == "__main__":
    unittest.main()
