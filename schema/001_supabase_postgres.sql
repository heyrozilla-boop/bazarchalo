-- Shopping Concierge (BazarChalo) Platform: Supabase / PostgreSQL Full Schema
-- Supports 4 Roles (Super Admin, Shop Manager, Vendor, Customer), Subscriptions, Vehicles, Bills Vault, and Audit Logs

create extension if not exists pgcrypto;

create table if not exists public.pillars (
  id uuid primary key default gen_random_uuid(),
  slug text not null unique,
  name_en text not null,
  name_hi text not null,
  description text not null default '',
  default_geo_scope text not null check (default_geo_scope in ('delhi_ncr', 'pan_india', 'international', 'hybrid')),
  sort_order integer not null default 0,
  created_at timestamptz not null default now()
);

create table if not exists public.categories (
  id uuid primary key default gen_random_uuid(),
  pillar_id uuid not null references public.pillars(id) on delete cascade,
  slug text not null unique,
  name_en text not null,
  name_hi text not null,
  geo_scope text not null default 'delhi_ncr' check (geo_scope in ('delhi_ncr', 'pan_india', 'international', 'hybrid')),
  buying_modes text not null default 'both' check (buying_modes in ('retail', 'bulk', 'both', 'closure')),
  keywords text not null default '',
  sort_order integer not null default 0,
  created_at timestamptz not null default now()
);

create table if not exists public.sub_categories (
  id uuid primary key default gen_random_uuid(),
  category_id uuid not null references public.categories(id) on delete cascade,
  slug text not null unique,
  name_en text not null,
  name_hi text not null,
  sample_items jsonb not null default '[]'::jsonb,
  typical_budget_tier text not null default 'mid' check (typical_budget_tier in ('budget', 'mid', 'premium', 'luxury', 'commercial')),
  sort_order integer not null default 0,
  created_at timestamptz not null default now()
);

create table if not exists public.regions (
  id uuid primary key default gen_random_uuid(),
  section text not null check (section in ('delhi_ncr', 'pan_india', 'international')),
  country text not null default 'India',
  state text not null,
  city text not null,
  zone_or_area text not null default '',
  hub_name text not null,
  hub_type text not null check (hub_type in (
    'retail_market', 'wholesale_market', 'luxury_district', 'industrial_cluster', 'commercial_hub', 'global_sourcing_hub'
  )),
  specialty text not null default '',
  closed_day text not null default '',
  is_highlighted boolean not null default false,
  created_at timestamptz not null default now(),
  unique (section, state, city, hub_name)
);

create table if not exists public.vendors (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  category_id uuid not null references public.categories(id) on delete restrict,
  sub_category_id uuid references public.sub_categories(id) on delete set null,
  region_id uuid not null references public.regions(id) on delete restrict,
  address text not null default '',
  phone text not null default '',
  whatsapp text not null default '',
  email text not null default '',
  website text not null default '',
  gstin text not null default '',
  buying_mode text not null default 'both' check (buying_mode in ('retail', 'bulk', 'both')),
  price_tier text not null default 'mid' check (price_tier in ('budget', 'mid', 'premium', 'luxury')),
  negotiation_possible boolean not null default true,
  source text not null default 'manual' check (source in ('manual', 'google_places', 'mappls', 'osm_overpass', 'trade_association', 'msme_udyam')),
  external_place_id text not null default '',
  verified boolean not null default false,
  notes text not null default '',
  created_at timestamptz not null default now()
);

create table if not exists public.experts (
  id uuid primary key default gen_random_uuid(),
  full_name text not null,
  phone text not null default '',
  pillar_id uuid references public.pillars(id) on delete set null,
  category_id uuid references public.categories(id) on delete set null,
  region_id uuid references public.regions(id) on delete set null,
  service_scope text not null default 'delhi_ncr' check (service_scope in ('delhi_ncr', 'pan_india', 'international')),
  modes jsonb not null default '["in_person_guide"]'::jsonb,
  languages text not null default 'Hindi, English',
  experience_years integer not null default 1,
  fee_model text not null default 'session',
  active boolean not null default true,
  created_at timestamptz not null default now()
);

create table if not exists public.users (
  id uuid primary key default gen_random_uuid(),
  email text not null unique,
  phone text not null default '',
  full_name text not null,
  password_hash text not null,
  role text not null check (role in ('super_admin', 'shop_manager', 'vendor', 'customer')),
  vendor_id uuid references public.vendors(id) on delete set null,
  is_active boolean not null default true,
  created_at timestamptz not null default now()
);

create table if not exists public.subscription_plans (
  id uuid primary key default gen_random_uuid(),
  plan_code text not null unique check (plan_code in ('normal', 'industrial')),
  title_en text not null,
  title_hi text not null,
  min_amount_inr integer not null,
  duration_days integer not null default 30,
  description text not null default '',
  updated_at timestamptz not null default now()
);

create table if not exists public.subscriptions (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references public.users(id) on delete cascade,
  plan_code text not null check (plan_code in ('normal', 'industrial')),
  amount_paid_inr integer not null,
  payment_status text not null default 'paid' check (payment_status in ('pending', 'paid', 'expired')),
  payment_ref text not null default '',
  valid_until timestamptz not null,
  created_at timestamptz not null default now()
);

create table if not exists public.concierge_requests (
  id uuid primary key default gen_random_uuid(),
  customer_user_id uuid references public.users(id) on delete set null,
  customer_name text not null,
  customer_phone text not null,
  occasion_notes text not null default '',
  pillar_id uuid references public.pillars(id) on delete set null,
  category_id uuid references public.categories(id) on delete set null,
  region_id uuid references public.regions(id) on delete set null,
  buying_mode text not null default 'retail' check (buying_mode in ('retail', 'bulk', 'both')),
  service_mode text not null default 'in_person_guide' check (service_mode in ('in_person_guide', 'video_shopping', 'bulk_procurement', 'factory_consultant')),
  budget_inr bigint,
  pickup_location text not null default '',
  drop_location text not null default '',
  preferred_time text not null default '',
  has_own_vehicle boolean not null default false,
  vehicle_required text not null default 'normal' check (vehicle_required in ('none', 'normal', 'commercial')),
  assigned_expert_id uuid references public.experts(id) on delete set null,
  assigned_manager_user_id uuid references public.users(id) on delete set null,
  status text not null default 'new' check (status in ('new', 'assigned', 'in_progress', 'completed', 'cancelled')),
  created_at timestamptz not null default now()
);

create table if not exists public.shopman_visits (
  id uuid primary key default gen_random_uuid(),
  request_id uuid not null references public.concierge_requests(id) on delete cascade,
  manager_user_id uuid not null references public.users(id) on delete cascade,
  customer_user_id uuid references public.users(id) on delete set null,
  vendor_id uuid references public.vendors(id) on delete set null,
  visit_date text not null default '',
  started_at text not null default '',
  ended_at text not null default '',
  pickup_point text not null default '',
  drop_point text not null default '',
  vehicle_used text not null default 'normal' check (vehicle_used in ('none', 'normal', 'commercial')),
  work_done text not null default '',
  guidance_given text not null default '',
  customer_feedback text not null default '',
  feedback_rating integer,
  manager_approval text not null default 'pending' check (manager_approval in ('pending', 'approved', 'needs_review')),
  approved_by_user_id uuid references public.users(id) on delete set null,
  created_at timestamptz not null default now()
);

create table if not exists public.vendor_products (
  id uuid primary key default gen_random_uuid(),
  vendor_id uuid not null references public.vendors(id) on delete cascade,
  category_id uuid references public.categories(id) on delete set null,
  sku text not null,
  title text not null,
  price_inr numeric(12,2) not null default 0,
  unit text not null default 'piece',
  offer_badge text not null default '',
  is_new_arrival boolean not null default false,
  in_stock boolean not null default true,
  created_at timestamptz not null default now()
);

create table if not exists public.vendor_gallery (
  id uuid primary key default gen_random_uuid(),
  vendor_id uuid not null references public.vendors(id) on delete cascade,
  file_path text not null,
  caption text not null default '',
  created_at timestamptz not null default now()
);

create table if not exists public.vendor_activity_logs (
  id uuid primary key default gen_random_uuid(),
  vendor_id uuid not null references public.vendors(id) on delete cascade,
  update_type text not null default 'catalog_update',
  message text not null,
  created_at timestamptz not null default now()
);

create table if not exists public.bills_receipts (
  id uuid primary key default gen_random_uuid(),
  request_id uuid references public.concierge_requests(id) on delete set null,
  customer_user_id uuid references public.users(id) on delete set null,
  vendor_id uuid references public.vendors(id) on delete set null,
  uploaded_by_user_id uuid not null references public.users(id) on delete cascade,
  bill_number text not null default '',
  amount_inr numeric(12,2) not null default 0,
  original_filename text not null,
  mime_type text not null default 'application/octet-stream',
  stored_filename text not null,
  notes text not null default '',
  created_at timestamptz not null default now()
);

create table if not exists public.user_activity_logs (
  id uuid primary key default gen_random_uuid(),
  user_id uuid not null references public.users(id) on delete cascade,
  action_type text not null,
  summary text not null default '',
  meta jsonb not null default '{}'::jsonb,
  created_at timestamptz not null default now()
);
