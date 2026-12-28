from collections import defaultdict
import heapq

class Twitter:

    def __init__(self):
        self.followers = defaultdict(set)
        self.tweets = defaultdict(list)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([time, tweetId])
        self.time -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        self.followers[userId].add(userId)
        heap = []
        res = []
        index = len(self.tweets[follower]) - 1
        time, tweetId = self.tweets[follower][index]
        for follower in self.followers[userId]:
            heapq.append(heap, (time, tweetId, follower, index))
        heapq.heapify(heap)

        while len(res) < 10 and heap:
            time, tweetId, follower, index = heappop()
            res.append(tweetId)
            if index > 0:
                index -= 1
                next_time, next_tweetId = self.tweets[u][index]
                heapq.heappush(heap, (next_time, next_tweetId, u, index))



    def follow(self, followerId: int, followeeId: int) -> None:
        self.followers[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followers[followerId].discard(followeeId)
