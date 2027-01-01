class Solution:
    def isPalindrome(self, s: str) -> bool:       
        left = 0
        right = len(s) - 1

        while left < right:
            # check if the char at the pointer is not a space or a non-alphanumeric char1[]
            while left < len(s) and not s[left].isalnum():
                left += 1
            while right >= 0 and not s[right].isalnum():
                right -= 1
            # if not s1[left].isalnum():
            #     left += 1
            #     continue
            # if not s1[right].isalnum():
            #     right -= 1


            if right < left:
                return True

            if s[left].lower() != s[right].lower():
                return False
            
            left += 1
            right -= 1

        return True
