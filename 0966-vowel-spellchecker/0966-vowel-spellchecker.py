class Solution(object):
    def spellchecker(self, wordlist, queries):
        """
        :type wordlist: List[str]
        :type queries: List[str]
        :rtype: List[str]
        """
        def mask_vowels(word):
            return "".join('*' if c in 'aeiou' else c for c in word.lower())
        
        # 1. Exact matches (case-sensitive)
        exact_words = set(wordlist)
        
        # 2. Case-insensitive matches (keep first occurrence)
        case_map = {}
        
        # 3. Vowel-error matches (keep first occurrence)
        vowel_map = {}
        
        for word in wordlist:
            low = word.lower()
            if low not in case_map:
                case_map[low] = word
                
            masked = mask_vowels(word)
            if masked not in vowel_map:
                vowel_map[masked] = word
        
        res = []
        for q in queries:
            if q in exact_words:
                res.append(q)
            elif q.lower() in case_map:
                res.append(case_map[q.lower()])
            else:
                masked_q = mask_vowels(q)
                res.append(vowel_map.get(masked_q, ""))
                
        return res