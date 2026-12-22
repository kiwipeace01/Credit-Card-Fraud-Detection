# The shops a customer can pay at. Their histories are made up: a real bank would
# count them from its own records.
#
# For each shop, the number of payments and of confirmed frauds over 1, 7 and 30 days.
# These days end a week before the customer's payment, because it takes a while to
# find out that a payment was fraud. The training data was made in the same way.
SHOPS = {
    1: {'name': 'Bakery', 'payments': {1: 2, 7: 8, 30: 31}, 'frauds': {1: 0, 7: 0, 30: 0}},
    2: {'name': 'Bookshop', 'payments': {1: 1, 7: 6, 30: 28}, 'frauds': {1: 0, 7: 0, 30: 0}},
    3: {'name': 'Supermarket', 'payments': {1: 3, 7: 11, 30: 42}, 'frauds': {1: 0, 7: 0, 30: 1}},
    4: {'name': 'Petrol station', 'payments': {1: 1, 7: 7, 30: 30}, 'frauds': {1: 0, 7: 2, 30: 4}},
    5: {'name': 'Phone shop', 'payments': {1: 1, 7: 7, 30: 29}, 'frauds': {1: 1, 7: 7, 30: 13}},
}
