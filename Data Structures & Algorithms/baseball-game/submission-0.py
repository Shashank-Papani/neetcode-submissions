class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        score = 0
        for i,v in enumerate(operations):
            if v not in ['+','D','C']:
                record.append(int(v))
                score += int(v)
            elif v == '+':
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
        
        return score



                
