
def knapsack(parcels, capacity):

    n = len(parcels)

    # create DP table
    dp = [[0 for _ in range(capacity + 1)]
          for _ in range(n + 1)]

    # fill DP table
    for i in range(1, n + 1):

        weight = parcels[i - 1]["weight"]
        value = parcels[i - 1]["value"]

        for w in range(capacity + 1):

            # exclude the parcel
            dp[i][w] = dp[i - 1][w]

            # include the parcel if it fits
            if weight <= w:

                dp[i][w] = max(
                    dp[i][w],
                    value + dp[i - 1][w - weight]
                )

    # find selected parcels
    selected = []
    w = capacity

    for i in range(n, 0, -1):

        if dp[i][w] != dp[i - 1][w]:

            selected.append(parcels[i - 1])
            w -= parcels[i - 1]["weight"]

    selected.reverse()

    return selected, dp[n][capacity], dp
