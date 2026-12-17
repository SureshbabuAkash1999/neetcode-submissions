from collections import defaultdict
import heapq
class Twitter:
    def __init__(self):
        self.tweetMap = defaultdict(list)
        self.followMap = defaultdict(set)
        self.count = 0
    def postTweet(self, userId, tweetId):
        self.tweetMap[userId].append([self.count, tweetId])
        self.count+=1
    def getNewsFeed(self, userId):
        #add user to followee for user
        counter=0
        res = []
        max_heap = []
        self.followMap[userId].add(userId)
        # get all the followees from the follow map using the userId
        followees = self.followMap[userId]
        for followee in followees:
            if followee in self.tweetMap:
                index = len(self.tweetMap[followee])-1
                counter, tweetId = self.tweetMap[followee][index]
                max_heap.append([counter, tweetId, followee, index-1])
        heapq.heapify_max(max_heap)
        # append result and add the other tweets of followee
        while len(res)<10 and max_heap:
            counter, tweetId, followee, index = heapq.heappop_max(max_heap)
            res.append(tweetId)
            if index>=0:
                counter, tweetId = self.tweetMap[followee][index]
                heapq.heappush_max(max_heap, [counter, tweetId, followee, index-1])
        return res

    def follow(self, followerId, followeeId):
        self.followMap[followerId].add(followeeId)
    def unfollow(self, followerId, followeeId):
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
