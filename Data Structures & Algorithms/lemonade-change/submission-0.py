class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        # greedily give the largest bill
        changes = defaultdict(int)
        units = [20, 10, 5]
        for bill in bills:
            change = bill - 5

            for unit in units:
                while change >= unit and changes[unit]:
                    change -= unit
                    changes[unit] -= 1

            if change > 0:
                return False
            
            changes[bill] += 1
        
        return True
