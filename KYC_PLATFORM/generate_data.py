import pandas as pd
import random
import os

from faker import Faker
from PIL import Image
from PIL import ImageDraw

fake = Faker()

os.makedirs("data/pan_images", exist_ok=True)

print("Starting dataset generation...")

customer_data = []
bank_data = []
risk_data = []
fraud_data = []
txn_data = []

for customer_id in range(1,101):

    name = fake.name().upper()

    pan = (
        ''.join(random.choices("ABCDEFGHIJKLMNOPQRSTUVWXYZ",k=5))
        +
        ''.join(random.choices("0123456789",k=4))
        +
        random.choice("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    )

    dob = fake.date_of_birth(
        minimum_age=20,
        maximum_age=60
    ).strftime("%d/%m/%Y")

    mobile = str(
        random.randint(
            9000000000,
            9999999999
        )
    )

    occupation = random.choice([
        "SALARIED",
        "BUSINESS",
        "STUDENT"
    ])

    image_path = (
        f"data/pan_images/PAN_{customer_id}.png"
    )

    img = Image.new(
        "RGB",
        (700,400),
        color="white"
    )

    draw = ImageDraw.Draw(img)

    draw.text(
        (20,20),
        "INCOME TAX DEPARTMENT",
        fill="black"
    )

    draw.text(
        (20,100),
        f"NAME : {name}",
        fill="black"
    )

    draw.text(
        (20,150),
        f"DOB : {dob}",
        fill="black"
    )

    draw.text(
        (20,200),
        f"PAN : {pan}",
        fill="black"
    )

    img.save(image_path)

    customer_data.append({

        "customer_id":customer_id,
        "submitted_name":name,
        "submitted_pan":pan,
        "submitted_dob":dob,
        "mobile":mobile,
        "occupation":occupation,
        "pan_image_path":image_path
    })

    bank_data.append({

        "customer_id":customer_id,
        "name":name,
        "pan":pan,
        "dob":dob,
        "mobile":mobile,
        "occupation":occupation,
        "annual_income":
            random.randint(
                300000,
                2000000
            ),
        "account_type":
            random.choice(
                ["Savings","Current"]
            )
    })

    risk_data.append({

        "customer_id":customer_id,
        "pep":random.choice(
            ["Y","N","N"]
        ),
        "sanctioned":random.choice(
            ["Y","N","N","N"]
        ),
        "high_risk_country":
            random.choice(
                ["Y","N","N"]
            )
    })

    fraud_data.append({

        "customer_id":customer_id,
        "multiple_pan_flag":
            random.choice(
                ["Y","N","N"]
            ),
        "duplicate_mobile_flag":
            random.choice(
                ["Y","N","N"]
            ),
        "suspicious_activity_flag":
            random.choice(
                ["Y","N","N"]
            )
    })

    for i in range(10):

        txn_data.append({

            "txn_id":
                f"T{customer_id}{i}",

            "customer_id":
                customer_id,

            "amount":
                random.randint(
                    1000,
                    100000
                ),

            "txn_type":
                random.choice(
                    ["CREDIT","DEBIT"]
                )
        })

pd.DataFrame(
    customer_data
).to_csv(
    "data/customer_kyc_submission.csv",
    index=False
)

pd.DataFrame(
    bank_data
).to_csv(
    "data/bank_customer_master.csv",
    index=False
)

pd.DataFrame(
    risk_data
).to_csv(
    "data/risk_master.csv",
    index=False
)

pd.DataFrame(
    fraud_data
).to_csv(
    "data/fraud_signals.csv",
    index=False
)

pd.DataFrame(
    txn_data
).to_csv(
    "data/transactions.csv",
    index=False
)

print("Dataset Created Successfully")