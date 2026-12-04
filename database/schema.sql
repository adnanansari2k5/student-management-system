CREATE DATABASE IF NOT EXISTS student_management CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE student_management;

CREATE TABLE IF NOT EXISTS courses (
  course_id INT AUTO_INCREMENT PRIMARY KEY,
  course_name VARCHAR(120) NOT NULL UNIQUE,
  duration VARCHAR(80) NOT NULL,
  fees DECIMAL(10,2) NOT NULL DEFAULT 0 CHECK (fees >= 0),
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS students (
  student_id INT AUTO_INCREMENT PRIMARY KEY,
  name VARCHAR(120) NOT NULL,
  age TINYINT UNSIGNED NOT NULL CHECK (age BETWEEN 5 AND 100),
  gender ENUM('Female','Male','Non-binary','Prefer not to say') NOT NULL DEFAULT 'Prefer not to say',
  phone VARCHAR(24),
  email VARCHAR(254) NOT NULL UNIQUE,
  city VARCHAR(100),
  course_id INT NULL,
  admission_date DATE NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_students_course FOREIGN KEY(course_id) REFERENCES courses(course_id) ON UPDATE CASCADE ON DELETE SET NULL,
  INDEX idx_students_name(name), INDEX idx_students_course(course_id), INDEX idx_students_admission(admission_date)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS attendance (
  attendance_id BIGINT AUTO_INCREMENT PRIMARY KEY,
  student_id INT NOT NULL,
  attendance_date DATE NOT NULL,
  status ENUM('Present','Absent') NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_attendance_student FOREIGN KEY(student_id) REFERENCES students(student_id) ON UPDATE CASCADE ON DELETE CASCADE,
  UNIQUE KEY uq_attendance_student_date(student_id,attendance_date), INDEX idx_attendance_date(attendance_date)
) ENGINE=InnoDB;
CREATE TABLE IF NOT EXISTS marks (
  marks_id BIGINT AUTO_INCREMENT PRIMARY KEY,
  student_id INT NOT NULL,
  subject VARCHAR(120) NOT NULL,
  total_marks DECIMAL(7,2) NOT NULL CHECK(total_marks > 0),
  obtained_marks DECIMAL(7,2) NOT NULL CHECK(obtained_marks >= 0 AND obtained_marks <= total_marks),
  exam_date DATE NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  CONSTRAINT fk_marks_student FOREIGN KEY(student_id) REFERENCES students(student_id) ON UPDATE CASCADE ON DELETE CASCADE,
  UNIQUE KEY uq_mark_student_subject_date(student_id,subject,exam_date), INDEX idx_marks_exam_date(exam_date)
) ENGINE=InnoDB;
