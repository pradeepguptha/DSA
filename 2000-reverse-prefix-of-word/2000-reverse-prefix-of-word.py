class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        ans = ""
        stack =  []
        count = 0 
        if ch not in word :
            return word 
        for i in range(len(word)):
            if word[i] == ch :
                stack.append(word[i])
                count+=1
                while stack :
                    val = stack.pop()
                    ans += val 
                break 
            
            else :
                stack.append(word[i])
                count +=1 

        return ans+word[count:]

        
                