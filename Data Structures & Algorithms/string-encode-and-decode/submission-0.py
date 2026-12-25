class Solution:

    def encode(self, strs: List[str]) -> str:
        hash = ""
        for s in strs:
            hash = hash + str(len(s)) + "#" + s
        return hash

    def decode(self, s: str) -> List[str]:

        decode = []
        ptr = 0
        while ptr < len(s):
            j=ptr
            while s[j] != "#":
                j += 1
                # s[0:1]=>length=3
            length = int(s[ptr:j])
            # result.append(s[2:5])
            # j=1 so 1+1=2 
            decode.append(s[j+1:j+1+length])
            #i = 1 + 1 + 3
            # i = 5
            ptr=j+1+length
        return decode