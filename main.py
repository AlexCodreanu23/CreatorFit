import json
from nlp.preprocess import clean_text
from nlp.ner import extract_entities
from nlp.embeddings import embed_text, aggregate_embeddings
from scoring.score import compute_similarity, final_score
from nlp.topics import extract_topics
from analysis.explain import explain_influencer

with open("data/brands.json") as f:
    brands = json.load(f)

with open("data/influencers.json") as f:
    influencers = json.load(f)

brand = brands[0]
brand_vec = embed_text(clean_text(brand["description"]))

results = []

for infl in influencers:
    posts = [clean_text(p) for p in infl["posts"]]
    infl_vec = aggregate_embeddings(posts)

    similarity = compute_similarity(brand_vec, infl_vec)

    entities = extract_entities(posts)
    competitor_mentions = sum(
        1 for ent, _ in entities if ent.lower() in brand["avoid"]
    )

    score = final_score(similarity, competitor_mentions)

    topics = extract_topics(posts)
    strengths, weaknesses = explain_influencer(
        similarity, topics, competitor_mentions
    )

    results.append({
        "username": infl["username"],
        "score": float(score),
        "topics": topics,
        "strengths": strengths,
        "weaknesses": weaknesses
    })


results.sort(key=lambda x: x["score"], reverse=True)

print("\n=== RANKING + EXPLICATII ===")

for i, r in enumerate(results, 1):
    print(f"\n{i}. @{r['username']} | score: {r['score']:.2f}")
    print("   Despre ce vorbeste:", ", ".join(r["topics"]))
    print("   Puncte tari:", "; ".join(r["strengths"]))
    print("   Puncte slabe:", "; ".join(r["weaknesses"]) if r["weaknesses"] else "none")
