USE student_management;
INSERT IGNORE INTO courses(course_name,duration,fees) VALUES
('Data Analytics','6 months',32000),('Python Development','8 months',42000),
('Web Development','9 months',48000),('Cybersecurity','10 months',55000),
('Cloud Computing','6 months',39000),('UI/UX Design','5 months',28000),
('Artificial Intelligence','12 months',72000),('Digital Marketing','4 months',24000);
-- For the full 50-student / 100-attendance / 100-marks demo dataset run:
-- python database/seed_data.py
