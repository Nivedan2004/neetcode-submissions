class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        # Create a dictionary that automatically creates an empty
        # list whenever we access a key that does not exist.
        # This avoids having to manually create an empty list
        # for every new group of anagrams.
        res = defaultdict(list)

        # Go through every string in the input list.
        for s in strs:

            # Create an array of 26 zeros because there are
            # 26 lowercase English alphabets.
            # Each position represents a particular character.
            # a = index 0, b = index 1, c = index 2, etc.
            count = [0] * 26

            # Go through every character in the current string.
            for c in s:

                # ord() gives us the numerical value of a character.
                # ord("a") = 97, ord("b") = 98, ord("c") = 99.
                #
                # Subtracting ord("a") gives us the position
                # of the character in our count array.
                #
                # Example: ord("b") - ord("a") = 98 - 97 = 1.
                # Increment the count at that position by 1.
                count[ord(c) - ord("a")] += 1

            # Convert the count array into a tuple because
            # lists are mutable and cannot be dictionary keys.
            # A tuple of integers can be used as a dictionary key.
            #
            # Example: [1, 2, 0] becomes (1, 2, 0).
            # Using only 3 characters here for simplicity.
            #
            # Anagrams have the same character frequencies,
            # so they will produce the exact same tuple.
            #
            # If the key does not exist, defaultdict creates
            # an empty list and appends the current string.
            #
            # If the key already exists, append the current
            # string to the existing list.
            #
            # Example:
            # {(1, 2, 0): ["abb", "bab"]}
            res[tuple(count)].append(s)

        # We only need the grouped strings, not the tuple keys.
        # res.values() gives us all the dictionary values.
        # Convert them into a list and return it.
        #
        # Example output: [["abb", "bab"]]
        return list(res.values())


# Time Complexity: O(n * m)
# n = number of strings
# m = maximum length of a string (assuming m >= 1)
# We go through every character of every string.
# Creating and converting the 26-element array takes
# constant time because there are always 26 letters.

# Space Complexity: O(n)
# We store all n strings as references in the dictionary.
# Each frequency tuple contains only 26 elements.