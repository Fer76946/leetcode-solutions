class Solution:
    def confusingNumber(self, n: int) -> bool:
        rotation = []
        inversion = {"0":"0", "1":"1", "8":"8", "6":"9", "9":"6"}

        for ch in str(n):
            if ch not in inversion:
                return False

            rotation.append(inversion[ch])
        
        rotation = "".join(rotation)

        return int(rotation[::-1]) != n