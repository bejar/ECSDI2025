# -*- coding: utf-8 -*-
"""
File: SPARQLQueries

Created on 01/02/2014 11:32

Ejemplo de queries SPARQL en DBPedia

Requiere mirarse la ontologia de DBPedia y los atributos/relaciones que
tienen definidos

@author: bejar

"""
__author__ = 'javier'

from SPARQLWrapper import SPARQLWrapper, JSON, RDFXML

from AgentUtil.SPARQLPoints import DBPEDIA

# Configuramos el SPARQL de wikipedia
sparql = SPARQLWrapper(DBPEDIA)
sparql.setTimeout(30)

# Obtenemos tods los tipos asignados a barcelona
# Si hacemos una query obtenemos un objeto de tipo answerset
# que contiene las vinculaciones de las variables de la query
sparql.setQuery("""
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
    SELECT  DISTINCT ?val
    WHERE { <http://dbpedia.org/resource/Barcelona> rdf:type  ?val.
          }
    LIMIT 1000
""")

# Los SELECT no siempre retornan un grafo RDF valido, por lo que es mas seguro obtener
# la informacion como JSON
sparql.setReturnFormat(JSON)

# Obtenemos los resultados como diccionario python
# (convert() consume la respuesta, asi que solo se puede llamar una vez)
resdic = sparql.query().convert()

print('Clases a las que pertenece la URI de Barcelona')
for res in resdic['results']['bindings']:
    print(res['val']['value'])


print('\n\n Clases a las que pertenece la URI de Barcelona (del diccionario python')
# En el resultado ['head']['vars'] tiene las variables de la query y ['results'][bindings'] las vinculaciones
# Debemos comprobar que hay en los diferentes resultados
var_names = resdic['head']['vars']
for res in resdic['results']['bindings']:
    for v in var_names:
        print(v, ':', res.get(v))



# Si queremos obtener el resultado como un grafo RDF que podamos manipular hemos de usar
# La consulta CONSTRUCT indicando como se construira el grafo a partir de los resultado
sparql.setQuery("""
    PREFIX rdfs: <http://www.w3.org/2000/01/rdf-schema#>
    PREFIX rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#>
    CONSTRUCT {<http://dbpedia.org/resource/Barcelona> rdf:type ?val}
    WHERE { <http://dbpedia.org/resource/Barcelona> rdf:type  ?val.
          }
    LIMIT 1000
""")

# Obtenemos los resultado en formato RDF que ya es un Graph() de RDFLib
sparql.setReturnFormat(RDFXML)
resgraph = sparql.query().convert()

# Resultado en N3
print('\n\n Clases a las que pertenece la URI de Barcelona (como grafo RDF')
print(resgraph.serialize(format='turtle'))

# Obtenemos todos los predicados

print('\n\n Clases a las que pertenece la URI de Barcelona (recorriendo las tripletas)')
for _, _, p in resgraph:
    print(p)
