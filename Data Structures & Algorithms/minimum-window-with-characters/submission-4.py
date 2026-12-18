class Solution:
    def minWindow(self, s: str, t: str) -> str:
        t_occurences = defaultdict(int)

        for c in t:
            t_occurences[c] += 1
        
        dc_occurences = t_occurences.copy()
        letter_set = set(t)
        
        l = 0
        r = 0

        res = ""
        letters_left = len(t)

        while (l < len(s) and r < len(s)):
            # print(t_occurences)
            # print(l)
            # print(r)
            # changed = False
            # if (t_occurences[s[l]] > 0):
                # r = l
            while (r < len(s) and letters_left > 0):
                if (s[r] in t_occurences):
                    if (t_occurences[s[r]] > 0):
                        letters_left -= 1

                    t_occurences[s[r]] -= 1
                    # changed = True
                
                r += 1
            # print(t_occurences)
            if (letters_left == 0):
                # move l until we arrive at a letter that is in s
                while (l < len(s)):
                    if (s[l] in t_occurences and t_occurences[s[l]] < 0):
                        # is a letter
                        t_occurences[s[l]] += 1
                        l += 1
                    elif (s[l] not in letter_set):
                        l += 1
                    else:
                        break
                
                # found a possible substring
                cur_ss = s[l : r]
                # print("considering: " + cur_ss)
                if (res == "" or len(cur_ss) < len(res)):
                    # print(f"updated: {cur_ss}; l: {l}; r: {r}")
                    res = cur_ss
            # if (changed):
            #     t_occurences = dc_occurences.copy()
            #     changed = False

            t_occurences[s[l]] += 1
            if (t_occurences[s[l]] > 0):
                
                letters_left += 1
            l += 1
        
        return res