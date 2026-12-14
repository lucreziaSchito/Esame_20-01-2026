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

    def handle_connected_artists(self, e):
        pass


