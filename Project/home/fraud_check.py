import pickle
from datetime import datetime, timedelta
from pathlib import Path

import pandas as pd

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
}


def is_suspicious(transactions):
    """Check the latest of a customer's payments with the model."""
    payments = sorted(
        (datetime.strptime(t['TX_DATETIME'], '%Y-%m-%d %H:%M:%S'), float(t['TX_AMOUNT']))
        for t in transactions
    )
    date, amount = payments[-1]

    inputs = {
        'TX_AMOUNT': amount,
        'TX_DURING_WEEKEND': int(date.weekday() >= 5),
        'TX_DURING_NIGHT': int(date.hour <= 6),
    }

    # The number and the average amount of payments in the 1, 7 and 30 days up to this one
    for days in (1, 7, 30):
        recent = [a for d, a in payments if d > date - timedelta(days=days)]
        inputs[f'CUSTOMER_ID_NB_TX_{days}DAY_WINDOW'] = len(recent)
        inputs[f'CUSTOMER_ID_AVG_AMOUNT_{days}DAY_WINDOW'] = sum(recent) / len(recent)

    # The site has no data about the shops, so their inputs stay at 0, the average after scaling
    scaled = dict.fromkeys(model.feature_names_in_, 0)
    for name, value in inputs.items():
        average, spread = SCALING[name]
        scaled[name] = (value - average) / spread

    return model.predict(pd.DataFrame([scaled]))[0] == 1
