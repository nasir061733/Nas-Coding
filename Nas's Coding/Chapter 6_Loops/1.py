bouquets_orders = ['Wedding Bouquets', 'Birthday Bouquets', 'Party Bouquet', 'Rose Bouquets']

finished_bouquets = []

while bouquets_orders:
    current_bouquet = bouquets_orders.pop()
    print("I'm working on your " + current_bouquet + " bouquet.")
    finished_bouquets.append(current_bouquet)

print("\n")

for bouquet in finished_bouquets:
    print("I made a " + bouquet + " bouquet.")
