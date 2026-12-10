CREATE VIEW users_contactable AS (
    SELECT
        id, name, last_name, phone, email
    FROM
        users
    WHERE
        email IS NOT NULL
        AND
        phone IS NOT NULL
);

SELECT * FROM users_contactable;

DROP VIEW users_contactable;

CREATE VIEW users_contactable AS
SELECT
    id, name, last_name, phone, email AS contact_email
FROM
    users
WHERE
    email IS NOT NULL
    AND
    phone IS NOT NULL;

CREATE VIEW user_files_renders AS (
    SELECT
        u.id AS user_id,
        u.name AS user_name,
        u.last_name,
        f.id AS file_id,
        f.name AS file_name,
        COUNT(r.id) AS renders_count
    FROM
        users u
        INNER JOIN files f ON f.user_id = u.id
        LEFT JOIN renders r ON r.project_id = f.id
    GROUP BY
        u.id,
        u.name,
        u.last_name,
        f.id,
        f.name
);

CREATE VIEW user_orders_summary AS (
    SELECT
        o.user_id,
        u.last_name,
        o.status AS order_status,
        COUNT(c.id) AS cheques_count
    FROM
        orders o
        INNER JOIN users u ON u.id = o.user_id
        LEFT JOIN cheques c ON c.order_id = o.id
    GROUP BY
        o.user_id,
        u.last_name,
        o.status
);

SELECT * FROM user_orders_summary;

CREATE MATERIALIZED VIEW mv_user_stats AS (
    SELECT
        u.id AS user_id,
        u.last_name,
        COUNT(DISTINCT f.id) AS files_count,
        COUNT(DISTINCT o.id) AS orders_count,
        COUNT(DISTINCT c.id) AS cheques_count,
        COUNT(c.id) FILTER (WHERE c.status = 'SUCCESS') AS success_cheques
    FROM
        users u
        LEFT JOIN files f ON f.user_id = u.id
        LEFT JOIN orders o ON o.user_id = u.id
        LEFT JOIN cheques c ON c.order_id = o.id
    GROUP BY
        u.id,
        u.last_name
);

SELECT * FROM mv_user_stats;

REFRESH MATERIALIZED VIEW mv_user_stats;

SELECT * FROM mv_user_stats;

CREATE OR REPLACE VIEW user_orders_summary AS (
    SELECT
        o.user_id,
        u.last_name,
        o.status AS order_status,
        COUNT(c.id) AS cheques_count
    FROM
        orders o
        INNER JOIN users u ON u.id = o.user_id
        LEFT JOIN cheques c ON c.order_id = o.id
    GROUP BY
        o.user_id,
        u.last_name,
        o.status
);

DROP VIEW IF EXISTS user_orders_summary;
DROP VIEW IF EXISTS user_files_renders;