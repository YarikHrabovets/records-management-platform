CREATE EXTENSION IF NOT EXISTS "pgcrypto";

INSERT INTO brands (id, name) VALUES
    (gen_random_uuid(), 'Apple'),
    (gen_random_uuid(), 'Samsung'),
    (gen_random_uuid(), 'Nike'),
    (gen_random_uuid(), 'Adidas'),
    (gen_random_uuid(), 'Sony'),
    (gen_random_uuid(), 'Dell'),
    (gen_random_uuid(), 'HP'),
    (gen_random_uuid(), 'Lenovo'),
    (gen_random_uuid(), 'Logitech'),
    (gen_random_uuid(), 'Xiaomi')
ON CONFLICT (name) DO NOTHING;

INSERT INTO vendors (id, name) VALUES
    (gen_random_uuid(), 'Global Supplies Ltd'),
    (gen_random_uuid(), 'Tech Distribution Ireland'),
    (gen_random_uuid(), 'Retail Partners Group'),
    (gen_random_uuid(), 'Prime Wholesale Co'),
    (gen_random_uuid(), 'Urban Trade Partners'),
    (gen_random_uuid(), 'Digital Supply Hub'),
    (gen_random_uuid(), 'Northline Distributors'),
    (gen_random_uuid(), 'EuroStock Logistics'),
    (gen_random_uuid(), 'Smart Retail Supply'),
    (gen_random_uuid(), 'Commerce Bridge Ltd')
ON CONFLICT (name) DO NOTHING;

INSERT INTO product_families (id, name) VALUES
    (gen_random_uuid(), 'Electronics'),
    (gen_random_uuid(), 'Footwear'),
    (gen_random_uuid(), 'Accessories'),
    (gen_random_uuid(), 'Computers'),
    (gen_random_uuid(), 'Mobile Devices'),
    (gen_random_uuid(), 'Audio Equipment'),
    (gen_random_uuid(), 'Gaming'),
    (gen_random_uuid(), 'Office Equipment'),
    (gen_random_uuid(), 'Wearables'),
    (gen_random_uuid(), 'Home Appliances')
ON CONFLICT (name) DO NOTHING;