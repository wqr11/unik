CREATE INDEX idx_users_last_name_first_name
    ON users (last_name, name);

CREATE INDEX idx_orders_user_id_status_id
    ON orders (user_id, status, id);

CREATE UNIQUE INDEX uq_users_email
    ON users (email);

CREATE UNIQUE INDEX uq_users_phone
    ON users (phone);

-- POMENyaTb
-- UPDATE users SET email = 'existing@example.com' WHERE id = 1;

SELECT email, COUNT(*) FROM users GROUP BY email HAVING COUNT(*) > 1;
SELECT phone, COUNT(*) FROM users GROUP BY phone HAVING COUNT(*) > 1;

CREATE UNIQUE INDEX uq_users_email_lower
    ON users (lower(email));

CREATE INDEX idx_files_name_lower
    ON files (lower(name));

SELECT * FROM users WHERE lower(email) = lower('SomeEmail@Example.com');
SELECT * FROM files WHERE lower(name) = lower('MyProject');

EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM users WHERE lower(email) = lower('SomeEmail@Example.com');

CREATE INDEX idx_cheques_success_created_at
    ON cheques (created_at)
    WHERE status = 'SUCCESS';

CREATE INDEX idx_orders_active_user_id
    ON orders (user_id)
    WHERE status IN ('CREATED', 'PROCESSING', 'IN_PROGRESS', 'ARRIVING');

EXPLAIN (ANALYZE, BUFFERS)
SELECT
    *
FROM
    cheques
WHERE
    status = 'SUCCESS'
ORDER BY
    created_at ASC;

EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM orders
WHERE status IN ('CREATED', 'PROCESSING', 'IN_PROGRESS', 'ARRIVING')
  AND user_id = 1;

\timing on
SELECT * FROM users WHERE last_name = 'Кондратьев' AND name = 'Дмитрий';

EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM users WHERE last_name = 'Кондратьев' AND name = 'Дмитрий';

EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM orders WHERE user_id = 1 AND status = 'PAID';