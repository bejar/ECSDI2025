# -*- coding: utf-8 -*-
"""
File: AgentUtil

Created on 31/01/2014 9:31

Diferentes funciones comunes a los agentes implementados en ECSDI

@author: bejar

"""

import threading

from flask import request
from werkzeug.serving import make_server

__author__ = 'bejar'

# Referencia al servidor web en marcha en este proceso.
# Werkzeug >= 2.1 ya no expone una funcion de parada en el entorno de la peticion
_server = None


def run_server(app, host, port, threaded=True):
    """
    Arranca el servidor web de Flask guardando una referencia para poder pararlo

    :param app: aplicacion Flask
    :param host: host en el que escucha el servidor
    :param port: puerto en el que escucha el servidor
    :param threaded: si se atienden peticiones concurrentes
    """
    global _server
    _server = make_server(host, port, app, threaded=threaded)
    _server.serve_forever()


def shutdown_server():
    """
    Funcion que para el servidor web

    :raise RuntimeError:
    """
    if _server is not None:
        # La parada se hace en otro hilo para que la respuesta HTTP
        # llegue al cliente antes de que el servidor se detenga
        threading.Timer(0.5, _server.shutdown).start()
        return
    # Mecanismo antiguo, solo valido con Werkzeug < 2.1
    func = request.environ.get('werkzeug.server.shutdown')
    if func is None:
        raise RuntimeError('Not running with the Werkzeug Server')
    func()
