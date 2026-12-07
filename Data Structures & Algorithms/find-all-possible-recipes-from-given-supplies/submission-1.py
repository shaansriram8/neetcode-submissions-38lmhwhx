from collections import deque, defaultdict
class Solution:
    def findAllRecipes(self, recipes: List[str], ingredients: List[List[str]], supplies: List[str]) -> List[str]:
        res= []
        degree = defaultdict(int)
        adj = defaultdict(list)

        queue = deque()

        for ing, recipe in zip(ingredients, recipes):
            degree[recipe] = len(ing) #number of dependenices per recipe
            for part in ing:
                adj[part].append(recipe) #for each ingredient, which recipes "care"

        for supply in supplies:
            queue.append(supply)

        while queue:
            thing = queue.popleft()
            for neighbor in adj[thing]:
                degree[neighbor] -=1
                if degree[neighbor] == 0:
                    res.append(neighbor)
                    queue.append(neighbor)
        return res
        
        



