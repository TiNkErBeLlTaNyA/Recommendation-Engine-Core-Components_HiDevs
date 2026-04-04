class RecommendationScorer:
    def __init__(self):
        self.scorers = []

    # Add scoring function
    def add_scorer(self, name, func, weight):
        self.scorers.append((name, func, weight))

    # Score a single item
    def calculate_score(self, user_id, item_id, context):
        total = 0
        weight_sum = 0

        for name, func, weight in self.scorers:
            score = func(user_id, item_id, context)
            total += score * weight
            weight_sum += weight

        return total / weight_sum if weight_sum != 0 else 0

    # Rank candidates
    def rank_candidates(self, user_id, candidates, context, limit=5):
        scored = []

        for item in candidates:
            score = self.calculate_score(user_id, item, context)
            scored.append((item, score))

        scored.sort(key=lambda x: x[1], reverse=True)
        return scored[:limit]