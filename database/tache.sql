
CREATE TABLE IF NOT EXISTS tache(
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	nom_tache TEXT NULL,
	description TEXT NULL
);

INSERT INTO tache (nom_tache, description) VALUES ('devoir','description');
SELECT * FROM tache;