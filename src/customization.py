"""Copyright 2023, 2026 Pierre Halipré

This file is part of Balade dans la clairière.

Balade dans la clairière is free software: you can redistribute it and/or
modify it under the terms of the GNU General Public License as published by the
Free Software Foundation, either version 3 of the License, or (at your option)
any later version.

Balade dans la clairière is distributed in the hope that it will be useful, but
WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or
FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more
details.

You should have received a copy of the GNU General Public License along with
Balade dans la clairière. If not, see <https://www.gnu.org/licenses/>.
"""

from dataclasses import dataclass
from tkinter import Canvas, NW, PhotoImage, Tk
from tkinter.filedialog import askopenfile
from tkinter.messagebox import askyesno, showerror, showinfo
from tkinter.ttk import Button, Entry, Label, LabelFrame
from pygame import error
from const import Const
from tool import Math, Pen

POPUP_QUESTION = "Voulez-vous personnaliser les personnages du jeu vidéo ?"

HELP_LABEL = (
    "Dans chaque cadre associé à un personnage du jeu vidéo :\n"
    "– le champ de texte :\n"
    "    – permet une saisie de nom de seize caractères maximum,\n"
    "    – accepte des caractères ASCII imprimables uniquement,\n"
    "    – peut rester vide pour ne pas personnaliser le nom ;\n"
    "– le bouton « Choisir » :\n"
    "    – ouvre une boîte de dialogue de sélection de fichier,\n"
    "    – permet un choix d’image au format BMP, JPEG ou PNG,\n"
    "    – devient « Annuler » après un choix d’image accepté ;\n"
    "– l’aperçu :\n"
    "    – soit affiche l’image choisie comme dans le jeu vidéo,\n"
    "    – soit reste vide pour ne pas personnaliser l’image ;\n"
    "– le bouton devenu « Annuler » :\n"
    "    – permet d’annuler le choix d’image en vidant l’aperçu,\n"
    "    – redevient « Choisir » après un clic dessus.\n"
    "\n"
    "Une boîte de dialogue d’erreur :\n"
    "– s’affiche en cas de :\n"
    "    – caractère refusé lors d’une saisie de nom,\n"
    "    – problème technique refusant un choix d’image ;\n"
    "– bloque l’interaction avec la fenêtre de personnalisation.\n"
    "\n"
    "Les noms et les images personnalisés :\n"
    "– sont appliqués au jeu vidéo en cours de chargement ;\n"
    "– ne sont pas conservés après la fermeture du jeu vidéo.\n"
    "\n"
    "Le bouton « Personnaliser » :\n"
    "– ferme la fenêtre de personnalisation ;\n"
    "– permet la reprise du chargement du jeu vidéo.\n"
    "\n"
    "Le bouton en forme de croix de la barre de titre :\n"
    "– ignore les noms et les images personnalisés ;\n"
    "– poursuit le chargement du jeu vidéo par défaut."
)

LABEL_WIDTH = 8
BUTTON_WIDTH = 16

NAME_WIDTH = 16
POPUP_ERROR_SIZE = "Seize caractères maximum."
POPUP_ERROR_ASCII = "Caractères ASCII imprimables uniquement."
NAME_LABEL = "Nom :"

IMAGE_TYPES_NAME = "Images"
IMAGE_TYPES_FILE = ".bmp .jpg .jpeg .png"
POPUP_ERROR_FORMAT = "Format BMP, JPEG ou PNG."
IMAGE_LABEL = "Image :"

THUMBNAIL_LABEL = "Aperçu :"

BUTTON_HELP = "Consulter l’aide"
BUTTON_CHOOSE = "Choisir"
BUTTON_CANCEL = "Annuler"
BUTTON_OK = "Personnaliser"


class Widget:
    def __init__(self, widget):
        self.widget = widget

    def set_position(self, i, j, i_span=1, j_span=1):
        self.widget.grid(row=i, column=j, rowspan=i_span, columnspan=j_span)
        self.widget.grid(padx=4, pady=4)

    def set_width(self, n_characters):
        self.widget.configure(width=n_characters)

    def set_height(self, n_characters):
        self.widget.configure(height=n_characters)

    def set_text(self, text):
        self.widget.configure(text=text)


class WidgetFrame(Widget):
    def __init__(self, text, frame):
        Widget.__init__(self, LabelFrame(master=frame))

        self.set_text(text)


class WidgetLabel(Widget):
    def __init__(self, text, frame):
        Widget.__init__(self, Label(master=frame))

        self.set_text(text)
        self.set_width(LABEL_WIDTH)


class WidgetEntry(Widget):
    def __init__(self, frame, window):
        Widget.__init__(self, Entry(master=frame))

        self.set_width(NAME_WIDTH)
        validate_command = (window.register(window.validate_name), "%P")
        self.widget.configure(validate="key", validatecommand=validate_command)

    def get_info(self):
        info = self.widget.get()

        if info == "":
            info = None
        else:
            pass

        return info


class WidgetButton(Widget):
    def __init__(self, frame):
        Widget.__init__(self, Button(master=frame))

        self.set_width(BUTTON_WIDTH)

    def set_command(self, text, command):
        self.set_text(text)
        self.widget.configure(command=command)


class WidgetThumbnail(Widget):
    def __init__(self, size, frame):
        Widget.__init__(self, Canvas(master=frame))

        self.set_width(size)
        self.set_height(size)

        self.size = size
        self.photo = ""
        self.path = None

        self.set_image(None)

    def set_image(self, path):
        self.photo = ""

        if path is not None:
            ppm = Pen.ppm(path, self.size, self.size)
            self.photo = PhotoImage(data=ppm, format="PPM")
        else:
            pass

        thickness = self.widget.cget("highlightthickness")
        point = (thickness, thickness)
        self.widget.create_image(point, image=self.photo, anchor=NW)
        self.path = path

    def get_info(self):
        return self.path


class Character(WidgetFrame):
    def __init__(self, kind, row, column, window):
        text = Const.text[kind][Const.language.french].capitalize()
        WidgetFrame.__init__(self, text, window)

        self.set_position(row, column)

        self.label_name = WidgetLabel(NAME_LABEL, self.widget)
        self.label_name.set_position(0, 0)

        self.name = WidgetEntry(self.widget, window)
        self.name.set_position(0, 1)

        self.label_image = WidgetLabel(IMAGE_LABEL, self.widget)
        self.label_image.set_position(1, 0)

        self.button = WidgetButton(self.widget)
        self.button.set_position(1, 1)
        self.change_button(BUTTON_CHOOSE, self.choose, window)

        self.label_thumbnail = WidgetLabel(THUMBNAIL_LABEL, self.widget)
        self.label_thumbnail.set_position(2, 0)

        height = self.label_thumbnail.widget.winfo_reqheight()
        pady = self.label_thumbnail.widget.grid_info().get("pady")
        size = 2 * height + pady
        self.thumbnail = WidgetThumbnail(size, self.widget)
        self.thumbnail.set_position(2, 1)

    def choose(self, window):
        if not window.is_busy():
            window.set_busy()
            path = PopUp.choose()

            if path is not None:
                try:
                    Pen.ppm(path, self.thumbnail.size, self.thumbnail.size)
                    self.change_button(BUTTON_CANCEL, self.cancel, window)
                except error:
                    PopUp.error(POPUP_ERROR_FORMAT)
                    path = None
            else:
                pass

            self.thumbnail.set_image(path)
            window.unset_busy()
        else:
            pass

    def cancel(self, window):
        if not window.is_busy():
            window.set_busy()
            self.change_button(BUTTON_CHOOSE, self.choose, window)
            self.thumbnail.set_image(None)
            window.unset_busy()
        else:
            pass

    def change_button(self, text, command, window):
        self.button.set_command(text, lambda: command(window))


class Window(Tk):
    def __init__(self):
        Tk.__init__(self)
        self.withdraw()
        self.protocol("WM_DELETE_WINDOW", self.command_close)
        self.title(Const.path.caption_text)
        self.iconbitmap(Math.path(Const.path.caption_icon))
        self.resizable(False, False)

        self.button_help = WidgetButton(self)
        self.button_help.set_position(0, 0, 1, 2)
        self.button_help.set_command(BUTTON_HELP, self.command_help)

        self.player = Character(Const.character.player, 1, 0, self)
        kind_enemy_to_catch = Const.character.enemy_to_catch
        self.enemy_to_catch = Character(kind_enemy_to_catch, 1, 1, self)
        kind_enemy_to_avoid = Const.character.enemy_to_avoid
        self.enemy_to_avoid = Character(kind_enemy_to_avoid, 2, 0, self)
        self.obstacle = Character(Const.character.obstacle, 2, 1, self)

        self.button_ok = WidgetButton(self)
        self.button_ok.set_position(3, 0, 1, 2)
        self.button_ok.set_command(BUTTON_OK, self.command_ok)

    def show(self):
        self.eval('tk::PlaceWindow . center')
        self.deiconify()
        self.mainloop()

    def has_name_error_ascii(self, text):
        result = False

        for character in text:
            if not 32 <= ord(character) <= 126:
                result = True
            else:
                pass

        return result

    def has_name_error_size(self, text):
        return len(text) > NAME_WIDTH

    def validate_name(self, text):
        valid = True
        self.set_busy()

        if self.has_name_error_size(text):
            valid = False
            PopUp.error(POPUP_ERROR_SIZE)
        elif self.has_name_error_ascii(text):
            valid = False
            PopUp.error(POPUP_ERROR_ASCII)
        else:
            pass

        self.unset_busy()

        return valid

    def command_help(self):
        if not self.is_busy():
            self.set_busy()
            PopUp.info(HELP_LABEL)
            self.unset_busy()
        else:
            pass

    def command_ok(self):
        if not self.is_busy():
            self.set_busy()
            self.set_infos()
            self.unset_busy()
            self.command_close()
        else:
            pass

    def command_close(self):
        self.destroy()

    def is_busy(self):
        return self.call("tk", "busy", "status", self) == 1

    def set_busy(self):
        self.call("tk", "busy", "hold", self)

    def unset_busy(self):
        self.call("tk", "busy", "forget", self)

    def set_infos(self):
        Customization.player.set_info(self.player)
        Customization.enemy_to_catch.set_info(self.enemy_to_catch)
        Customization.enemy_to_avoid.set_info(self.enemy_to_avoid)
        Customization.obstacle.set_info(self.obstacle)


class PopUp:
    @staticmethod
    def question(text):
        return askyesno(Const.path.caption_text, text)

    @staticmethod
    def info(text):
        showinfo(Const.path.caption_text, text)

    @staticmethod
    def error(text):
        showerror(Const.path.caption_text, text)

    @staticmethod
    def choose():
        file_types = {(IMAGE_TYPES_NAME, IMAGE_TYPES_FILE)}
        file = askopenfile(filetypes=file_types)
        path = None

        if file is not None:
            path = file.name
            file.close()
        else:
            pass

        return path


@dataclass
class Info(dict):
    def __init__(self):
        self.name = None
        self.path = None

    def set_info(self, character):
        self.name = character.name.get_info()
        self.path = character.thumbnail.get_info()


@dataclass
class Customization:
    player = Info()
    enemy_to_catch = Info()
    enemy_to_avoid = Info()
    obstacle = Info()

    @staticmethod
    def fill_infos():
        window = Window()

        if PopUp.question(POPUP_QUESTION):
            window.show()
        else:
            window.destroy()
