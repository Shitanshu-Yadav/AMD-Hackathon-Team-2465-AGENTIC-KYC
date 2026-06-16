import pandas as pd
import random
import os

os.makedirs("data", exist_ok=True)

cities = [
    "Mumbai",
    "Pune",
    "Delhi",
    "Bangalore",
    "Hyderabad"
]

occupations = [
    "Engineer",
    "Teacher",
    "Doctor",
    "Tester",
    "Manager"
]

customers = []

for i in range(1,101):

    customers.append({
        "customer_id":f"C{i:04d}",
        "name":f"Customer_{i}",
        "pan":f"PAN{i:05d}",
        "aadhaar":str(100000000000+i),
        "address":random.choice(cities),
        "occupation":random.choice(occupations),
        "annual_income":random.randint(300000,2500000),
        "account_balance":random.randint(10000,1000000)
    })

customers_df = pd.DataFrame(customers)

customers_df.to_csv(
    "data/bank_customers.csv",
    index=False
)

kyc = []

for idx,row in customers_df.iterrows():

    submitted_name = row["name"]

    if idx < 10:
        submitted_name = f"Mismatch_{idx}"

    kyc.append({

        "request_id":f"KYC{idx+1:04d}",
        "customer_id":row["customer_id"],
        "submitted_name":submitted_name,
        "submitted_pan":row["pan"],
        "submitted_aadhaar":row["aadhaar"],
        "submitted_address":row["address"]

    })

pd.DataFrame(kyc).to_csv(
    "data/kyc_submissions.csv",
    index=False
)

transactions = []

counter = 1

for customer in customers_df["customer_id"]:

    for _ in range(5):

        transactions.append({

            "txn_id":f"T{counter:05d}",
            "customer_id":customer,
            "txn_type":random.choice(
                ["CREDIT","DEBIT"]
            ),
            "amount":random.randint(
                1000,
                100000
            )

        })

        counter += 1

pd.DataFrame(transactions).to_csv(
    "data/transactions.csv",
    index=False
)

pd.DataFrame({

    "name":[
        "Customer_5",
        "Customer_25",
        "Customer_50"
    ]

}).to_csv(
    "data/sanction_list.csv",
    index=False
)

print("Data Generated Successfully")