import pickle
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd

from .shops import SHOPS

with open(Path(__file__).with_name('model_pickle2'), 'rb') as f:
    model = pickle.load(f)

# The model was trained on scaled inputs: (value - average) / spread.
# These are the average and the spread of each input in its training data,
# which is one week of simulated payments from the Fraud Detection Handbook.
SCALING = {
    'TX_AMOUNT': (53.5728, 42.1611),
    'TX_DURING_WEEKEND': (0.2830, 0.4504),
    'TX_DURING_NIGHT': (0.1736, 0.3788),
    'CUSTOMER_ID_NB_TX_1DAY_WINDOW': (3.5651, 1.8417),
    'CUSTOMER_ID_AVG_AMOUNT_1DAY_WINDOW': (53.5994, 34.9774),
    'CUSTOMER_ID_NB_TX_7DAY_WINDOW': (18.9385, 7.7190),
    'CUSTOMER_ID_AVG_AMOUNT_7DAY_WINDOW': (53.6168, 30.5208),
    'CUSTOMER_ID_NB_TX_30DAY_WINDOW': (77.9421, 28.9569),
    'CUSTOMER_ID_AVG_AMOUNT_30DAY_WINDOW': (53.6496, 29.3376),
    'TERMINAL_ID_NB_TX_1DAY_WINDOW': (0.9997, 1.0207),
    'TERMINAL_ID_RISK_1DAY_WINDOW': (0.0052, 0.0691),
    'TERMINAL_ID_NB_TX_7DAY_WINDOW': (6.9889, 2.9937),
    'TERMINAL_ID_RISK_7DAY_WINDOW': (0.0090, 0.0760),
    'TERMINAL_ID_NB_TX_30DAY_WINDOW': (30.0056, 8.2630),
    'TERMINAL_ID_RISK_30DAY_WINDOW': (0.0089, 0.0603),
}


def is_suspicious(transactions):
    """Check the latest of a customer's payments with the model."""
    payments = sorted(
        (datetime.strptime(t['TX_DATETIME'], '%Y-%m-%d %H:%M:%S'), float(t['TX_AMOUNT']), t['TX_TERMINAL_ID'])
        for t in transactions
    )
    date, amount, shop_number = payments[-1]
    shop = SHOPS[shop_number]

    inputs = {
        'TX_AMOUNT': amount,
        'TX_DURING_WEEKEND': int(date.weekday() >= 5),
        'TX_DURING_NIGHT': int(date.hour <= 6),
    }

    for days in (1, 7, 30):
        # The number and the average amount of the customer's payments in the days up to this one
        recent = [a for d, a, _ in payments if d > date - timedelta(days=days)]
        inputs[f'CUSTOMER_ID_NB_TX_{days}DAY_WINDOW'] = len(recent)
        inputs[f'CUSTOMER_ID_AVG_AMOUNT_{days}DAY_WINDOW'] = sum(recent) / len(recent)

        # The number of payments at the shop, and the share of them that was fraud
        count = shop['payments'][days]
        inputs[f'TERMINAL_ID_NB_TX_{days}DAY_WINDOW'] = count
        inputs[f'TERMINAL_ID_RISK_{days}DAY_WINDOW'] = shop['frauds'][days] / count if count else 0

    scaled = {name: (inputs[name] - average) / spread for name, (average, spread) in SCALING.items()}
    return model.predict(pd.DataFrame([scaled], columns=model.feature_names_in_))[0] == 1
