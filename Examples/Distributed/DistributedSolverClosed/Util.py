"""
.. module:: Util.py

Util.py
******

:Description: Util.py

    Different Auxiliary functions used for different purposes

:Authors:
    bejar

:Version: 

:Date:  23/02/2021
"""
import socket
import time

import requests
from pif import get_public_ip

__author__ = 'bejar'

def gethostname():
    try:
        return socket.gethostbyaddr(get_public_ip())[0]
    except Exception:
        return socket.gethostname()


def send_retry(address, params, timeout=5, delay=1, max_tries=60):
    """
    Envia un GET reintentando mientras el servicio no este disponible

    :param address: URL del servicio
    :param params: parametros de la peticion
    :param timeout: timeout de cada intento
    :param delay: espera entre intentos
    :param max_tries: numero maximo de intentos
    :return: respuesta del servicio
    """
    for _ in range(max_tries):
        try:
            return requests.get(address, params=params, timeout=timeout)
        except (requests.ConnectionError, requests.Timeout):
            time.sleep(delay)
    raise requests.ConnectionError(f'Servicio no disponible: {address}')
