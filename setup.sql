-- Step 1️⃣: Create database
CREATE DATABASE IF NOT EXISTS port_db;
USE port_db;

-- Step 2️⃣: Create projects table
CREATE TABLE IF NOT EXISTS projects (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    description TEXT,
    image VARCHAR(255),
    link VARCHAR(255),
    github_link VARCHAR(255),
    demo_link VARCHAR(255)
);

-- Step 3️⃣: Insert sample projects
INSERT INTO projects (title, description, image, link, github_link, demo_link)
VALUES
('Portfolio Website',
 'A personal portfolio built with Flask and MySQL.',
 'static/images/project1.jpg',
 'https://github.com/megha/portfolio',
 NULL,
 NULL),

('E-commerce App',
 'An online shopping app with user authentication and product management.',
 'static/images/project2.jpg',
 'https://github.com/megha/ecommerce',
 NULL,
 NULL),

('Weather Dashboard',
 'Displays real-time weather using OpenWeather API.',
 'static/images/project3.jpg',
 'https://github.com/megha/weather',
 NULL,
 NULL);
