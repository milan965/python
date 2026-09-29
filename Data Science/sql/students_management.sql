USE student_management;

-- create students table
CREATE TABLE students (
    student_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50),
    gender ENUM('Male', 'Female', 'Other'),
    dob DATE,
    mobile VARCHAR(15),
    email VARCHAR(100) UNIQUE,
    address VARCHAR(255),
    admission_date DATE NOT NULL
);

-- create teachers table
CREATE TABLE teachers (
    teacher_id INT PRIMARY KEY AUTO_INCREMENT,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50),
    mobile VARCHAR(15),
    email VARCHAR(100) UNIQUE,
    hire_date DATE
);

-- CREATE TABLE courses
CREATE TABLE courses (
    course_id INT PRIMARY KEY AUTO_INCREMENT,
    course_name VARCHAR(100) NOT NULL,
    duration_years INT,
    fees DECIMAL(10,2)
);


-- CREATE TABLE subjects 
CREATE TABLE subjects (
    subject_id INT PRIMARY KEY AUTO_INCREMENT,
    course_id INT NOT NULL,
    subject_name VARCHAR(100) NOT NULL,

    FOREIGN KEY (course_id)
        REFERENCES courses(course_id)
);

-- CREATE TABLE enrollments
CREATE TABLE enrollments (
    enrollment_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    course_id INT NOT NULL,
    enrollment_date DATE NOT NULL,

    FOREIGN KEY (student_id)
        REFERENCES students(student_id),

    FOREIGN KEY (course_id)
        REFERENCES courses(course_id)
);

-- CREATE TABLE attendance
CREATE TABLE attendance (
    attendance_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    attendance_date DATE NOT NULL,
    status ENUM('Present', 'Absent', 'Leave') NOT NULL,

    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
);

-- CREATE TABLE fees
CREATE TABLE fees (
    fee_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    payment_date DATE,
    payment_method ENUM('Cash', 'Card', 'UPI', 'Bank Transfer'),
    status ENUM('Paid', 'Pending', 'Partial') NOT NULL,

    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
);

-- CREATE TABLE exams
CREATE TABLE exams (
    exam_id INT PRIMARY KEY AUTO_INCREMENT,
    exam_name VARCHAR(100) NOT NULL,
    exam_date DATE,
    course_id INT NOT NULL,

    FOREIGN KEY (course_id)
        REFERENCES courses(course_id)
);

-- CREATE TABLE marks
CREATE TABLE marks (
    mark_id INT PRIMARY KEY AUTO_INCREMENT,
    student_id INT NOT NULL,
    exam_id INT NOT NULL,
    subject_id INT NOT NULL,
    marks_obtained DECIMAL(5,2) NOT NULL,
    max_marks DECIMAL(5,2) NOT NULL,

    FOREIGN KEY (student_id)
        REFERENCES students(student_id),

    FOREIGN KEY (exam_id)
        REFERENCES exams(exam_id),

    FOREIGN KEY (subject_id)
        REFERENCES subjects(subject_id)
);

-- CREATE TABLE users
CREATE TABLE users (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    role ENUM('Admin', 'Teacher', 'Student') NOT NULL
);

-- insert students records
INSERT INTO students (first_name, last_name, gender, dob, mobile, email, address, admission_date) VALUES
('Rahul', 'Patel', 'Male', '2004-05-12', '9876543210', 'rahul.patel@gmail.com', 'Surat', '2026-06-10'),
('Priya', 'Shah', 'Female', '2005-02-18', '9876543211', 'priya.shah@gmail.com', 'Ahmedabad', '2026-06-11'),
('Amit', 'Desai', 'Male', '2004-09-25', '9876543212', 'amit.desai@gmail.com', 'Vadodara', '2026-06-12'),
('Neha', 'Joshi', 'Female', '2005-07-14', '9876543213', 'neha.joshi@gmail.com', 'Rajkot', '2026-06-13'),
('Karan', 'Mehta', 'Male', '2004-11-30', '9876543214', 'karan.mehta@gmail.com', 'Surat', '2026-06-14'),
('Pooja', 'Trivedi', 'Female', '2005-03-22', '9876543215', 'pooja.trivedi@gmail.com', 'Navsari', '2026-06-15'),
('Vivek', 'Patel', 'Male', '2004-08-10', '9876543216', 'vivek.patel@gmail.com', 'Bharuch', '2026-06-16'),
('Riya', 'Parikh', 'Female', '2005-01-05', '9876543217', 'riya.parikh@gmail.com', 'Surat', '2026-06-17'),
('Harsh', 'Vora', 'Male', '2004-06-19', '9876543218', 'harsh.vora@gmail.com', 'Ahmedabad', '2026-06-18'),
('Dhruvi', 'Bhatt', 'Female', '2005-10-27', '9876543219', 'dhruvi.bhatt@gmail.com', 'Vadodara', '2026-06-19');


-- show students records
SELECT * FROM students;

-- insert teachers records
INSERT INTO teachers (first_name, last_name, mobile, email, hire_date) VALUES
('Rajesh', 'Sharma', '9825011111', 'rajesh.sharma@school.com', '2022-06-01'),
('Meena', 'Patel', '9825011112', 'meena.patel@school.com', '2021-07-15'),
('Sanjay', 'Joshi', '9825011113', 'sanjay.joshi@school.com', '2023-01-10'),
('Kavita', 'Shah', '9825011114', 'kavita.shah@school.com', '2020-06-20'),
('Manish', 'Desai', '9825011115', 'manish.desai@school.com', '2022-08-05');

-- show all teachers records
select * from teachers;


-- INSERT  courses records
INSERT INTO courses
(course_name, duration_years, fees)
VALUES
('BCA', 3, 75000.00),
('MCA', 2, 90000.00),
('Data Science', 1, 60000.00),
('Web Development', 1, 50000.00);

-- show  courses records
select * from courses;


-- insert subjects records
INSERT INTO subjects(course_id, subject_name)VALUES
(1, 'Programming in C'),
(1, 'Database Management System'),
(1, 'Computer Networks'),
(1, 'Web Technology'),

(2, 'Advanced Java'),
(2, 'Data Mining'),
(2, 'Advanced Database'),

(3, 'Python for Data Science'),
(3, 'Statistics'),
(3, 'Machine Learning'),

(4, 'HTML CSS'),
(4, 'JavaScript'),
(4, 'React JS');


-- show subjects records
select * from subjects;


-- INSERT  enrollments records
INSERT INTO enrollments(student_id, course_id, enrollment_date)VALUES
(1, 1, '2026-06-10'),
(2, 1, '2026-06-11'),
(3, 1, '2026-06-12'),
(4, 1, '2026-06-13'),
(5, 2, '2026-06-14'),
(6, 2, '2026-06-15'),
(7, 3, '2026-06-16'),
(8, 3, '2026-06-17'),
(9, 4, '2026-06-18'),
(10, 4, '2026-06-19');


-- show enrollments records
select * from enrollments;


-- create attendance table
INSERT INTO attendance(student_id, attendance_date, status)VALUES
(1, '2026-08-01', 'Present'),
(1, '2026-08-02', 'Present'),
(1, '2026-08-03', 'Absent'),
(1, '2026-08-04', 'Present'),
(1, '2026-08-05', 'Present'),

(2, '2026-08-01', 'Present'),
(2, '2026-08-02', 'Absent'),
(2, '2026-08-03', 'Present'),
(2, '2026-08-04', 'Present'),
(2, '2026-08-05', 'Present'),

(3, '2026-08-01', 'Present'),
(3, '2026-08-02', 'Present'),
(3, '2026-08-03', 'Present'),
(3, '2026-08-04', 'Absent'),
(3, '2026-08-05', 'Present'),

(4, '2026-08-01', 'Absent'),
(4, '2026-08-02', 'Present'),
(4, '2026-08-03', 'Present'),
(4, '2026-08-04', 'Present'),
(4, '2026-08-05', 'Absent');


-- show attendance records
select * from attendance;



-- insert fees records
INSERT INTO fees(student_id, amount, payment_date, payment_method, status)VALUES
(1, 25000.00, '2026-06-15', 'UPI', 'Partial'),
(2, 75000.00, '2026-06-15', 'Bank Transfer', 'Paid'),
(3, 40000.00, '2026-06-16', 'UPI', 'Partial'),
(4, 75000.00, '2026-06-17', 'Card', 'Paid'),

(5, 45000.00, '2026-06-18', 'UPI', 'Partial'),
(6, 90000.00, '2026-06-18', 'Bank Transfer', 'Paid'),

(7, 60000.00, '2026-06-19', 'UPI', 'Paid'),
(8, 30000.00, '2026-06-19', 'Cash', 'Partial'),

(9, 50000.00, '2026-06-20', 'Card', 'Paid'),
(10, 20000.00, '2026-06-20', 'UPI', 'Partial');



-- show fees records
select * from fees;



-- insert exams records
INSERT INTO exams(exam_name, exam_date, course_id)VALUES
('BCA Mid Term Exam', '2026-08-10', 1),
('BCA Final Exam', '2026-12-15', 1),

('MCA Mid Term Exam', '2026-08-12', 2),
('MCA Final Exam', '2026-12-18', 2),

('Data Science Assessment', '2026-09-01', 3),
('Web Development Assessment', '2026-09-05', 4);



-- show exams records
select * from exams;



-- insert marks records
INSERT INTO marks(student_id, exam_id, subject_id, marks_obtained, max_marks)VALUES
(1, 1, 1, 82, 100),
(1, 1, 2, 76, 100),
(1, 1, 3, 88, 100),
(1, 1, 4, 91, 100),

(2, 1, 1, 91, 100),
(2, 1, 2, 87, 100),
(2, 1, 3, 94, 100),
(2, 1, 4, 89, 100),

(3, 1, 1, 68, 100),
(3, 1, 2, 74, 100),
(3, 1, 3, 71, 100),
(3, 1, 4, 79, 100),

(4, 1, 1, 88, 100),
(4, 1, 2, 92, 100),
(4, 1, 3, 85, 100),
(4, 1, 4, 90, 100);



-- show marks records
select * from marks;



-- insert users records
INSERT INTO users(username, password, role)VALUES
('admin', 'admin123', 'Admin'),
('teacher_rajesh', 'teacher123', 'Teacher'),
('teacher_meena', 'teacher123', 'Teacher'),
('rahul', 'student123', 'Student'),
('priya', 'student123', 'Student');


-- 1. show users records
select * from users;


-- 2. total students
SELECT count(student_id) as total from students;

-- 3. only student name and mobile number
SELECT  first_name , last_name , mobile from  students;

-- 4. find student by id
SELECT * FROM students WHERE student_id = 5;

-- 5. find city surat students
SELECT student_name from students where city = "surat";

-- 6. find female students
SELECT first_name , gender from students where gender = "female";

-- 7. find birth year 2005 students
SELECT first_name , dob from students where YEAR(dob) = '2005';

-- 8. name wise sort (asc)
select * from students ORDER BY first_name ASC;

-- 9. find first 5 students
select * from students limit 5;

-- 10. add city column students table
ALTER TABLE students ADD COLUMN city VARCHAR(50);

-- 11. show all students
select * from students;

-- 12. delete city column
ALTER TABLE students DROP COLUMN city;

-- 13. find surat or ahemadabad students
select * from students where address IN ('Surat','Ahmedabad');

-- 14. Student whose name starts with R
select * from students where first_name like 'R%';

-- 15. count total students
select count(*) as total_students from students;

-- 16. count male and female
select gender , count(*) as total from students GROUP BY gender;

-- 17. course wise students (join query)
SELECT 
    c.course_name,
    COUNT(e.student_id) AS total_students
FROM courses c
LEFT JOIN enrollments e
    ON c.course_id = e.course_id
GROUP BY  c.course_name;





