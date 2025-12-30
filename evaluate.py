import json
from main import results

with open("data/labels.json") as f:
    labels = json.load(f)

correct = 0

for l in labels:
    for username, score in results:
        if username == l["influencer"]:
            prediction = 1 if score > 0.5 else 0
            if prediction == l["label"]:
                correct += 1

accuracy = correct / len(labels)
print(f"Accuracy: {accuracy:.2f}")

def match_brand_with_influencers(brand, influencers):
    return results
