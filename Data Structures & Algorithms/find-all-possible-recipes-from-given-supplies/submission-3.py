from collections import defaultdict, deque
class Solution:
    def findAllRecipes(self, recipes: List[str], ingredients: List[List[str]], supplies: List[str]) -> List[str]:
        degree = defaultdict(int)
        adj = defaultdict(list)
        queue = deque()
        out = []
        for recipe, ingredient in zip(recipes, ingredients):
            for ing in ingredient:
                degree[recipe] += 1
                adj[ing].append(recipe)
        for supply in supplies:
            queue.append(supply)
        while queue:
            item = queue.popleft()
            for neighbor in adj[item]:
                degree[neighbor] -=1
                if degree[neighbor] == 0:
                    queue.append(neighbor)
                    out.append(neighbor)
        return out




