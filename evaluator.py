class RecommendationEvaluator:
    # Precision@k
    def precision_at_k(self, recs, relevant, k):
        if not recs or not relevant:
            return 0.0
        
        recs_k = recs[:k]
        hits = sum(1 for r in recs_k if r in relevant)
        return hits / k

    # Simple evaluation
    def evaluate(self, recs, relevant, k):
        return {
            "precision": self.precision_at_k(recs, relevant, k)
        }