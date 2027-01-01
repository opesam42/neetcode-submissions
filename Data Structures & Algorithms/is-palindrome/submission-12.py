import re

class Solution:
    @staticmethod
    def check_alnum(s):
        return bool((re.fullmatch( r"[A-Za-z0-9]", s )))

    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        print(ord("A"), ord("Z"), ord("a"), ord("z"), ord("0"), ord("9"))

        while left < right:
            # check if the char at the pointer is not a space or a non-alphanumeric char1[]
            # while left < len(s) and not s[left].isalnum():
            while left < len(s) and not self.check_alnum(s[left]):
                left += 1
            while right >= 0 and not self.check_alnum(s[right]):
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
