ALTER TABLE cheques ENABLE ROW LEVEL SECURITY;

ALTER TABLE cheques ADD COLUMN user_id INT;

UPDATE
	cheques c
SET
	user_id = (
		SELECT
			user_id
		FROM
			orders o
		WHERE
			o.id = c.order_id
	);

ALTER TABLE cheques 
  ALTER COLUMN cheques TYPE INT,
  ALTER COLUMN cheques SET NOT NULL;

CREATE POLICY cheques_per_user ON cheques
    FOR ALL
    USING ( user_id = current_setting('app.user_id', true)::int )
    WITH CHECK ( user_id = current_setting('app.user_id', true)::int );

--

SET app.user_id = 1; -- Кондратьев

SELECT * FROM cheques;

--

CREATE SCHEMA secrets;

CREATE TABLE secrets.user_access_levels (
    user_id INT NOT NULL REFERENCES "public.users"(id),
    access_level INT NOT NULL CHECK (access_level BETWEEN 1 AND 3),
    PRIMARY KEY(user_id, access_level),
);

INSERT INTO
    secrets.user_access_levels
    (user_id, access_level)
VALUES
    (1, 3),   -- совершенно секретный
    (2, 2),   -- секретный
    (3, 1);   -- открытый

DROP POLICY cheques_per_user ON cheques;

CREATE POLICY cheques_level_read ON cheques
    FOR SELECT
    USING (
        user_id = current_setting('app.user_id', true)::int
        AND access_level <= (
            SELECT
                al.access_level
            FROM
                secrets.user_access_levels al
            WHERE
                al.user_id = current_setting('app.user_id', true)::int
        )
    );

CREATE POLICY cheques_level_modify ON cheques
    FOR ALL
    USING (
        user_id = current_setting('app.user_id', true)::int
        AND access_level <= (
            SELECT
                al.access_level
            FROM
                secrets.user_access_levels al
            WHERE
                al.user_id = current_setting('app.user_id', true)::int
        )
    )
    WITH CHECK (
        user_id = current_setting('app.user_id', true)::int
        AND access_level <= (
            SELECT
                al.access_level
            FROM
                secrets.user_access_levels al
            WHERE
                al.user_id = current_setting('app.user_id', true)::int
        )
    );

GRANT USAGE ON SCHEMA secrets TO kondr;
GRANT SELECT ON secrets.user_access_levels TO kondr;
