-- BazarChalo V2 Supabase PostgreSQL Migration
ALTER TABLE users ADD COLUMN IF NOT EXISTS username TEXT UNIQUE;
ALTER TABLE users ADD COLUMN IF NOT EXISTS phone_verified BOOLEAN NOT NULL DEFAULT FALSE;

ALTER TABLE concierge_requests ADD COLUMN IF NOT EXISTS group_size INTEGER NOT NULL DEFAULT 2;
ALTER TABLE concierge_requests ADD COLUMN IF NOT EXISTS include_unlisted_shops BOOLEAN NOT NULL DEFAULT TRUE;
ALTER TABLE concierge_requests ADD COLUMN IF NOT EXISTS estimated_cost_inr INTEGER NOT NULL DEFAULT 1500;

CREATE TABLE IF NOT EXISTS otp_codes (
  id BIGSERIAL PRIMARY KEY,
  phone TEXT NOT NULL,
  code TEXT NOT NULL,
  purpose TEXT NOT NULL DEFAULT 'verify_phone',
  expires_at TIMESTAMPTZ NOT NULL,
  verified_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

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
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS message_templates (
  id BIGSERIAL PRIMARY KEY,
  template_key TEXT NOT NULL UNIQUE,
  channel TEXT NOT NULL CHECK (channel IN ('sms', 'whatsapp', 'email', 'all')),
  title_en TEXT NOT NULL,
  title_hi TEXT NOT NULL,
  subject_en TEXT NOT NULL DEFAULT '',
  subject_hi TEXT NOT NULL DEFAULT '',
  body_en TEXT NOT NULL,
  body_hi TEXT NOT NULL,
  is_active BOOLEAN NOT NULL DEFAULT TRUE,
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS customer_orders (
  id BIGSERIAL PRIMARY KEY,
  customer_user_id BIGINT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  vendor_id BIGINT NOT NULL REFERENCES vendors(id) ON DELETE CASCADE,
  request_id BIGINT REFERENCES concierge_requests(id) ON DELETE SET NULL,
  assigned_manager_user_id BIGINT REFERENCES users(id) ON DELETE SET NULL,
  total_mrp_inr INTEGER NOT NULL DEFAULT 0,
  total_net_inr INTEGER NOT NULL DEFAULT 0,
  discount_inr INTEGER NOT NULL DEFAULT 0,
  payment_gate TEXT NOT NULL DEFAULT 'pending_shopman_approval' CHECK (
    payment_gate IN ('pending_shopman_approval', 'shopman_approved', 'paid', 'cancelled')
  ),
  shopman_notes TEXT NOT NULL DEFAULT '',
  approved_at TIMESTAMPTZ,
  paid_at TIMESTAMPTZ,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS customer_order_items (
  id BIGSERIAL PRIMARY KEY,
  order_id BIGINT NOT NULL REFERENCES customer_orders(id) ON DELETE CASCADE,
  product_id BIGINT REFERENCES vendor_products(id) ON DELETE SET NULL,
  product_title TEXT NOT NULL,
  qty INTEGER NOT NULL DEFAULT 1,
  unit_price_inr INTEGER NOT NULL DEFAULT 0,
  discount_pct INTEGER NOT NULL DEFAULT 0,
  line_total_inr INTEGER NOT NULL DEFAULT 0
);
