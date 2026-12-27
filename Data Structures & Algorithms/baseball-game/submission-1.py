class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        score = 0
        for v in operations:
            if v == '+':
                if len(record) >= 2:
                    new_val = record[-1] + record[-2]
                    record.append(new_val)
                    score += int(new_val)
            elif v == 'D':
                D = record[-1]
                D = D*2
                record.append(D)
                score += int(D)
            elif v == 'C':
                if len(record) > 0:
                    C = record.pop()
                    score = score - int(C)
            else:
                record.append(int(v))
                score += int(v)
        
        return score



                
