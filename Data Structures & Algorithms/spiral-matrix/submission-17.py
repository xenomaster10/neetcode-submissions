class Solution:        
    
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        l, r = 0, len(matrix[0]) - 1
        t, b = 0, len(matrix) - 1
        sol=[]
        while l <= r and t <= b:
            # top row
            for i in range(l,r+1):
                sol.append(matrix[t][i])
            t += 1
            #right column
            for i in range(t,b+1):
                sol.append(matrix[i][r])
            r-=1
            #bottom row
            if t>=b:
                break
            for i in range(r,l-1,-1):
                sol.append(matrix[b][i])
            b-=1
            #left column
            if l>=r:
                break
            for i in range(b,t-1,-1):
                sol.append(matrix[i][l])
            l+=1

            

        
        return sol