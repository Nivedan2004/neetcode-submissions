class TimeMap:

    def __init__(self):
        # HashMap to store keys with their values and timestamps
        self.keyStore = {}

    def set(self, key: str, value: str, timestamp: int) -> None:

        # If the key doesn't exist, create an empty list for it
        if key not in self.keyStore:
            self.keyStore[key] = []

        # Store the value and its timestamp together
        # Example: {"alice": [["happy", 1], ["sad", 3]]}
        self.keyStore[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:

        # Default answer if no valid timestamp is found
        res = ""

        # Get the list of values and timestamps for the key
        # If the key doesn't exist, get an empty list
        values = self.keyStore.get(key, [])

        # Binary search because timestamps are already sorted
        l, r = 0, len(values) - 1

        while l <= r:
            m = (l + r) // 2

            # values[m][1] is the timestamp
            # values[m][0] is the stored value

            # If the middle timestamp is smaller than or equal
            # to the requested timestamp, it is a valid answer
            if values[m][1] <= timestamp:

                # Save the current valid answer
                res = values[m][0]

                # Search right to find a more recent valid value
                l = m + 1

            else:
                # Timestamp is too large, so search left
                r = m - 1

        # Return the latest valid value or an empty string
        return res