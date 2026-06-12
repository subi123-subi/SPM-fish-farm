-- =========================================================
-- AURAMARINE COMPREHENSIVE RELATIONAL DATABASE SCHEMA
-- =========================================================

CREATE DATABASE IF NOT EXISTS auramarine_db;
USE auramarine_db;

-- 1. Structural Schema for Premium Marine Assets
CREATE TABLE IF NOT EXISTS products (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    scientific_name VARCHAR(255) NOT NULL,
    category VARCHAR(100) NOT NULL,
    price DECIMAL(10, 2) NOT NULL,
    image_url VARCHAR(500) NOT NULL
);

-- 2. Structural Schema for Authenticated User Nodes
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    fullname VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    is_verified TINYINT(1) DEFAULT 0
);

-- =========================================================
-- LIVE CORE REPOSITORY METRICS (ALL 20 SPECIMENS)
-- =========================================================
TRUNCATE TABLE products;

-- Category 1: Exotic Reef
INSERT INTO products (name, scientific_name, category, price, image_url) VALUES 
('Solar Flare Clownfish', 'Amphiprion ocellaris', 'exotic_reef', 9500.00, 'https://images.unsplash.com/photo-1544551763-46a013bb70d5?q=80&w=600'),
('Neon Aurora Tang', 'Paracanthurus hepatus', 'exotic_reef', 12000.00, 'https://images.unsplash.com/photo-1522069169874-c58ec4b76be5?q=80&w=600'),
('Flame Angelfish', 'Centropyge loricula', 'exotic_reef', 14500.00, 'https://images.unsplash.com/photo-1546026423-cc4642628d2b?q=80&w=600'),
('Copperband Butterfly', 'Chelmon rostratus', 'exotic_reef', 11000.00, 'https://images.unsplash.com/photo-1572111504021-40afd33115da?q=80&w=600'),
('Royal Gramma Basslet', 'Gramma loreto', 'exotic_reef', 7800.00, 'https://images.unsplash.com/photo-1534447677768-be436bb09401?q=80&w=600');

-- Category 2: Rare Luxury
INSERT INTO products (name, scientific_name, category, price, image_url) VALUES 
('Midnight Dragonet', 'Synchiropus splendidus', 'rare_luxury', 18500.00, 'https://images.unsplash.com/photo-1524704654690-b56c05c78a02?q=80&w=600'),
('Platinum Ghost Stingray', 'Taeniura lymma var', 'rare_luxury', 85000.00, 'https://images.unsplash.com/photo-1560275669-46c5a88d6a4c?q=80&w=600'),
('Achilles Surge Tang', 'Acanthurus achilles', 'rare_luxury', 29000.00, 'https://images.unsplash.com/photo-1501386761578-eac5c94b800a?q=80&w=600'),
('Gem Tang', 'Zebrasoma gemmatum', 'rare_luxury', 95000.00, 'https://images.unsplash.com/photo-1614094411181-4d0fb3ad2ec3?q=80&w=600'),
('Black Tang', 'Zebrasoma rostratum', 'rare_luxury', 72000.00, 'https://images.unsplash.com/photo-1544551763-46a013bb70d5?q=80&w=600');

-- Category 3: Predators
INSERT INTO products (name, scientific_name, category, price, image_url) VALUES 
('Crimson Emperor', 'Pterois volitans red', 'predators', 22000.00, 'https://images.unsplash.com/photo-1524704654690-b56c05c78a02?q=80&w=600'),
('Titan Apex Grouper', 'Epinephelus lanceolatus', 'predators', 45000.00, 'https://images.unsplash.com/photo-1534447677768-be436bb09401?q=80&w=600'),
('Volitan Lionfish', 'Pterois volitans', 'predators', 19500.00, 'https://images.unsplash.com/photo-1546026423-cc4642628d2b?q=80&w=600'),
('Whitetip Reef Shark', 'Triaenodon obesus', 'predators', 150000.00, 'https://images.unsplash.com/photo-1560275669-46c5a88d6a4c?q=80&w=600'),
('Leopard Moray Eel', 'Gymnothorax favagineus', 'predators', 38000.00, 'https://images.unsplash.com/photo-1572111504021-40afd33115da?q=80&w=600');

-- Category 4: Glow Species
INSERT INTO products (name, scientific_name, category, price, image_url) VALUES 
('Glow-Core Anthias', 'Pseudanthias squamipinnis', 'glow_species', 8900.00, 'https://images.unsplash.com/photo-1522069169874-c58ec4b76be5?q=80&w=600'),
('Electric Blue Damselfish', 'Chrysiptera cyanea', 'glow_species', 4500.00, 'https://images.unsplash.com/photo-1614094411181-4d0fb3ad2ec3?q=80&w=600'),
('Psychedelic Mandarin', 'Synchiropus splendidus', 'glow_species', 16000.00, 'https://images.unsplash.com/photo-1524704654690-b56c05c78a02?q=80&w=600'),
('Radiant Foxface', 'Siganus magnifica', 'glow_species', 13500.00, 'https://images.unsplash.com/photo-1544551763-46a013bb70d5?q=80&w=600'),
('Aurora Harlequin Tusk', 'Choerodon fasciatus', 'glow_species', 26000.00, 'https://images.unsplash.com/photo-1546026423-cc4642628d2b?q=80&w=600');