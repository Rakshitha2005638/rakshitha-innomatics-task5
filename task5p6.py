def premium_crop_filter(prices):
    premium = []
    
    for price in prices:
        if price > 2000:
            premium.append(price)
    
    print("Premium Crops:", premium)

# Example
premium_crop_filter([1500, 2500, 1800, 3200])