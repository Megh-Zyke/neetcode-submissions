class Solution:

  def minWindow(self, s: str, t: str) -> str:
    if not s or not t:
      return ""

    countsT = {}
    for ch in t:
      countsT[ch] = countsT.get(ch, 0) + 1

    required = len(countsT)
    formed = 0
    countsS = {}

    l = 0
    best_len = float("inf")
    best_bounds = (0, 0)

    for r, ch in enumerate(s):
      countsS[ch] = countsS.get(ch, 0) + 1

      if ch in countsT and countsS[ch] == countsT[ch]:
        formed += 1

      while l <= r and formed == required:
        window_len = r - l + 1
        if window_len < best_len:
          best_len = window_len
          best_bounds = (l, r)

        left_ch = s[l]
        countsS[left_ch] -= 1
        if left_ch in countsT and countsS[left_ch] < countsT[left_ch]:
          formed -= 1

        l += 1

    return "" if best_len == float("inf") else s[best_bounds[0] : best_bounds[1] + 1]