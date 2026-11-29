ALTER TABLE projects RENAME TO files;

ALTER TABLE
    files
ADD COLUMN 
    description VARCHAR(255) DEFAULT NULL;