from collections import defaultdict
import heapq
class Twitter:

    def __init__(self):
        self.tweet_map = defaultdict(list) # key:userId, value:[count, tweetId]
        self.followee_map = defaultdict(set) #key:followerId, value:(followeeId)
        self.count = 0
        
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweet_map[userId].append([self.count, tweetId])
        self.count+=1
        
    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        max_heap = []
        self.followee_map[userId].add(userId)
        followees = self.followee_map[userId]
        for followee in followees:
            if followee in self.tweet_map:
                index = len(self.tweet_map[followee])-1
                count, tweet_id = self.tweet_map[followee][index]
                max_heap.append([count, tweet_id, followee, index-1])
        heapq.heapify_max(max_heap)
        while max_heap and len(res)<10:
            count, tweet_id, followee, index = heapq.heappop_max(max_heap)
            res.append(tweet_id)
            if index>=0:
                count, tweet_id = self.tweet_map[followee][index]
                heapq.heappush_max(max_heap,[count, tweet_id, followee, index-1])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followee_map[followerId].add(followeeId)
        
    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followee_map[followerId]:
            self.followee_map[followerId].remove(followeeId)