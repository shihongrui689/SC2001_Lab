def BottomUpKnapsack(C, weights, profits):
    n = len(weights)
    # C is the capacity of knapsack
    # n is number of different types of objects
    # weights is weight array
    # profits is profit array

    # In this problem, there are unlimited supplies of objects
    # so the dictionary is degenerated to 1 dimensional 
    # without considering decreasing the number of objects
    P = [0] * (C + 1)

    for c in range (min(weights), C + 1):  # Bottom up from minmum object weight to capacity C
        for i in range (n):     # Scan over all objects and find maximum profit
            if weights[i] <= c:
                # Iterate the maximum value of prpfit[c]        
                P[c] = max(P[c], profits[i] + P[c - weights[i]])

    return P[C]
# Time complexity: O(nC)
# Space complexity: O(C)


if __name__ == "__main__":

    # (2)
    C0 = 15
    w0 = [4, 5, 8]
    p0 = [7, 6, 9]
    
    #(4)a
    C1 = 16
    w1 = [4, 5, 8]
    p1 = [7, 6, 9]

    # (4)b
    C2 = 12
    w2 = [5, 6, 7]
    p2 = [7, 6, 9]

    print("P(15) =", BottomUpKnapsack(C0, w0, p0))
    print("P(16) =", BottomUpKnapsack(C1, w1, p1))
    print("P(12) =", BottomUpKnapsack(C2, w2, p2))



