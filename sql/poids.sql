# Ce que chaque émotion recherche ( Lynda ) 
USE moodaligner;

-- 1. POIDS DES TAGS SELON LES EMOTIONS
-- Table : Rechercher


INSERT INTO Rechercher (id_emotion, id_tag, poids) VALUES

-- Stresse
(1, 1, 5), (1, 2, 4), (1, 3, 3), (1, 4, 4),

-- Triste
(2, 12, 5), (2, 5, 4), (2, 4, 3), (2, 14, 2),

-- Fatigue
(3, 8, 5), (3, 9, 4), (3, 6, 3), (3, 10, 2),

-- Demotive
(4, 9, 5), (4, 10, 4), (4, 8, 3), (4, 12, 2),

-- En colere
(5, 1, 5), (5, 2, 4), (5, 4, 4), (5, 3, 3),

-- Surexcite
(6, 1, 5), (6, 6, 4), (6, 3, 3), (6, 2, 3)

ON DUPLICATE KEY UPDATE poids = VALUES(poids);


-- 2. POIDS DES TAGS SELON LES ACTIVITES
-- Table : Correspondre


INSERT INTO Correspondre (id_tag, id_activite, poids) VALUES

-- Coder (id 1)
(11, 1, 5), (8, 1, 3), (9, 1, 2), (1, 1, 2),

-- Pause (id 2)
(2, 2, 5), (1, 2, 4), (3, 2, 4), (6, 2, 3),

-- Reviser (id 3)
(11, 3, 5), (9, 3, 4), (10, 3, 3), (1, 3, 2),

-- Preparer un examen (id 4)
(11, 4, 5), (1, 4, 4), (4, 4, 3), (9, 4, 2)

ON DUPLICATE KEY UPDATE poids = VALUES(poids);