class TrieNode:
    def __init__(self):
        # Hashmap to store the children of the current node
        self.children = {}

        # Tells us whether a complete word ends at this node
        self.endOfWord = False


class PrefixTree:

    def __init__(self):
        # Create an empty root node to start the tree
        self.root = TrieNode()


    def insert(self, word: str) -> None:
        # Always start from the root
        cur = self.root

        # Go through each character of the word
        for c in word:

            # If the character doesn't exist, create a new node
            if c not in cur.children:
                cur.children[c] = TrieNode()

            # Move to the node of that character
            cur = cur.children[c]

        # All characters have been inserted
        # Mark the last node as the end of a complete word
        cur.endOfWord = True


    def search(self, word: str) -> bool:
        # Always start from the root
        cur = self.root

        # Go through each character of the word
        for c in word:

            # If any character is missing, the word doesn't exist
            if c not in cur.children:
                return False

            # Move to the next character's node
            cur = cur.children[c]

        # Characters existing doesn't mean the word was inserted
        # Check whether this node marks the end of a complete word
        return cur.endOfWord


    def startsWith(self, prefix: str) -> bool:
        # Always start from the root
        cur = self.root

        # Go through each character of the prefix
        for c in prefix:

            # If any character is missing, the prefix doesn't exist
            if c not in cur.children:
                return False

            # Move to the next character's node
            cur = cur.children[c]

        # All characters of the prefix exist
        # No need to check endOfWord
        return True