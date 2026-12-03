class TimeMap:

    def __init__(self):
        self.key_store = {}
    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.key_store:
            keystore_value = self.key_store[key]
            keystore_value.append((timestamp, value))
            self.key_store[key] = keystore_value
        else:
            keystore_value = [(timestamp, value)]
            self.key_store[key] = keystore_value

    def search_element(self, target:int, keystore_values: list[tuple[int, str]]) -> int:
        left = 0
        right = len(keystore_values)-1
        target_found = -1
        while left<=right:
            mid = (left+right)//2
            if keystore_values[mid][0] <= target:
                target_found = mid
                left=mid+1
            else:
                right=mid-1
        return target_found

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.key_store:
            return ""
        else:
            keystore_value = self.key_store[key]
            target_index = self.search_element(timestamp, keystore_value)
            if target_index == -1:
                return ""
            else:
                return keystore_value[target_index][1]
