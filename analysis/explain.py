def explain_influencer(similarity, topics, competitor_mentions):
    strengths = []
    weaknesses = []

    if similarity >= 0.6:
        strengths.append("continut foarte relevant pentru brand")
    elif similarity >= 0.45:
        strengths.append("continut partial relevant pentru brand")
    else:
        weaknesses.append("continut slab aliniat cu brandul")

    if competitor_mentions == 0:
        strengths.append("nu mentioneaza competitori")
    else:
        weaknesses.append("mentionari de competitori")

    if topics:
        strengths.append(f"subiecte dominante: {', '.join(topics)}")

    return strengths, weaknesses