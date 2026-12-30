from detector import detect_scam
from knowledge_graph import build_knowledge_graph, visualize_graph

message = """
Your account is blocked! Act now.
Send money to verify your bank account.
"""

result = detect_scam(message)

graph = build_knowledge_graph(
    result["detected_patterns"]
)

print("Number of nodes:", graph.number_of_nodes())
print("Number of connections:", graph.number_of_edges())

file = visualize_graph(graph)

print("Graph saved:", file)
