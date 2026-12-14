import flet as ft
from UI.view import View
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        if self._view.txtNumAlbumMin.value == "" :
            self._view.show_alert("Inserire un numero di album adeguato (intero maggiore di zero)")
        grafo = self._model.build_graph(self._view.txtNumAlbumMin.value)
        print(grafo) ##
        self._view.ddArtist.disabled = False
        self._fill_dropdown(self._view.txtNumAlbumMin.value)
        self._view.btnArtistsConnected.disabled = False
        self._view.update_page()

    def _fill_dropdown(self, valore):
        """Popola il dropdown """
        self._view.ddArtist.options.clear()

        nodes = self._model.load_artists_with_min_albums(valore)
        if nodes is not None:
            for a in nodes:
                # key = id (come stringa), text = nome mostrato
                self._view.ddArtist.options.append(ft.dropdown.Option(key=str(a.id), text=a.name))

        self._view.ddArtist.update()

    def handle_connected_artists(self, e):
        if self._view.ddArtist.value is None:
            self._view.show_alert("Selezionare un artista prima di proseguire")



