-- Shopping Concierge (BazarChalo) Platform: Full SQLite Schema
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS pillars (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  slug TEXT NOT NULL UNIQUE,
  name_en TEXT NOT NULL,
  name_hi TEXT NOT NULL,
  description TEXT NOT NULL DEFAULT '',
  default_geo_scope TEXT NOT NULL CHECK (default_geo_scope IN ('delhi_ncr', 'pan_india', 'international', 'hybrid')),
  sort_order INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS categories (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  pillar_id INTEGER NOT NULL REFERENCES pillars(id) ON DELETE CASCADE,
  slug TEXT NOT NULL UNIQUE,
  name_en TEXT NOT NULL,
  name_hi TEXT NOT NULL,
  geo_scope TEXT NOT NULL DEFAULT 'delhi_ncr' CHECK (geo_scope IN ('delhi_ncr', 'pan_india', 'international', 'hybrid')),
  buying_modes TEXT NOT NULL DEFAULT 'both' CHECK (buying_modes IN ('retail', 'bulk', 'both', 'closure')),
  keywords TEXT NOT NULL DEFAULT '',
  sort_order INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS sub_categories (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  category_id INTEGER NOT NULL REFERENCES categories(id) ON DELETE CASCADE,
  slug TEXT NOT NULL UNIQUE,
  name_en TEXT NOT NULL,
  name_hi TEXT NOT NULL,
  sample_items_json TEXT NOT NULL DEFAULT '[]',
  typical_budget_tier TEXT NOT NULL DEFAULT 'mid' CHECK (typical_budget_tier IN ('budget', 'mid', 'premium', 'luxury', 'commercial')),
  sort_order INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS regions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  section TEXT NOT NULL CHECK (section IN ('delhi_ncr', 'pan_india', 'international')),
  country TEXT NOT NULL DEFAULT 'India',
  state TEXT NOT NULL,
  city TEXT NOT NULL,
  zone_or_area TEXT NOT NULL DEFAULT '',
  hub_name TEXT NOT NULL,
  hub_type TEXT NOT NULL CHECK (hub_type IN (
    'retail_market', 'wholesale_market', 'luxury_district', 'industrial_cluster', 'commercial_hub', 'global_sourcing_hub'
  )),
  specialty TEXT NOT NULL DEFAULT '',
  closed_day TEXT NOT NULL DEFAULT '',
  is_highlighted INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  UNIQUE (section, state, city, hub_name)
);

CREATE TABLE IF NOT EXISTS vendors (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL,
  category_id INTEGER NOT NULL REFERENCES categories(id) ON DELETE RESTRICT,
  sub_category_id INTEGER REFERENCES sub_categories(id) ON DELETE SET NULL,
  region_id INTEGER NOT NULL REFERENCES regions(id) ON DELETE RESTRICT,
  address TEXT NOT NULL DEFAULT '',
  phone TEXT NOT NULL DEFAULT '',
  whatsapp TEXT NOT NULL DEFAULT '',
  email TEXT NOT NULL DEFAULT '',
  website TEXT NOT NULL DEFAULT '',
  gstin TEXT NOT NULL DEFAULT '',
  buying_mode TEXT NOT NULL DEFAULT 'both' CHECK (buying_mode IN ('retail', 'bulk', 'both')),
  price_tier TEXT NOT NULL DEFAULT 'mid' CHECK (price_tier IN ('budget', 'mid', 'premium', 'luxury')),
  negotiation_possible INTEGER NOT NULL DEFAULT 1,
  source TEXT NOT NULL DEFAULT 'manual' CHECK (source IN ('manual', 'google_places', 'mappls', 'osm_overpass', 'trade_association', 'msme_udyam')),
  external_place_id TEXT NOT NULL DEFAULT '',
  verified INTEGER NOT NULL DEFAULT 0,
  notes TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS experts (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  full_name TEXT NOT NULL,
  phone TEXT NOT NULL DEFAULT '',
  pillar_id INTEGER REFERENCES pillars(id) ON DELETE SET NULL,
  category_id INTEGER REFERENCES categories(id) ON DELETE SET NULL,
  region_id INTEGER REFERENCES regions(id) ON DELETE SET NULL,
  service_scope TEXT NOT NULL DEFAULT 'delhi_ncr' CHECK (service_scope IN ('delhi_ncr', 'pan_india', 'international')),
  modes_json TEXT NOT NULL DEFAULT '["in_person_guide"]',
  languages TEXT NOT NULL DEFAULT 'Hindi, English',
  experience_years INTEGER NOT NULL DEFAULT 1,
  fee_model TEXT NOT NULL DEFAULT 'session',
  active INTEGER NOT NULL DEFAULT 1,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  email TEXT NOT NULL UNIQUE,
  phone TEXT NOT NULL DEFAULT '',
  full_name TEXT NOT NULL,
  password_hash TEXT NOT NULL,
  role TEXT NOT NULL CHECK (role IN ('super_admin', 'shop_manager', 'vendor', 'customer')),
  vendor_id INTEGER REFERENCES vendors(id) ON DELETE SET NULL,
  is_active INTEGER NOT NULL DEFAULT 1,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS sessions (
  token TEXT PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  created_at TEXT NOT NULL DEFAULT (datetime('now')),
  expires_at TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS subscription_plans (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  plan_code TEXT NOT NULL UNIQUE CHECK (plan_code IN ('normal', 'industrial')),
  title_en TEXT NOT NULL,
  title_hi TEXT NOT NULL,
  min_amount_inr INTEGER NOT NULL,
  duration_days INTEGER NOT NULL DEFAULT 30,
  description TEXT NOT NULL DEFAULT '',
  updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS subscriptions (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  plan_code TEXT NOT NULL CHECK (plan_code IN ('normal', 'industrial')),
  amount_paid_inr INTEGER NOT NULL,
  payment_status TEXT NOT NULL DEFAULT 'paid' CHECK (payment_status IN ('pending', 'paid', 'expired')),
  payment_ref TEXT NOT NULL DEFAULT '',
  valid_until TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS concierge_requests (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  customer_user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
  customer_name TEXT NOT NULL,
  customer_phone TEXT NOT NULL,
  occasion_notes TEXT NOT NULL DEFAULT '',
  pillar_id INTEGER REFERENCES pillars(id) ON DELETE SET NULL,
  category_id INTEGER REFERENCES categories(id) ON DELETE SET NULL,
  region_id INTEGER REFERENCES regions(id) ON DELETE SET NULL,
  buying_mode TEXT NOT NULL DEFAULT 'retail' CHECK (buying_mode IN ('retail', 'bulk', 'both')),
  service_mode TEXT NOT NULL DEFAULT 'in_person_guide' CHECK (service_mode IN ('in_person_guide', 'video_shopping', 'bulk_procurement', 'factory_consultant')),
  budget_inr INTEGER,
  pickup_location TEXT NOT NULL DEFAULT '',
  drop_location TEXT NOT NULL DEFAULT '',
  preferred_time TEXT NOT NULL DEFAULT '',
  has_own_vehicle INTEGER NOT NULL DEFAULT 0,
  vehicle_required TEXT NOT NULL DEFAULT 'normal' CHECK (vehicle_required IN ('none', 'normal', 'commercial')),
  assigned_expert_id INTEGER REFERENCES experts(id) ON DELETE SET NULL,
  assigned_manager_user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
  status TEXT NOT NULL DEFAULT 'new' CHECK (status IN ('new', 'assigned', 'in_progress', 'completed', 'cancelled')),
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS shopman_visits (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  request_id INTEGER NOT NULL REFERENCES concierge_requests(id) ON DELETE CASCADE,
  manager_user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  customer_user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
  vendor_id INTEGER REFERENCES vendors(id) ON DELETE SET NULL,
  visit_date TEXT NOT NULL DEFAULT '',
  started_at TEXT NOT NULL DEFAULT '',
  ended_at TEXT NOT NULL DEFAULT '',
  pickup_point TEXT NOT NULL DEFAULT '',
  drop_point TEXT NOT NULL DEFAULT '',
  vehicle_used TEXT NOT NULL DEFAULT 'normal' CHECK (vehicle_used IN ('none', 'normal', 'commercial')),
  work_done TEXT NOT NULL DEFAULT '',
  guidance_given TEXT NOT NULL DEFAULT '',
  customer_feedback TEXT NOT NULL DEFAULT '',
  feedback_rating INTEGER,
  manager_approval TEXT NOT NULL DEFAULT 'pending' CHECK (manager_approval IN ('pending', 'approved', 'needs_review')),
  approved_by_user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS vendor_products (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  vendor_id INTEGER NOT NULL REFERENCES vendors(id) ON DELETE CASCADE,
  category_id INTEGER REFERENCES categories(id) ON DELETE SET NULL,
  sku TEXT NOT NULL,
  title TEXT NOT NULL,
  price_inr REAL NOT NULL DEFAULT 0,
  unit TEXT NOT NULL DEFAULT 'piece',
  offer_badge TEXT NOT NULL DEFAULT '',
  is_new_arrival INTEGER NOT NULL DEFAULT 0,
  in_stock INTEGER NOT NULL DEFAULT 1,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS vendor_gallery (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  vendor_id INTEGER NOT NULL REFERENCES vendors(id) ON DELETE CASCADE,
  file_path TEXT NOT NULL,
  caption TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS vendor_activity_logs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  vendor_id INTEGER NOT NULL REFERENCES vendors(id) ON DELETE CASCADE,
  update_type TEXT NOT NULL DEFAULT 'catalog_update',
  message TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS bills_receipts (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  request_id INTEGER REFERENCES concierge_requests(id) ON DELETE SET NULL,
  customer_user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
  vendor_id INTEGER REFERENCES vendors(id) ON DELETE SET NULL,
  uploaded_by_user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  bill_number TEXT NOT NULL DEFAULT '',
  amount_inr REAL NOT NULL DEFAULT 0,
  original_filename TEXT NOT NULL,
  mime_type TEXT NOT NULL DEFAULT 'application/octet-stream',
  stored_filename TEXT NOT NULL,
  notes TEXT NOT NULL DEFAULT '',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS user_activity_logs (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  action_type TEXT NOT NULL,
  summary TEXT NOT NULL DEFAULT '',
  meta_json TEXT NOT NULL DEFAULT '{}',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_categories_pillar ON categories(pillar_id);
CREATE INDEX IF NOT EXISTS idx_categories_geo ON categories(geo_scope);
CREATE INDEX IF NOT EXISTS idx_sub_categories_category ON sub_categories(category_id);
CREATE INDEX IF NOT EXISTS idx_regions_section_state ON regions(section, state, city);
CREATE INDEX IF NOT EXISTS idx_vendors_cat_region ON vendors(category_id, region_id);
CREATE INDEX IF NOT EXISTS idx_users_role ON users(role);
CREATE INDEX IF NOT EXISTS idx_subscriptions_user ON subscriptions(user_id, payment_status);
CREATE INDEX IF NOT EXISTS idx_visits_manager ON shopman_visits(manager_user_id);
CREATE INDEX IF NOT EXISTS idx_bills_customer ON bills_receipts(customer_user_id);
CREATE INDEX IF NOT EXISTS idx_activity_user ON user_activity_logs(user_id, created_at);
