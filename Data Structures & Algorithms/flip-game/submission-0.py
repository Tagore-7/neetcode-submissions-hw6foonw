class Solution:
    def generatePossibleNextMoves(self, currentState: str) -> List[str]:
        res = []

        for i in range(len(currentState) - 1):
            if currentState[i] == "+" and currentState[i+1] == "+":
                next_state = currentState[:i] + "--" + currentState[i + 2:]
                res.append(next_state)

        return res
 
        
