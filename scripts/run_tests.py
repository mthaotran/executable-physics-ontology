import json
import os
from rdflib import Graph, URIRef, BNode, Literal, Namespace
from rdflib.namespace import RDF, XSD
from pyshacl import validate

# Namspaces
EX = Namespace("https://example.org/executable-physics-ontology#")

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # Paths
    ontology_path = os.path.join(base_dir, "ontology", "electromagnetism_ontology.ttl")
    shacl_path = os.path.join(base_dir, "constraints", "electromagnetism_constraints.shacl")
    context_path = os.path.join(base_dir, "context", "electromagnetism_context.jsonld")
    tests_path = os.path.join(base_dir, "tests", "validation_cases.json")

    # 1. Load Ontology & SHACL Shapes
    ontology_graph = Graph().parse(ontology_path, format="turtle")
    shacl_graph = Graph().parse(shacl_path, format="turtle")

    # 2. Load context and tests
    with open(context_path, "r", encoding="utf-8") as f:
        context = json.load(f)

    with open(tests_path, "r", encoding="utf-8") as f:
        test_cases = json.load(f)

    print("="*50)
    print("Starting SHACL Validation Tests...")
    print("="*50)

    for case in test_cases["cases"]:
        # Construct a data graph from the input case
        data_graph = Graph()
        
        # Adding the namespaces
        data_graph.bind("ex", EX)
        
        # Create a main entity for this test case
        entity_node = URIRef(f"https://example.org/tests/{case['id']}")
        
        input_data = case["input"]
        
        # Map class type
        if "type" in input_data:
            data_graph.add((entity_node, RDF.type, EX[input_data["type"]]))
            
        # Map shorthand properties to RDF based on SHACL expectations
        if "terminalCount" in input_data:
            c = input_data["terminalCount"]
            for _ in range(c):
                data_graph.add((entity_node, EX.hasTerminal, BNode()))
                
        if "numericValue" in input_data:
            # SHACL expects decimal, cast float to string for rdflib
            val_str = str(input_data["numericValue"])
            data_graph.add((entity_node, EX.numericValue, Literal(val_str, datatype=XSD.decimal)))
            
        if "unit" in input_data:
            data_graph.add((entity_node, EX.unit, Literal(input_data["unit"], datatype=XSD.string)))
            
        if "dimension" in input_data:
            data_graph.add((entity_node, EX.dimension, Literal(input_data["dimension"], datatype=XSD.string)))
            
        if "confidenceScore" in input_data:
            data_graph.add((entity_node, EX.confidenceScore, Literal(input_data["confidenceScore"], datatype=XSD.decimal)))
            
        if "connection" in input_data:
            data_graph.add((entity_node, EX.connection, Literal(input_data["connection"])))
            
        if "loopState" in input_data:
            data_graph.add((entity_node, EX.loopState, Literal(input_data["loopState"])))

        # Combine with ontology to ensure class inheritance (RDFS) works for validation
        combined_graph = data_graph + ontology_graph

        # 3. Validate
        conforms, results_graph, results_text = validate(
            combined_graph,
            shacl_graph=shacl_graph,
            ont_graph=None,
            inference='rdfs',  # Use RDFS to infer subClassOf relationships
            abort_on_first=False,
            meta_shacl=False,
            advanced=True,
            debug=False
        )
        
        # 4. Compare with expected
        expected_valid = (case["expected"] == "valid")
        
        if conforms == expected_valid:
            print(f"[ PASS ] {case['id']} (Expected: {case['expected']}, Actual: {'valid' if conforms else 'invalid'})")
        else:
            print(f"[ FAIL ] {case['id']} (Expected: {case['expected']}, Actual: {'valid' if conforms else 'invalid'})")
            print("--- Validation Details ---")
            print(results_text)
            print("--------------------------")

if __name__ == "__main__":
    main()
