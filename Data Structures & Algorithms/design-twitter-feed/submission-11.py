from collections import defaultdict
import heapq
class Twitter:
    def __init__(self):
        self.tweet = defaultdict(list)
        self.following = defaultdict(set)
        self.count = 0
    def postTweet(self, userId, tweetId):
        self.tweet[userId].append([self.count, tweetId])
        self.count+=1
    def getNewsFeed(self, userId):
        res = []
        max_heap = []
        self.following[userId].add(userId)
        followers = self.following[userId]
        for follower in followers:
            if follower in self.tweet:
                index = len(self.tweet[follower])-1
                count, tweetId = self.tweet[follower][index]
                max_heap.append([count, tweetId, follower, index-1])
        heapq.heapify_max(max_heap)
        while len(res)<10 and max_heap:
            count, tweetId, follower, index = heapq.heappop_max(max_heap)
            res.append(tweetId)
            if index>=0:
                count, tweetId = self.tweet[follower][index]
                heapq.heappush_max(max_heap, [count, tweetId, follower, index-1])
        return res
    def follow(self, followerId, followeeId):
        self.following[followerId].add(followeeId)
    def unfollow(self, followerId, followeeId):
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)