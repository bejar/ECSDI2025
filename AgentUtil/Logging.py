"""
.. module:: Logging

Logging
******

:Description: Logging

    Configura un logger para poder registrar la actividad de un programa por salida
    estandar o fichero

    crear el logger con:

    logger = config_logger(level=1)

    registrar eventos con:

    logger.info('alguna informacion %s %s', var1, var2)
    logger.debug('esta variable vale %d', var)
    logger.warning('alguna cosa va mal')
    logger.error('esto no funciona')

    Detalles en https://docs.python.org/3/howto/logging.html

:Authors:
    bejar

:Version: 

:Date:  01/04/2015
"""

import logging

__author__ = 'bejar'

def config_logger(level=0, file=None):
    """
    Configure the logging of a program
    Log is written in stdio, alternatively also in a file

    :param level: If level is 0 only errors are logged, else all is logged
    :param file: Log is written in a file,
    :return:
    """
    # Logging configuration
    logger = logging.getLogger('log')
    if level == 0:
        logger.setLevel(logging.ERROR)
    else:
        logger.setLevel(logging.INFO)

    # Evita duplicar la salida si se llama mas de una vez
    for handler in logger.handlers[:]:
        logger.removeHandler(handler)

    formatter = logging.Formatter('[%(asctime)-15s] - %(filename)s - %(levelname)s - %(message)s')

    console = logging.StreamHandler()
    if level == 0:
        console.setLevel(logging.ERROR)
    else:
        console.setLevel(logging.INFO)
    console.setFormatter(formatter)
    logger.addHandler(console)

    if file is not None:
        fhandler = logging.FileHandler(file + '.log', mode='w')
        fhandler.setFormatter(formatter)
        logger.addHandler(fhandler)

    # El logger ya tiene sus propios handlers
    logger.propagate = False
    return logger