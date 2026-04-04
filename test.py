from similarity import SimilarityCalculator
from candidate_gen import CandidateGenerator
from scorer import RecommendationScorer
from evaluator import RecommendationEvaluator

# Sample data
user_data = {
    "u1": ["i1", "i2"],
    "u2": ["i2", "i3"],
    "u3": ["i3", "i4"]
}

item_data = {
    "i1": ["action"],
    "i2": ["comedy"],
    "i3": ["action"],
    "i4": ["drama"]
}

# --- Similarity ---
sim = SimilarityCalculator()
print("Cosine:", sim.cosine_similarity([1, 0], [1, 1]))
print("Jaccard:", sim.jaccard_similarity({"a", "b"}, {"b", "c"}))

# --- Candidate Generation ---
cg = CandidateGenerator(user_data, item_data)
candidates = cg.hybrid_candidates("u1")
print("Candidates:", candidates)

# --- Scoring ---
def simple_score(user, item, context):
    return 1 if item in context["popular"] else 0.5

scorer = RecommendationScorer()
scorer.add_scorer("popularity", simple_score, 1)

ranked = scorer.rank_candidates("u1", candidates, {"popular": ["i3", "i4"]})
print("Ranked:", ranked)

# --- Evaluation ---
evaluator = RecommendationEvaluator()
recs = [item for item, _ in ranked]
relevant = ["i3", "i4"]

print("Evaluation:", evaluator.evaluate(recs, relevant, 3))