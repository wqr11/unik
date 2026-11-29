CREATE TABLE guest_links (
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    link VARCHAR(100) NOT NULL UNIQUE,
    user_id INT NOT NULL,
    FOREIGN KEY (user_id)
        REFERENCES "users"(id)
        ON DELETE CASCADE
        ON UPDATE CASCADE
);

CREATE TABLE guest_projects (
    id INT GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    fingerprint VARCHAR(32) NOT NULL,
    phone VARCHAR(12) DEFAULT NULL,
    project_id INT NOT NULL,
    link_id INT NOT NULL,

    UNIQUE(fingerprint, link_id),
    UNIQUE(phone, link_id),

    FOREIGN KEY (project_id)
        REFERENCES "projects"(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,
    
    FOREIGN KEY (link_id)
        REFERENCES "guest_links"(id)
        ON DELETE RESTRICT
        ON UPDATE CASCADE,

    CONSTRAINT chk_phone
        CHECK (
            phone IS NULL
            OR
            phone ~ '+7\d{10}'
        )
);
