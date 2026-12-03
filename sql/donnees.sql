# les contenus et etiquettes (Melissa)
USE moodaligner;
SET NAMES utf8mb4;

INSERT INTO Emotion (id_emotion, emotion) VALUES
(1, 'Stressé'),
(2, 'Triste'),
(3, 'Fatigué'),
(4, 'Démotivé'),
(5, 'En colère'),
(6, 'Surexcité');

INSERT INTO Tag (id_tag, tag) VALUES
(1, 'calme'),
(2, 'apaisant'),
(3, 'doux'),
(4, 'rassurant'),
(5, 'réconfortant'),
(6, 'lent'),
(7, 'rapide'),
(8, 'énergique'),
(9, 'motivant'),
(10, 'inspirant'),
(11, 'concentrant'),
(12, 'joyeux'),
(13, 'drôle'),
(14, 'mignon');

INSERT INTO Contenus (id_contenu, titre, type, url, source, texte) VALUES
(1, 'Marguerite face à la mer', 'vidéo', 'https://pixabay.com/videos/daisy-flower-sea-ocean-waves-103485/', 'Pixabay, auteur : christianbodhi, licence Pixabay', NULL),
(2, 'Premiers pas du chaton', 'vidéo', 'https://pixabay.com/videos/kitten-first-steps-white-kitten-278895/', 'Pixabay, auteur : fspikcat, licence Pixabay', NULL),
(3, 'Euros et argent', 'vidéo', 'https://pixabay.com/videos/euro-money-finance-currency-173623/', 'Pixabay, auteur : olenchic, licence Pixabay', NULL),
(4, 'DeLorean synthwave', 'vidéo', 'https://pixabay.com/videos/car-delorean-vintage-80s-synthwave-202825/', 'Pixabay, auteur : visual_laurence, licence Pixabay', NULL),
(5, 'Aurore boréale', 'image', 'https://pixabay.com/photos/christmas-background-aurora-1190254/', 'Pixabay, auteur : noel_bauza, licence Pixabay', NULL),
(6, 'Billets en euros', 'image', 'https://pixabay.com/photos/banknotes-currency-finance-euro-7850299/', 'Pixabay, auteur : fotoblend, licence Pixabay', NULL),
(7, 'Chaton mignon', 'image', 'https://pixabay.com/photos/cat-sad-cute-small-sweet-pet-3266673/', 'Pixabay, auteur : quangpraha, licence Pixabay', NULL),
(8, 'Coucher de soleil et palmiers', 'image', 'https://pixabay.com/photos/sunset-beach-palm-beach-sunset-1755732/', 'Pixabay, auteur : rujhan_basir, licence Pixabay', NULL),
(9, 'Happy music', 'musique', 'https://pixabay.com/music/happy-childrens-tunes-happy-happy-music-569345/', 'Pixabay, auteur : gr0za, licence Pixabay', NULL),
(10, 'Upbeat music', 'musique', 'https://pixabay.com/music/alternative-upbeat-upbeat-music-628248/', 'Pixabay, auteur : ikoliks_aj, licence Pixabay', NULL),
(11, 'Calm music', 'musique', 'https://pixabay.com/music/pop-calm-calm-music-579810/', 'Pixabay, auteur : andriih, licence Pixabay', NULL),
(12, 'Background calm', 'musique', 'https://pixabay.com/music/modern-classical-background-calm-585951/', 'Pixabay, auteur : velariomusic, licence Pixabay', NULL);

INSERT INTO Posseder (id_contenu, id_tag) VALUES
(1, 1),
(2, 14),
(3, 9),
(4, 2),
(5, 5),
(6, 9),
(7, 14),
(8, 1),
(9, 12),
(10, 8),
(11, 1),
(12, 5);