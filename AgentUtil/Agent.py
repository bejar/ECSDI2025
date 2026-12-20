"""
.. module:: Agent

Agent
******

:Description: Agent
  Clase para guardar los atributos de un agente

"""

from dataclasses import dataclass

__author__ = 'bejar'


@dataclass
class Agent:
    name: str
    uri: str
    address: str
    stop: str
