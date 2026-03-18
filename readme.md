# Hovy

Hovy est une application de bureau moderne développée en **Python 3** avec **GTK4** et **Libadwaita**, elle est une app de lecteur vidéo offrant une fenêtre manipulable PIP qui s'affiche au-dessus des autres programme de l'espace bureau qui permet une lecture du media sans que la fenêtre disparaisse .

---

## Fonctionnalités

- Lire une vidéo youtub télécharger via son lien depuis la plateforme.
- Sortir la vidéo du lecteur principal sous forme de petite fenêtre flottante au dessus des autres programmes.
- Déplacer la fenêtre ou la redimentionner .


---

## Prérequis
- **Python 3.14** ou supérieur
- **GTK4**
- **Libadwaita**
- **PyGObject**
- **python-vlc**
- **yt-dlp**

Sur Fedora, tu peux installer les dépendances avec :

```bash
sudo dnf install python3-gobject gtk4 libadwaita