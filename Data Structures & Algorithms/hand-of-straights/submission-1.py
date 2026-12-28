from collections import defaultdict

class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        hand.sort()
        hashmap = defaultdict(int)
        for val in hand:
            hashmap[val]+=1
        for val in hand:
            if hashmap[val] == 0:
                continue
            for i in range(groupSize):
                if hashmap[val+i] == 0:
                    return False
                hashmap[val+i] -= 1
                
        return True
        
        
