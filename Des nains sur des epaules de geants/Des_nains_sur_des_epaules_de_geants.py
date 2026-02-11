import sys
import math

def solve():

    relations = {}  
    
    n = int(input()) 
    for i in range(n):
        x, y = [int(j) for j in input().split()]
  
        if x not in relations:
            relations[x] = []
        relations[x].append(y)

        if y not in relations:
            relations[y] = []

    memo = {}  

    def compute_longest_chain(person_id):
        if person_id in memo:
            return memo[person_id]
        
        if not relations[person_id]:
            memo[person_id] = 1
            return 1

        max_child_depth = 0
        for influenced_person in relations[person_id]:
            depth = compute_longest_chain(influenced_person)
            if depth > max_child_depth:
                max_child_depth = depth
        
        memo[person_id] = 1 + max_child_depth
        return memo[person_id]

    longest_path = 0
    
    for person in relations.keys():
        path_length = compute_longest_chain(person)
        if path_length > longest_path:
            longest_path = path_length

    print(longest_path)

if __name__ == "__main__":
    solve()


