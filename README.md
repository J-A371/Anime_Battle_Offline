# **1 Installation** 

Avertissment 

Ce projet vise à prouver la faisabilité d’une éxecution locale de programmes flash, tels que Anime Battle, afin de démontrer la possibilité d’archivage et de restauration d’un secteur qui a déjà disparu une fois. Nous proposons ici d’étudier les différentes compétences nécessaires à ce projet allant de la compréhension du fonctionnement des jeux flash à l’amélioration de l’expérience utilisateur en passant par la corrections de bugs présents dans le jeu. Cette étude de jeux flash prend comme exemple Anime Battle 2.2 qui est une ancienne version du jeu. Depuis 2017 de nombreuses versions ont vu le jour dont la dernière est la version 4.3 sortie en 2020. 

En aucun cas cette étude n’a pour but de faire de la grande distribution de Anime Battle 2.2. Si vous souhaitez y jouer (nous vous le souhaitons), veuillez vous diriger vers des hébergeur possédant les droits de diffusion tel que Snokido ou encore Gameslol. Concernant l’archivage et l’éxecution de jeu flash à grande échelle, FlashPoint sera bien plus instinctif et utilisable que ce modeste projet. 

## **1.1 Dépendances :** 

- Il n’existe pas encore d’exécutables pour se passer des commandes `git` . Sur Windows on privilégiera l’installation de <u>`git`</u> `Bash` pour les uiliser. Où sous débian : 

- 1 `Debian$ sudo apt - get install git - all` 

- Les scrpits additionnels au contenu du jeu son écrit en Python3, il est nécessaire d’avoir une version à jour de Python. 

- 1 `Debian$ sudo apt install python3` 

- Flash Player nécessite l’installation de la bibliothèque `libgtk2.0-0` qui n’est plus fourni par défaut sur les versions récentes de Linux. 

- 1 `Debian$ sudo apt install libgtk2 .0-0` 

## **1.2 Windows & Linux** 

L’installation se fait ensuite par un clonage récursif du projet. Ensuite, à la première exécution, `START.py` s’occupe de décompresser les archives et de suprimer les fichiers inutiles. 

1 `$git clone --recursive https :// github.com/J-A371/ Anime_Battle_Offline` 

2 `$cd / Anime_Battle_Offline` 

3 `$python3 START.py` 

## **1.3 MacOS** 

- Système d’exploitation pris en charge par le script de démarrage. 

- Non-testé. 

Pour plus d'informations, veuillez consulter la documentation Anime_Battle_Offline.pdf
