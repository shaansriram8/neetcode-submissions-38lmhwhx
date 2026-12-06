from collections import deque, defaultdict
class Solution:
    def findAllRecipes(self, recipes: List[str], ingredients: List[List[str]], supplies: List[str]) -> List[str]:
        #soup -> water, beans
        #dinner -> soup, rice
        res = []
        queue = deque()
        adj = defaultdict(list)

        degree = defaultdict(int)
        for recipe, ing in zip(recipes, ingredients):
            degree[recipe] = len(ing) #tells us how many dependencies each recipe has
            for each in ing: #adjacency list to tell us whos waiting on what
                adj[each].append(recipe)

        for supply in supplies:
            queue.append(supply)

        while queue:
            item = queue.popleft()
            for recipe in adj[item]:
                degree[recipe] -=1
                if degree[recipe] == 0:
                    res.append(recipe)
                    queue.append(recipe)
        return res
        

        
        

