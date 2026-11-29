-- BazarChalo V2 Schema Extensions: Username, Phone OTP, Messaging Templates, Shopman-Approved Vendor Orders

CREATE TABLE IF NOT EXISTS otp_codes (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  phone TEXT NOT NULL,
  code TEXT NOT NULL,
  purpose TEXT NOT NULL DEFAULT 'verify_phone',
  expires_at TEXT NOT NULL,
  verified_at TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE INDEX IF NOT EXISTS idx_otp_phone ON otp_codes(phone, id);

CREATE TABLE IF NOT EXISTS messaging_settings (
  id INTEGER PRIMARY KEY CHECK (id = 1),
  sms_provider TEXT NOT NULL DEFAULT 'none',
  sms_api_key TEXT NOT NULL DEFAULT '',
  sms_sender_id TEXT NOT NULL DEFAULT 'BZCHLO',
  dlt_entity_id TEXT NOT NULL DEFAULT '',
  whatsapp_provider TEXT NOT NULL DEFAULT 'none',
  whatsapp_api_token TEXT NOT NULL DEFAULT '',
  whatsapp_phone_number_id TEXT NOT NULL DEFAULT '',
  email_provider TEXT NOT NULL DEFAULT 'none',
  email_api_key TEXT NOT NULL DEFAULT '',
  from_email TEXT NOT NULL DEFAULT 'concierge@bazarchalo.com',
  updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS message_templates (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  template_key TEXT NOT NULL UNIQUE,
  channel TEXT NOT NULL CHECK (channel IN ('sms', 'whatsapp', 'email', 'all')),
  title_en TEXT NOT NULL,
  title_hi TEXT NOT NULL,
  subject_en TEXT NOT NULL DEFAULT '',
  subject_hi TEXT NOT NULL DEFAULT '',
  body_en TEXT NOT NULL,
  body_hi TEXT NOT NULL,
  is_active INTEGER NOT NULL DEFAULT 1,
  updated_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS notification_outbox (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  template_key TEXT NOT NULL,
  channel TEXT NOT NULL,
  recipient TEXT NOT NULL,
  lang TEXT NOT NULL DEFAULT 'en',
  subject TEXT NOT NULL DEFAULT '',
  rendered_body TEXT NOT NULL,
  delivery_status TEXT NOT NULL DEFAULT 'queued_preview',
  provider_used TEXT NOT NULL DEFAULT 'none',
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS customer_orders (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  customer_user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  vendor_id INTEGER NOT NULL REFERENCES vendors(id) ON DELETE CASCADE,
  request_id INTEGER REFERENCES concierge_requests(id) ON DELETE SET NULL,
  assigned_manager_user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
  total_mrp_inr INTEGER NOT NULL DEFAULT 0,
  total_net_inr INTEGER NOT NULL DEFAULT 0,
  discount_inr INTEGER NOT NULL DEFAULT 0,
  payment_gate TEXT NOT NULL DEFAULT 'pending_shopman_approval' CHECK (
    payment_gate IN ('pending_shopman_approval', 'shopman_approved', 'paid', 'cancelled')
  ),
  shopman_notes TEXT NOT NULL DEFAULT '',
  approved_at TEXT,
  paid_at TEXT,
  created_at TEXT NOT NULL DEFAULT (datetime('now'))
);

CREATE TABLE IF NOT EXISTS customer_order_items (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  order_id INTEGER NOT NULL REFERENCES customer_orders(id) ON DELETE CASCADE,
  product_id INTEGER REFERENCES vendor_products(id) ON DELETE SET NULL,
  product_title TEXT NOT NULL,
  qty INTEGER NOT NULL DEFAULT 1,
  unit_price_inr INTEGER NOT NULL DEFAULT 0,
  discount_pct INTEGER NOT NULL DEFAULT 0,
  line_total_inr INTEGER NOT NULL DEFAULT 0
);
