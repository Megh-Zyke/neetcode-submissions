class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        first = 0 
        last = len(numbers) - 1

        targetSum = numbers[first] + numbers[last]

        if targetSum == target:
            return [first+1, last+1]
        
        while targetSum != target: 
            if targetSum > target:
                last -=1 
                targetSum = numbers[first] + numbers[last]
            elif targetSum < target: 
                first+=1 
                targetSum = numbers[first] + numbers[last]

            
        return [first+1 , last+1]