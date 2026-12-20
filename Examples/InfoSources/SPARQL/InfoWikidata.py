# -*- coding: utf-8 -*-
"""
File: infoWikidata.py

Created on 01/02/2014 11:32

Ejemplo de queries SPARQL con filtro geografico en Wikidata

El servicio LinkedGeoData, usado originalmente en este ejemplo, ya no
esta disponible, asi que la consulta se hace contra Wikidata.

@author: bejar

Requiere mirarse la ontologia de Wikidata y los atributos/relaciones que
tienen definidos (https://www.wikidata.org/wiki/Wikidata:SPARQL_query_service)

Consulta de ejemplo: restaurantes (wd:Q11707) en un radio de 400 metros
alrededor del punto long 2.16, lat 41.4 (Barcelona)
"""

from SPARQLWrapper import SPARQLWrapper, JSON
from AgentUtil.SPARQLPoints import WIKIDATA

__author__ = 'javier'

sparql = SPARQLWrapper(WIKIDATA)
sparql.setTimeout(30)
# Wikidata exige un User-Agent con una direccion de contacto real
sparql.agent = 'ECSDI-teaching-example/1.0 (https://www.upc.edu)'

# Restaurantes que estan alrededor de 400m de long 2.16, lat 41.4
sparql.setQuery("""
  PREFIX wd: <http://www.wikidata.org/entity/>
  PREFIX wdt: <http://www.wikidata.org/prop/direct/>
  PREFIX geo: <http://www.opengis.net/ont/geosparql#>
  PREFIX bd: <http://www.bigdata.com/rdf#>
  PREFIX wikibase: <http://wikiba.se/ontology#>

  Select ?place ?placeLabel ?coord
  WHERE {
      # Servicio de busqueda geografica de Wikidata: el radio va en kilometros
      SERVICE wikibase:around {
        ?place wdt:P625 ?coord .
        bd:serviceParam wikibase:center "Point(2.16 41.4)"^^geo:wktLiteral .
        bd:serviceParam wikibase:radius "0.4" .
      }
      # Restringimos a restaurantes (y subclases)
      ?place wdt:P31/wdt:P279* wd:Q11707 .
      # Etiquetas legibles de los resultados
      SERVICE wikibase:label { bd:serviceParam wikibase:language "es,en,ca". }
  }
  LIMIT 100
  """)
sparql.setReturnFormat(JSON)
results = sparql.query().convert()
var_names = results['head']['vars']
for res in results['results']['bindings']:
    for v in var_names:
        print(v, ':', res.get(v))
