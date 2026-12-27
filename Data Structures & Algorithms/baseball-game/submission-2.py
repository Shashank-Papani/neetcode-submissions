class Solution:
    def calPoints(self, operations: List[str]) -> int:
        record = []
        
        for v in operations:
            if v == '+':
                new_val = record[-1] + record[-2]
                record.append(new_val)
                    
            elif v == 'D':
                D = record[-1]
                record.append(D*2)
                
            elif v == 'C':
                C = record.pop()

            else:
                record.append(int(v))
        
        return sum(record)



                
