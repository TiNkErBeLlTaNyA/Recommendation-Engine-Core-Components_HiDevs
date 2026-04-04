class CandidateGenerator:
    def __init__(self, user_data, item_data):
        self.user_data = user_data   # {user: [items]}
        self.item_data = item_data   # {item: [tags]}

    # Items liked by similar users
    def collaborative_candidates(self, user_id):
        if user_id not in self.user_data:
            return []

        user_items = set(self.user_data[user_id])
        candidates = set()

        for user, items in self.user_data.items():
            if user != user_id:
                if user_items & set(items):
                    candidates.update(items)

        return list(candidates - user_items)

    # Items similar to user's interests
    def content_based_candidates(self, user_id):
        if user_id not in self.user_data:
            return []

        user_items = self.user_data[user_id]
        user_tags = set()

        for item in user_items:
            user_tags.update(self.item_data.get(item, []))

        candidates = []
        for item, tags in self.item_data.items():
            if item not in user_items and user_tags & set(tags):
                candidates.append(item)

        return candidates

    # Most popular items
    def popularity_candidates(self):
        count = {}
        for items in self.user_data.values():
            for item in items:
                count[item] = count.get(item, 0) + 1

        return sorted(count, key=count.get, reverse=True)

    # Combine all methods
    def hybrid_candidates(self, user_id):
        return list(set(
            self.collaborative_candidates(user_id) +
            self.content_based_candidates(user_id) +
            self.popularity_candidates()
        ))