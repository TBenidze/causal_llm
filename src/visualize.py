import matplotlib.pyplot as plt
import networkx as nx
import textwrap


def _wrap_label(label, width=16):
    return "\n".join(textwrap.wrap(str(label), width=width))


def _get_layout(G):
    try:
        A = nx.nx_agraph.to_agraph(G)
        A.graph_attr.update(rankdir="LR")
        A.node_attr.update(shape="box")
        A.edge_attr.update(arrowsize="0.8")
        return nx.nx_agraph.graphviz_layout(G, prog="dot", args="-Grankdir=LR")
    except Exception:
        return nx.spring_layout(G, seed=42, k=2.5)


def draw_graph(
    G,
    save_path=None,
    title="Sample extracted causal graph",
    max_edges=8,
    figsize=(13, 6)
):
    if G.number_of_edges() == 0:
        print("Graph is empty.")
        return

    edges_to_keep = list(G.edges(data=True))[:max_edges]

    H = nx.DiGraph()
    for u, v, d in edges_to_keep:
        H.add_edge(u, v, **d)

    pos = _get_layout(H)

    labels = {n: _wrap_label(n) for n in H.nodes()}

    plt.figure(figsize=figsize)

    nx.draw_networkx_nodes(
        H,
        pos,
        node_size=2600,
        node_color="white",
        edgecolors="black",
        linewidths=1.1
    )

    nx.draw_networkx_edges(
        H,
        pos,
        arrows=True,
        arrowsize=18,
        arrowstyle="-|>",
        width=1.4,
        edge_color="black"
    )

    nx.draw_networkx_labels(
        H,
        pos,
        labels=labels,
        font_size=8,
        font_family="sans-serif"
    )

    edge_labels = {
        (u, v): d.get("relation", "causes")
        for u, v, d in H.edges(data=True)
    }

    nx.draw_networkx_edge_labels(
        H,
        pos,
        edge_labels=edge_labels,
        font_size=7,
        font_family="sans-serif",
        label_pos=0.5
    )

    plt.title(title, fontsize=12)
    plt.axis("off")
    plt.tight_layout()

    if save_path:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()