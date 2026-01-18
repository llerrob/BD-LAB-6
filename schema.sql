CREATE TABLE users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  username TEXT UNIQUE NOT NULL,
  password TEXT NOT NULL, -- для демонстрації зберігаємо простий текст (у реалі — хеш)
  email TEXT,
  role TEXT
);

INSERT INTO users (username, password, email, role) VALUES
('alice', 'password123', 'alice@example.com', 'user'),
('bob', 'securepwd', 'bob@example.com', 'user'),
('admin', 'adminpass', 'admin@example.com', 'admin'),
('hidden', 'secret', 'hidden@example.com', 'user'); -- наприклад, запис, який ми хочемо «витягнути»
