# Shopping Concierge — Master Taxonomy, Regional Hub & Directory Backend

A structured, bilingual (`en` + `hi`) Personal Shopping & Industrial Procurement Concierge backend covering:

- **158 Categories** and **600+ Sub-Categories** organized under **5 Core Pillars**:
  1. `general_festivals` — General, Home, Festivals & Daily Occasions
  2. `marriage_lifecycle` — Marriage & Complete Life-Cycle Rituals (Birth through Antim Sanskar)
  3. `events_gatherings` — Events, Puja Pandals, Catering & Gatherings
  4. `luxury_bespoke` — Luxury, Couture & Bespoke Lifestyle
  5. `industrial_setup` — Industrial, Commercial & Factory Setup (Pan-India)
- **3 Highlighted Geographic Sections**:
  - `delhi_ncr`: Delhi zones + Noida + Gurugram + Faridabad + Ghaziabad retail/wholesale/industrial markets
  - `pan_india`: State-wise industrial clusters and specialized sourcing cities (Gujarat, Karnataka, Maharashtra, Tamil Nadu, Punjab, UP, Telangana, etc.)
  - `international`: Highlighted global shopping & sourcing hubs (Dubai, Bangkok, Guangzhou/Yiwu, Milan, London, Munich)

## Quick Start (Zero Dependencies — Python 3.9+ & SQLite)

1. Generate the master taxonomy & regions catalog and seed the local SQLite database (`data/concierge.db`):
   ```bash
   python3 scripts/generate_master_data.py
   python3 backend/db.py --seed
   ```
2. Start the backend REST API & Admin Console (where you can browse, filter, and add new Categories, Sub-Categories, Regions, Vendors, and Experts):
   ```bash
   python3 backend/server.py --port 8787
   ```
   Open `http://127.0.0.1:8787/` in a browser.
3. Run the automated verification suite:
   ```bash
   python3 -m unittest discover -s tests -v
   ```

## Authorized Vendor Data Ingestion

Use `scripts/ingest_authorized.py` to populate `vendors` cleanly without unauthorized scraping:
- Import CSV lists from Trade Associations, MSME/Udyam directories, or your field team (`--mode csv`).
- Query official **Google Places API (New)** using your `GOOGLE_PLACES_API_KEY` (`--mode google_places`).
- Query official **Mappls (MapmyIndia) API** using your `MAPPLS_ACCESS_TOKEN` (`--mode mappls`).

## Deploying to Supabase / PostgreSQL

Apply `schema/001_supabase_postgres.sql` to your Supabase project (`supabase db push` or SQL Editor), then export JSON from `data/master_taxonomy.json` and `data/regions_and_hubs.json` into Postgres.
