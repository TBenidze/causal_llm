from src.preprocess import preprocess
from src.llm_extractor import extract
from src.postprocess import clean_triplet
from src.graph_builder import build_graph
from src.visualize import draw_graph
from src.text_extractor import extract_text
from src.evaluate import evaluate, load_gold

text = extract_text("data/raw/sample.txt")  # pdf/docx/txt

sentences = preprocess(text)

candidates = sentences
print(f"Found {len(candidates)} candidate sentences")

triplets = []
for s in candidates:
    t = extract(s)
    t = clean_triplet(t)

    if t:
        triplets.append(t)

G = build_graph(triplets)

print("Nodes:", G.number_of_nodes())
print("Edges:", G.number_of_edges())

# draw_graph(
#     G,
#     save_path="sample_causal_graph.png",
#     title="Sample extracted causal graph",
#     max_edges=8
# )

gold = load_gold("data/processed/gold.json")

precision, recall, f1 = evaluate(triplets, gold)

print("\n=== EVALUATION ===")
print("Precision:", precision)
print("Recall:", recall)
print("F1:", f1)