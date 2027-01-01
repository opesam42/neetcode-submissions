class Solution:
    def isPalindrome(self, s: str) -> bool:
        s1 = ( s.lower() ).replace(" ","")
        
        left = 0
        right = len(s1) - 1

        print(s1)

        if left == right:
            return True

        while left < right:
            # check if the char at the pointer is not a space or a non-alphanumeric char1[]
            while left < len(s1) and not s1[left].isalnum():
                left += 1
            while right >= 0 and not s1[right].isalnum():
                right -= 1
            # if not s1[left].isalnum():
            #     left += 1
            #     continue
            # if not s1[right].isalnum():
            #     right -= 1


            if right < left:
                return True

            if s1[left] != s1[right]:
                return False
            
            left += 1
            right -= 1

        return True
