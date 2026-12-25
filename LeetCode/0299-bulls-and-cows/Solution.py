class Solution:
    def getHint(self, secret: str, guess: str) -> str:
        freq_1 = {}
        freq_2 = {}

        cows = 0
        bulls = 0

        for i in range(len(secret)):
            if secret[i] == guess[i]:
                bulls += 1
            else:
                freq_1[secret[i]] = freq_1.get(secret[i],0) + 1
                freq_2[guess[i]] = freq_2.get(guess[i],0) + 1

        for digit in freq_1:
            cows += min(freq_1[digit] , freq_2.get(digit,0))

        return str(bulls) + "A" + str(cows) + "B"