# tables  Amel 
CREATE DATABASE IF NOT EXISTS moodaligner CHARACTER SET utf8mb4;
USE moodaligner;
CREATE TABLE Emotion(
   id_emotion INT AUTO_INCREMENT,
   emotion VARCHAR(50) NOT NULL,
   PRIMARY KEY(id_emotion),
   UNIQUE(emotion)
);

CREATE TABLE Contenus(
   id_contenu INT AUTO_INCREMENT,
   titre VARCHAR(150) NOT NULL,
   type VARCHAR(10) NOT NULL,
   url VARCHAR(255),
   source VARCHAR(150),
   texte TEXT,
   PRIMARY KEY(id_contenu)
);

CREATE TABLE Tag(
   id_tag INT AUTO_INCREMENT,
   tag VARCHAR(50) NOT NULL,
   PRIMARY KEY(id_tag),
   UNIQUE(tag)
);

CREATE TABLE Activite(
   id_activite INT AUTO_INCREMENT,
   activite VARCHAR(50) NOT NULL,
   PRIMARY KEY(id_activite),
   UNIQUE(activite)
);

CREATE TABLE Avis(
   id_avis INT AUTO_INCREMENT,
   utile BOOLEAN NOT NULL,
   date_avis DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
   id_anonyme VARCHAR(50) NOT NULL,
   id_emotion INT NOT NULL,
   id_contenu INT NOT NULL,
   PRIMARY KEY(id_avis),
   FOREIGN KEY(id_emotion) REFERENCES Emotion(id_emotion),
   FOREIGN KEY(id_contenu) REFERENCES Contenus(id_contenu)
);

CREATE TABLE Rechercher(
   id_emotion INT,
   id_tag INT,
   poids INT,
   PRIMARY KEY(id_emotion, id_tag),
   FOREIGN KEY(id_emotion) REFERENCES Emotion(id_emotion),
   FOREIGN KEY(id_tag) REFERENCES Tag(id_tag)
);

CREATE TABLE Posseder(
   id_contenu INT,
   id_tag INT,
   PRIMARY KEY(id_contenu, id_tag),
   FOREIGN KEY(id_contenu) REFERENCES Contenus(id_contenu),
   FOREIGN KEY(id_tag) REFERENCES Tag(id_tag)
);

CREATE TABLE Correspondre(
   id_tag INT,
   id_activite INT,
   poids INT,
   PRIMARY KEY(id_tag, id_activite),
   FOREIGN KEY(id_tag) REFERENCES Tag(id_tag),
   FOREIGN KEY(id_activite) REFERENCES Activite(id_activite)
);
