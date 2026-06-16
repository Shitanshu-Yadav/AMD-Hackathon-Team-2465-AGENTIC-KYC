# generate_data.py

# ```python
import os
import random
import string
from datetime import datetime, timedelta

import pandas as pd
from faker import Faker
from PIL import Image, ImageDraw, ImageFont

# ---------------------------------------------------
# CONFIG
# ---------------------------------------------------

NUM_CUSTOMERS = 100

fake = Faker("en_IN")

DATA_DIR = "data"
PAN_DIR = os.path.join(DATA_DIR, "pan_images")

os.makedirs(DATA_DIR, exist_ok=True)
os.makedirs(PAN_DIR, exist_ok=True)

# ---------------------------------------------------
# PAN GENERATOR
# ---------------------------------------------------

def generate_pan():
    letters = ''.join(random.choices(string.ascii_uppercase, k=5))
    digits = ''.join(random.choices(string.digits, k=4))
    last = random.choice(string.ascii_uppercase)

    return f"{letters}{digits}{last}"

# ---------------------------------------------------
# PAN IMAGE GENERATOR
# ---------------------------------------------------

def create_pan_image(
    customer_id,
    name,
    father_name,
    dob,
    pan_number
):

    img = Image.new(
        "RGB",
        (1000, 600),
        (240, 245, 255)
    )

    draw = ImageDraw.Draw(img)

    try:
        title_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
            30
        )

        text_font = ImageFont.truetype(
            "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
            24
        )

    except:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()

    draw.text(
        (30, 20),
        "INCOME TAX DEPARTMENT",
        fill="black",
        font=title_font
    )

    draw.text(
        (30, 70),
        "GOVERNMENT OF INDIA",
        fill="black",
        font=title_font
    )

    draw.text(
        (30, 170),
        f"NAME : {name}",
        fill="black",
        font=text_font
    )

    draw.text(
        (30, 240),
        f"FATHER : {father_name}",
        fill="black",
        font=text_font
    )

    draw.text(
        (30, 310),
        f"DOB : {dob}",
        fill="black",
        font=text_font
    )

    draw.text(
        (30, 400),
        f"PAN : {pan_number}",
        fill="blue",
        font=title_font
    )

    image_path = os.path.join(
        PAN_DIR,
        f"PAN_{customer_id:03d}.png"
    )

    img.save(image_path)

    return image_path

# ---------------------------------------------------
# DATA STORAGE
# ---------------------------------------------------

bank_master = []
kyc_submission = []
transactions = []
risk_master = []
fraud_master = []


txn_id = 1000

# ---------------------------------------------------
# CUSTOMER LOOP
# ---------------------------------------------------

for customer_id in range(1, NUM_CUSTOMERS + 1):

    name = fake.name().upper()

    father_name = fake.name_male().upper()

    dob = fake.date_of_birth(
        minimum_age=21,
        maximum_age=65
    ).strftime("%d/%m/%Y")

    pan = generate_pan()

    occupation = random.choice(
        [
            "SALARIED",
            "BUSINESS",
            "SELF_EMPLOYED",
            "GOVERNMENT"
        ]
    )

    income = random.randint(
        300000,
        2500000
    )

    mobile = str(
        random.randint(
            7000000000,
            9999999999
        )
    )

    account_type = random.choice(
        [
            "SAVINGS",
            "CURRENT"
        ]
    )

    # ---------------------------
    # PAN IMAGE
    # ---------------------------

    pan_path = create_pan_image(
        customer_id,
        name,
        father_name,
        dob,
        pan
    )

    # ---------------------------
    # BANK MASTER DATA
    # ---------------------------

    bank_master.append(
        {
            "customer_id": customer_id,
            "name": name,
            "dob": dob,
            "pan": pan,
            "occupation": occupation,
            "annual_income": income,
            "mobile": mobile,
            "account_type": account_type
        }
    )

    # ---------------------------
    # KYC SUBMISSION DATA
    # introduce mismatches
    # ---------------------------

    submitted_name = name
    submitted_pan = pan

    if random.random() < 0.10:
        submitted_name = name[:-1]

    if random.random() < 0.05:
        submitted_pan = pan[:-1] + "Z"

    kyc_submission.append(
        {
            "customer_id": customer_id,
            "submitted_name": submitted_name,
            "submitted_dob": dob,
            "submitted_pan": submitted_pan,
            "mobile": mobile,
            "occupation": occupation,
            "pan_image_path": pan_path
        }
    )

    # ---------------------------
    # TRANSACTIONS
    # ---------------------------

    for _ in range(5):

        txn_id += 1

        amount = random.randint(
            1000,
            150000
        )

        txn_type = random.choice(
            [
                "CREDIT",
                "DEBIT"
            ]
        )

        txn_date = (
            datetime.now()
            - timedelta(
                days=random.randint(1, 365)
            )
        ).strftime("%Y-%m-%d")

        transactions.append(
            {
                "txn_id": txn_id,
                "customer_id": customer_id,
                "amount": amount,
                "txn_type": txn_type,
                "txn_date": txn_date
            }
        )

    # ---------------------------
    # RISK DATA
    # ---------------------------

    pep = random.choice(
        ["Y", "N"]
    )

    sanctioned = random.choice(
        ["N", "N", "N", "Y"]
    )

    high_risk_country = random.choice(
        ["Y", "N"]
    )

    risk_master.append(
        {
            "customer_id": customer_id,
            "pep": pep,
            "sanctioned": sanctioned,
            "high_risk_country": high_risk_country
        }
    )

    # ---------------------------
    # FRAUD MASTER
    # ---------------------------
    fraud_master.append(
        {
             "customer_id": customer_id,
             "multiple_pan_flag": random.choice(["Y","N","N"]),
             "duplicate_mobile_flag": random.choice(["Y","N","N"]),
             "suspicious_activity_flag": random.choice(["Y","N","N"])
        }
    )

# ---------------------------------------------------
# SAVE FILES
# ---------------------------------------------------

pd.DataFrame(bank_master).to_csv(
    os.path.join(
        DATA_DIR,
        "bank_customer_master.csv"
    ),
    index=False
)

pd.DataFrame(kyc_submission).to_csv(
    os.path.join(
        DATA_DIR,
        "customer_kyc_submission.csv"
    ),
    index=False
)

pd.DataFrame(transactions).to_csv(
    os.path.join(
        DATA_DIR,
        "transactions.csv"
    ),
    index=False
)

pd.DataFrame(risk_master).to_csv(
    os.path.join(
        DATA_DIR,
        "risk_master.csv"
    ),
    index=False
)

pd.DataFrame(fraud_master).to_csv(
    "data/fraud_signals.csv",
    index=False
)

print("===================================")
print("DATA GENERATION COMPLETED")
print("===================================")
print("100 Customers Generated")
print("100 PAN Images Generated")
print("500 Transactions Generated")
print("4 CSV Files Generated")
print("===================================")
# ```
