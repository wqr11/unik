--1
SELECT
    *
FROM 
    users
WHERE
    name LIKE 'Дми%';

--2

SELECT
    *
FROM
    users
WHERE
    last_name LIKE 'К%'
    AND
    last_name NOT LIKE 'Кондр%'

-- 3

SELECT
    *
FROM
    users
WHERE
    name LIKE '____'

--4 

SELECT
    *
FROM
    users
WHERE
    last_name ~ '^К.+$'


--5

SELECT
    *
FROM
    users
WHERE
    name ~ '[тр]'

--6

SELECT
    *
FROM    
    renders
WHERE
    result IS NULL

--7 

SELECT
    *
FROM
    orders
WHERE
    status IN ('PAID', 'DONE')

--8

SELECT
    *
FROM
    render_jobs
WHERE
    scheduled_at BETWEEN '2025-04-02' AND '2025-04-04'

--9

SELECT
    name,
    last_name,
    LENGTH(name) as length_name
FROM
    users
WHERE
    id = 1

--10

SELECT
    name || ' ' || middle_name || ' ' || last_name AS fullname
FROM
    users;

-- 11

SELECT
    *
FROM
    users
ORDER BY
    phone DESC

--12 

SELECT
    *
FROM
    users
ORDER BY
    last_name ASC,
    name DESC

-- 13

SELECT DISTINCT
    user_id
FROM
    orders
ORDER BY
    user_id ASC

-- 14

SELECT DISTINCT
    name
FROM
    projects