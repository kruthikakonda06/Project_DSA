class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        m_p=prices[0]
        temp =0
        for i in range(len(prices)):
            if prices[i]<m_p:
                m_p=prices[i]
            p=prices[i]-m_p
            if p>temp:
                temp=p
        return temp
        

        