class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded = []
        for s in strs:
            encoded.append(str(len(s))+"#"+s)
        encoded_string = "".join(encoded)

        return (encoded_string)
        

    def decode(self, s: str) -> List[str]:
        i=0
        l=0
        decoded = []
        while (len(s)>0):
            if s[i]=="#": 
                l = int(s[:i])
                decoded_string = s[i+1:i+l+1]
                s = s[i+l+1:]
                i = 0
                decoded.append(decoded_string)
            i +=1
        
        return decoded

