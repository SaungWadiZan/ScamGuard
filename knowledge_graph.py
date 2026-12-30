import networkx as nx
from pyvis.network import Network


TACTIC_MAPPING = {
    "urgency": "Psychological Pressure",
    "financial_request": "Financial Fraud",
    "personal_information": "Credential Theft",
    "suspicious_reward": "Fake Reward",
    "impersonation": "Identity Deception"
}


def build_knowledge_graph(detected_patterns):

    graph = nx.DiGraph()

    graph.add_node(
        "Scam Message",
        type="Message"
    )

    for pattern in detected_patterns:

        category = pattern["category"]
        keyword = pattern["keyword"]

        tactic = TACTIC_MAPPING.get(
            category,
            "Unknown Tactic"
        )

        graph.add_node(
            category,
            type="Indicator Category"
        )

        graph.add_node(
            keyword,
            type="Detected Keyword"
        )

        graph.add_node(
            tactic,
            type="Scam Tactic"
        )

        graph.add_edge(
            "Scam Message",
            category,
            relationship="contains"
        )

        graph.add_edge(
            category,
            keyword,
            relationship="matched"
        )

        graph.add_edge(
            category,
            tactic,
            relationship="indicates"
        )

    return graph


def visualize_graph(graph):

    network = Network(
        height="600px",
        width="100%",
        directed=True,
        bgcolor="#ffffff",
        font_color="#222222"
    )

    network.from_nx(graph)

    network.save_graph("knowledge_graph.html")

    return "knowledge_graph.html"
