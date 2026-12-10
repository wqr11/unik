EXPLAIN (ANALYZE, BUFFERS)
SELECT
	u.last_name,
	o.id,
	o.status
FROM
	orders o
	INNER JOIN users u ON u.id = o.user_id
WHERE
	o.status = 'CREATED'
ORDER BY
	o.id;

SET enable_hashjoin = off;
SET enable_mergejoin = off;

EXPLAIN (ANALYZE, BUFFERS)
SELECT
	u.last_name, o.id
FROM
	orders o
	INNER JOIN users u ON u.id = o.user_id
WHERE
	o.id = 1;