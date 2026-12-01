class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        res = []
        NumMapAlpha = {
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz",
        }

        def backtrack(i, substn):
            if len(substn) == len(digits):
                res.append(substn)
                return
            for c in NumMapAlpha[digits[i]]:
                backtrack(i+1, substn + c)

        if digits:
            backtrack(0, "")
            
        return res