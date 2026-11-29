CREATE TABLE render_jobs (
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    project_id INT NOT NULL REFERENCES "projects"(id),
    user_id INT NOT NULL REFERENCES "users"(id),
    job_name VARCHAR(100) NOT NULL,
    priority SMALLINT NOT NULL DEFAULT 5,
    estimated_cost NUMERIC(10,2) DEFAULT NULL,
    is_urgent BOOLEAN NOT NULL DEFAULT FALSE,
    scheduled_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    tags TEXT[] DEFAULT NULL,
    params JSONB DEFAULT NULL,

    CONSTRAINT chk_priority
        CHECK (
            priority BETWEEN 1 AND 10
        )
);


INSERT INTO render_jobs
    (
    project_id,
    user_id,
    job_name,
    priority,
    estimated_cost,
    is_urgent,
    scheduled_at,
    tags,
    params
    )
VALUES
(
    1,
    1,
    'Интерьер гостиной Кондратьев Д.О.',
    8,
    1500.00,
    TRUE,
    '2025-04-01 10:00:00+03',
    ARRAY['interior','final','4k'],
    '{"engine":"blender","formats":["png","exr"],"resolution":"3840x2160"}'::jsonb
),
(
    2,
    2,
    'Коттедж внешний вид (Дмитрий)',
    3,
    450.50,
    FALSE,
    '2025-04-02 14:30:00+03',
    ARRAY['exterior','draft'],
    '{"engine":"ai","formats":["jpg"],"resolution":"1920x1080"}'::jsonb
),
(
    1,
    3,
    'Анимация прохода камеры',
    9,
    5200.75,
    TRUE,
    '2025-04-03 09:15:00+03',
    ARRAY['animation','4k','final'],
    '{"engine":"vray","formats":["exr","mp4"],"resolution":"3840x2160","fps":30}'::jsonb
);

-- 1

SELECT
    id, job_name, priority
FROM
    render_jobs
WHERE
    is_urgent = TRUE;

-- 2

SELECT
    id,
    job_name,
    tags
FROM
    render_jobs
WHERE
    '4k' = ANY(tags);

-- 3

SELECT
    id,
    job_name,
    estimated_cost
FROM
    render_jobs
WHERE
    estimated_cost > 2000;

--4

SELECT
    id,
    job_name,
    to_tsvector('russian', job_name) AS ts
FROM
    render_jobs;

--5 

SELECT
	*
FROM
	render_jobs
WHERE
	to_tsvector('russian', job_name)
		@@ to_tsquery('russian', 'интерьер | экстерьер');