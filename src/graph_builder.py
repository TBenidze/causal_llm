import networkx as nx


def build_graph(triplets):
    """
    Build a simple directed causal graph from extracted triplets.

    Each triplet is expected to have:
        {
            "cause": "...",
            "relation": "...",
            "effect": "..."
        }

    Nodes represent causes/effects.
    Directed edges represent causal relations.
    """

    G = nx.DiGraph()

    for t in triplets:
        cause = t.get("cause")
        effect = t.get("effect")
        relation = t.get("relation", "causes")

        if not cause or not effect:
            continue

        cause = cause.strip()
        effect = effect.strip()
        relation = relation.strip() if relation else "causes"

        if cause == "" or effect == "":
            continue

        G.add_node(cause)
        G.add_node(effect)

        G.add_edge(
            cause,
            effect,
            relation=relation
        )

    return G