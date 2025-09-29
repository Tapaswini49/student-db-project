-- Create table if not exists
CREATE TABLE IF NOT EXISTS students (
    roll_no INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    marks REAL
);

-- Insert initial sample data
INSERT OR IGNORE INTO students (roll_no, name, age, marks) VALUES
(1, 'Alice', 20, 85.5),
(2, 'Bob', 21, 90.0),
(3, 'Charlie', 19, 78.2);
