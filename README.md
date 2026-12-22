# Credit card fraud detection

A demo bank website that checks a customer's card payments for fraud, built with Django, MongoDB and scikit-learn.

Customers can register, add a card and make payments. On the admin page, the bank picks a customer, and a gradient boosting model looks at their latest payment, their recent spending and the shop's fraud history, and marks the account as normal or suspicious.

![The admin page with three test customers: one marked as normal, one as suspicious, and one not checked yet](docs/admin-page.png)

## How it works

The model takes the 15 inputs used in the [Fraud Detection Handbook](https://fraud-detection-handbook.github.io/fraud-detection-handbook/):

| input | where the site gets it |
|---|---|
| amount, weekend or not, night or not | the latest payment |
| number and average size of payments over 1, 7 and 30 days | the customer's payment history, counted back from the latest payment |
| number of payments and fraud risk at the shop's terminal over 1, 7 and 30 days | the history of the shop the customer picks, up to a week before the payment |

The model was trained on scaled inputs, so `fraud_check.py` first scales each payment in the same way.

## Where things are

| path | what it is |
|---|---|
| `Project/home/fraud_check.py` | the fraud check |
| `Project/home/shops.py` | five demo shops with made-up histories |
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

Register at http://127.0.0.1:8000/home/register/, sign in and make a payment. Then check the customer on the admin page, http://127.0.0.1:8000/home/admin/. To see a suspicious one, pay more than 219, or pay any amount at the phone shop, which has a lot of recent fraud.

## Known limits

- The model gets all 15 inputs, but it decides on two things only: the amount, and how much fraud there was at the shop before.
- It was trained on simulated payments, where fraud at a shop always ends after 28 days. So once about two thirds of a month's payments at a shop were fraud, it trusts that shop again, whatever the amount.
- The shops and their histories are made up, and payments on the site do not change them.
- This is a demo to run on your own computer. The admin page has no login, so only use made-up details.
