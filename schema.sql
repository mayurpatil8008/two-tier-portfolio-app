-- ============================================================
--  Portfolio Database Schema
--  Run: mysql -u root -p < schema.sql
-- ============================================================

CREATE DATABASE IF NOT EXISTS portfolio_db;
USE portfolio_db;

-- Projects table
CREATE TABLE IF NOT EXISTS projects (
    id          INT AUTO_INCREMENT PRIMARY KEY,
    title       VARCHAR(200)  NOT NULL,
    description TEXT          NOT NULL,
    tech_stack  VARCHAR(300),          -- e.g. "Python, Flask, MySQL"
    github_url  VARCHAR(300),
    live_url    VARCHAR(300),
    image_url   VARCHAR(300),
    created_at  DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Skills table
CREATE TABLE IF NOT EXISTS skills (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    name     VARCHAR(100) NOT NULL,
    category VARCHAR(100),             -- e.g. "Backend", "Frontend", "Tools"
    level    TINYINT DEFAULT 80        -- 0-100 proficiency
);

-- Contact messages table
CREATE TABLE IF NOT EXISTS messages (
    id         INT AUTO_INCREMENT PRIMARY KEY,
    name       VARCHAR(150) NOT NULL,
    email      VARCHAR(200) NOT NULL,
    message    TEXT         NOT NULL,
    is_read    BOOLEAN DEFAULT FALSE,
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- ── Sample Data ──────────────────────────────────────────────────────────────

INSERT INTO projects (title, description, tech_stack, github_url, live_url) VALUES
('Portfolio Website',  'Personal portfolio built with Flask and MySQL.',          'Python, Flask, MySQL, HTML/CSS',       'https://github.com/you/portfolio',  NULL),
('Task Manager App',   'Full-stack CRUD app for managing daily tasks.',           'Python, Flask, SQLAlchemy, Bootstrap',  'https://github.com/you/taskmanager', NULL),
('REST API Service',   'RESTful API with authentication and rate-limiting.',      'Python, FastAPI, PostgreSQL, JWT',     'https://github.com/you/api-service', NULL);

INSERT INTO skills (name, category, level) VALUES
('Python',      'Backend',  95),
('Flask',       'Backend',  90),
('MySQL',       'Backend',  85),
('HTML & CSS',  'Frontend', 80),
('JavaScript',  'Frontend', 75),
('Git & GitHub','Tools',    90),
('Docker',      'Tools',    70),
('Linux',       'Tools',    80);
