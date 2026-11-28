-- Sample data for Azure Student Management System

INSERT INTO Students (FirstName, LastName, Email)
VALUES
('John', 'Ade', 'john.ade@example.com'),
('Mary', 'James', 'mary.james@example.com');

INSERT INTO Courses (CourseName, CourseCode)
VALUES
('Cloud Computing', 'CC101'),
('Database Management', 'DB101');

INSERT INTO Results (StudentID, CourseID, Grade)
VALUES
(1, 1, 'A'),
(2, 2, 'B');

