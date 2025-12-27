import heapq


def min_cost(cables):
    if not cables:
        return 0

    heapq.heapify(cables)

    total_cost = 0

    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        cost = first + second
        total_cost += cost

        heapq.heappush(cables, cost)

    return total_cost


# Test
cables = [8, 4, 6, 2]
print("Cable lengths:", cables)
cost = min_cost(cables)
print("Minimal cost of merging the cables:", cost)
