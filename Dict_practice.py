prices={
    "pen":10,
    "notebook":45,
    "eraser": 5
}
print("notebook Cost:",prices["notebook"])
prices["pencil"]=8
prices["pen"]=12
print("after updates",prices)
print("products",prices.keys())
print("Number of products", len(prices))