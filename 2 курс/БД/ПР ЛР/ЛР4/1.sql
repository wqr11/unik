
--1
SELECT
    u.last_name,
    u.name,
    f.name AS file_name
FROM
    users u
    INNER JOIN files f ON u.id = f.user_id;

--2 

SELECT
    u.last_name,
    u.name,
    f.name AS file_name
FROM
    users u
    LEFT OUTER JOIN files f ON u.id = f.user_id;

--3

SELECT
    f.name AS file_name,
    u.last_name,
    u.name
FROM
    users u
    RIGHT OUTER JOIN files f ON u.id = f.user_id;

--4 

SELECT
    u.last_name,
    u.name,
    f.name AS file_name
FROM
    users u
    FULL OUTER JOIN files f ON u.id = f.user_id;

--5

SELECT
    u.last_name,
    u.name,
    f.name AS file_name
FROM
    users u
    CROSS JOIN files f;

--6
SELECT
    *
FROM
    renders r
    NATURAL JOIN orders o;

--7

SELECT
    o.id AS order_id,
    o.status,
    u.last_name,
    u.name,
    f.name AS file_name
FROM
    orders o
    INNER JOIN users u ON o.user_id = u.id
    INNER JOIN files f ON o.project_id = f.id;

--8

SELECT
    o.id AS order_id,
    o.status,
    c.id AS cheque_id,
    c.status AS cheque_status,
    c.ofd_url
FROM
    orders o
    LEFT OUTER JOIN cheques c ON o.id = c.order_id
WHERE
    o.status IN ('PAID', 'IN_PROGRESS');