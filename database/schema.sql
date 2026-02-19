CREATE DATABASE IF NOT EXISTS skillswap CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE skillswap;

CREATE TABLE IF NOT EXISTS users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(120) NOT NULL,
  email VARCHAR(120) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL,
  role ENUM('student','alumni') NOT NULL,
  experience_level VARCHAR(80),
  availability VARCHAR(120),
  rating FLOAT DEFAULT 0.0
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS skills (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  skill_name VARCHAR(120) NOT NULL,
  type ENUM('offered','wanted') NOT NULL,
  INDEX idx_skill_user (user_id),
  CONSTRAINT fk_skill_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS mentorship_sessions (
  id INT AUTO_INCREMENT PRIMARY KEY,
  student_id INT NOT NULL,
  alumni_id INT NOT NULL,
  topic VARCHAR(200) NOT NULL,
  status ENUM('pending','accepted','rejected','completed') DEFAULT 'pending',
  feedback TEXT,
  rating FLOAT,
  INDEX idx_ms_student (student_id),
  INDEX idx_ms_alumni (alumni_id),
  CONSTRAINT fk_ms_student FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE,
  CONSTRAINT fk_ms_alumni FOREIGN KEY (alumni_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB;

CREATE TABLE IF NOT EXISTS skillswap_requests (
  id INT AUTO_INCREMENT PRIMARY KEY,
  sender_id INT NOT NULL,
  receiver_id INT NOT NULL,
  skill VARCHAR(120) NOT NULL,
  status ENUM('pending','accepted','rejected') DEFAULT 'pending',
  INDEX idx_sw_sender (sender_id),
  INDEX idx_sw_receiver (receiver_id),
  CONSTRAINT fk_sw_sender FOREIGN KEY (sender_id) REFERENCES users(id) ON DELETE CASCADE,
  CONSTRAINT fk_sw_receiver FOREIGN KEY (receiver_id) REFERENCES users(id) ON DELETE CASCADE
) ENGINE=InnoDB;
