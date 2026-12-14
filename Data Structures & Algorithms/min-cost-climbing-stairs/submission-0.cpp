class Solution {
public:
    int minCostClimbingStairs(vector<int>& cost) {
        vector<int> dp(cost.size() + 2);
        dp[0] = 0;
        dp[1] = 0;
        for (int i = 0; i < cost.size(); ++i) {
            int cand1 = cost[i] + dp[i];
            int cand2 = cost[i] + dp[i + 1];
            dp[i + 2] = std::min(cand1, cand2);
        }

        int cand1 = dp[dp.size() - 1];
        int cand2 = dp[dp.size() - 2];


        // for (int i : dp) {
        //     std::cout << i << std::endl;
        // }


        return std::min(cand1, cand2);
    }
};
