-- Student Management System - database setup
-- Run once:  mysql -u root -p < schema.sql

CREATE DATABASE IF NOT EXISTS school_db;
USE school_db;

CREATE TABLE IF NOT EXISTS students (
    id       INT AUTO_INCREMENT PRIMARY KEY,
    roll_no  INT          NOT NULL UNIQUE AUTO_INCREMENT,
    name     VARCHAR(100) NOT NULL,
    section  CHAR(1)      NOT NULL,
    stream   VARCHAR(20)  NOT NULL,
    marks    INT          NOT NULL
);

-- A few sample rows (ignored if they already exist)
INSERT IGNORE INTO students (roll_no, name, section, stream, marks) VALUES
    (1, 'Ananya Sen',    'A', 'Science',    92),
    (2, 'Rahul Das',     'B', 'Commerce',   78),
    (3, 'Priya Ghosh',   'A', 'Humanities', 85);
