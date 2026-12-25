class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        max_val = -1
        max_arr = []

        for i in range(len(arr)-1, -1, -1):
            max_arr.append(max_val)
            if arr[i] > max_val:
                max_val = arr[i]

        max_arr.reverse()

        return max_arr

        