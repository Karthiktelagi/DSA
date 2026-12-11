class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # pref[i]: earliest index in t matching s[0..i], or m if impossible
        pref = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j == m:
                break
            pref[i] = j
            j += 1

        # Already a subsequence with 0 replacements
        if pref[n - 1] < m:
            return True

        # suff[i]: latest index in t matching s[i..n-1], or -1 if impossible
        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            suff[i] = j
            j -= 1

        # Try replacing s[i] with a wildcard
        for i in range(n):
            left = -1 if i == 0 else pref[i - 1]
            right = m if i == n - 1 else suff[i + 1]
            if left + 1 < right:
                return True

        return False