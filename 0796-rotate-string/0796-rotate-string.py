class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(s)!=len(goal):
            return False 
        compare =  s + s 
        if goal in compare :
            return True
        else:
            return False 




        