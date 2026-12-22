# Credit card fraud detection

A demo bank website that checks a customer's card payments for fraud, built with Django, MongoDB and scikit-learn.

Customers can register, add a card and make payments. On the admin page, the bank picks a customer, and a gradient boosting model looks at their latest payment and recent spending and marks the account as normal or suspicious.

![The admin page with three test customers: one marked as normal, one as suspicious, and one not checked yet](docs/admin-page.png)

## How it works

The model takes the 15 inputs used in the [Fraud Detection Handbook](https://fraud-detection-handbook.github.io/fraud-detection-handbook/):

| input | where the site gets it |
|---|---|
| amount, weekend or not, night or not | the latest payment |
| number and average size of payments over 1, 7 and 30 days | the customer's payment history, counted back from the latest payment |
| number of payments and fraud risk at the shop's terminal over 1, 7 and 30 days | set to average, because the demo has no data about shops |

The model was trained on scaled inputs, so `fraud_check.py` first scales each payment in the same way.

## Where things are

| path | what it is |
|---|---|
| `Project/home/fraud_check.py` | the fraud check |
| `Project/home/views.py` | registration, payments and the admin page |
| `Project/home/templates` | the pages |
| `Project/home/model_pickle2` | the trained model (the training code is not included) |

## Run it

Needs Python 3.9 or 3.10, and MongoDB running on its default port.

```bash
pip install -r requirements.txt
cd Project
python manage.py runserver
```

Register at http://127.0.0.1:8000/home/register/. The admin page is at http://127.0.0.1:8000/home/admin/.

## Known limits

- The model decides on two things only: the amount, and how much fraud there was at the shop before. The demo has no shop data, so it marks payments above about 219 as suspicious.
- This is a demo to run on your own computer. The admin page has no login, so only use made-up details.
