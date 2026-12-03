class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        d_cars:dict = {}
        stack = []
        for index, pos in enumerate(position):
            d_cars[pos] = speed[index]
        position = sorted(position)
        for pos in reversed(position):
            time = (target-pos)/d_cars[pos]
            if not stack or time>stack[-1]:
                stack.append(time)
        return len(stack)
target=10
position=[1,4]
speed=[3,2]
a = Solution()
print(a.carFleet(target=target, position=position, speed=speed))