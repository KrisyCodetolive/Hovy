import gi
gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")
from gi.repository import Gtk, Adw

# Initialisation de Libadwaita
Adw.init()

class MyApp(Gtk.Application):
    def __init__(self):
        super().__init__(application_id="com.example.HovyApp")

    def do_activate(self):
        # Crée la fenêtre moderne
        win = Adw.ApplicationWindow(application=self)
        win.set_title("Fenêtre Moderne")
        win.set_default_size(400, 300)

        # Exemple de contenu : vertical box avec un label et un bouton
        box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=10)
        box.set_margin_top(20)
        box.set_margin_bottom(20)
        box.set_margin_start(20)
        box.set_margin_end(20)

        label = Gtk.Label(label="Bienvenue dans ta fenêtre moderne !")
        button = Gtk.Button(label="Fermer")
        button.connect("clicked", lambda w: win.close())  # bouton pour fermer la fenêtre

        box.append(label)
        box.append(button)
        win.set_content(box)

        # Affiche la fenêtre moderne
        win.present()

# Lancer l'application
app = MyApp()
app.run()