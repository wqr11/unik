--1
SELECT
    id,
    name,
    last_name,
    email
FROM
    users
WHERE
    id NOT IN (
            SELECT
                user_id
            FROM
                files
            WHERE
                name LIKE '%комната%'
            );

--2
SELECT
    f.id,
    f.name,
    f.description
FROM
    files AS f
WHERE EXISTS (
    SELECT
        1
    FROM
        renders AS r
    WHERE
        r.project_id = f.id
);

--3
SELECT
    u.id,
    u.name,
    u.last_name,
        (SELECT
            COUNT(*)
        FROM
            renders AS r
        WHERE
            r.user_id = u.id)
            AS renders_count
FROM
    users AS u
WHERE u.id = (
    SELECT
        r2.user_id
    FROM
        renders AS r2
    GROUP BY
        r2.user_id
    ORDER BY
        COUNT(*) DESC
    LIMIT
        1
);

--4
SELECT
    us.id,
    us.name,
    us.data,
    us.user_id
FROM
    user_settings AS us
WHERE us.user_id IN (
    SELECT DISTINCT
        o.user_id
    FROM
        orders AS o
    WHERE
        o.status IN ('IN_PROGRESS', 'ARRIVING')
);

--5

SELECT
    f.id,
    f.name,
    f.user_id,
    f.description
FROM
    files AS f
WHERE f.id NOT IN (
    SELECT
        r.project_id
    FROM
        renders AS r
);

--6

SELECT
    u.id, u.name, u.last_name
FROM
    users AS u
WHERE
    u.id IN (
        SELECT
            us.user_id
        FROM
            user_settings AS us
        WHERE
            us.name = 'theme'
    )
    AND u.id IN (
        SELECT
            o.user_id
        FROM
            orders AS o
        WHERE
            o.status = 'PAID'
);

--7 
SELECT
    *
FROM
    users u
WHERE
    u.id IN (
        SELECT
            u.id
        FROM
            cheques c
            INNER JOIN orders o ON c.order_id = o.id
            INNER JOIN users u ON o.user_id = u.id
        WHERE
            c.status = 'ERROR'
    );

--8
SELECT
    u.*,
    (SELECT
        COUNT(*)
    FROM
        user_settings
    WHERE
        user_id = u.id
    ) AS settings_count
FROM
    users u
ORDER BY
    settings_count DESC;


--9
SELECT
    u.id, u.name, u.last_name
FROM
    users AS u
WHERE
    EXISTS (
        SELECT 1
        FROM
            renders AS r
        WHERE
            r.user_id = u.id
) AND EXISTS (
        SELECT
            1
        FROM
            orders AS o
        WHERE
            o.user_id = u.id
        HAVING
            COUNT(*) >= 2
);

--10
SELECT
    o.*,
    (
        SELECT
            COUNT(*)
        FROM
            cheques AS c
        WHERE
            c.order_id = o.id AND c.ofd_url IS NOT NULL
    ) AS cheques_with_ofd
FROM
    orders AS o
WHERE EXISTS (
    SELECT
        1
    FROM
        cheques AS c
    WHERE
        c.order_id = o.id AND c.ofd_url IS NOT NULL
);