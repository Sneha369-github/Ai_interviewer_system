CREATE DATABASE ai_interviewer;

USE ai_interviewer;


CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    password VARCHAR(100)
);

CREATE TABLE interview_results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_name VARCHAR(100),
    question TEXT,
    answer TEXT,
    emotion VARCHAR(50),
    confidence_score INT,
    technical_score INT,
    total_score INT,
    suggestions TEXT
    );