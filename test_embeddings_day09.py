
from studybuddy.kb import calculate_similarity

# Six test sentences
sentences = [
    "Large language models generate human-like text.",
    "LLMs are trained on huge amounts of text data.",
    "Generative AI can answer questions using language models.",
    "Cricket is a popular sport played with a bat and ball.",
    "The Earth revolves around the Sun.",
    "Cooking requires ingredients and different techniques."
]

print("\nDAY 9 - EMBEDDINGS AND COSINE SIMILARITY")
print("=" * 65)

# Generate embeddings and calculate similarity
scores = calculate_similarity(sentences)

print("\nSENTENCES:")
for i, sentence in enumerate(sentences, start=1):
    print(f"{i}. {sentence}")

print("\nCOSINE SIMILARITY TABLE")
print("-" * 65)

print(f"{'Pair':<15} {'Similarity Score':<20} {'Interpretation'}")
print("-" * 65)

for i in range(len(sentences)):
    for j in range(i + 1, len(sentences)):

        score = scores[i][j]

        if score >= 0.50:
            meaning = "More related"
        elif score >= 0.20:
            meaning = "Somewhat related"
        else:
            meaning = "Less related"

        print(
            f"{i + 1} vs {j + 1:<10} "
            f"{score:<20.4f} {meaning}"
        )

print("\nEmbedding and similarity experiment completed!")
