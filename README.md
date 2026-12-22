# Credit card fraud detection

A demo bank website that checks a customer's card payments for fraud, built with Django, MongoDB and scikit-learn.

Customers can register, add a card and make payments. On the admin page, the bank picks a customer, and a gradient boosting model looks at their latest payment and recent spending and marks the account as normal or suspicious.

![The admin page after a check, with one test customer marked as suspicious](docs/admin-page.png)

## How it works

The model takes the 15 inputs used in the [Fraud Detection Handbook](https://fraud-detection-handbook.github.io/fraud-detection-handbook/):

| input | where the site gets it |
|---|---|
| amount, weekend or not, night or not | the latest payment |
| number and average size of payments over 1, 7 and 30 days | the customer's payment history |
| number of payments and fraud risk at the shop's terminal over 1, 7 and 30 days | random values, because the demo does not track terminals |

## Where things are

| path | what it is |
|---|---|
| `Project/home/views.py` | registration, payments and the fraud check |
| `Project/home/templates` | the pages |
| `Project/home/model_pickle2` | the trained model (the training code is not included) |

## Run it

Needs Python 3.9, and MongoDB running on its default port.

The path to `model_pickle2` in `Project/home/views.py` points to a folder on my old laptop, so change it first. Then:

```bash
pip install "django==3.2.*" "djongo==1.3.6" "pymongo==3.12.3" "scikit-learn==1.0.*" "pandas==1.4.*" "numpy==1.22.*"
cd Project
python manage.py runserver
```

Register at http://127.0.0.1:8000/home/register/. The admin page is at http://127.0.0.1:8000/home/admin/.

## Known limits

- The model was trained on scaled amounts but the site passes the raw amount, so it marks any payment above about 4 as suspicious.
- The 1, 7 and 30 day windows are counted from fixed dates in November and December 2021, not from the day of the payment.
- The check fails for a customer who has not made a payment yet.
- Passwords are stored as plain text, so only use made-up details.
