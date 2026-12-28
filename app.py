import json
import os
from datetime import datetime
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Smart POS & Business Analytics",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DATA_FILE = "pos_data.json"

st.markdown(
    """
    <style>
        .stApp {
            background-color: #eef2f6;
            color: #0f172a;
        }
        .block-container {
            padding-top: 1.3rem;
            padding-bottom: 2.5rem;
        }
        [data-testid="stSidebar"] {
            background-color: #0b1324;
            border-right: 1px solid #1e293b;
        }
        [data-testid="stSidebar"] * {
            color: #e2e8f0 !important;
        }
        [data-testid="stSidebar"] input {
            color: #0f172a !important;
            background-color: #ffffff !important;
        }
        .pro-header {
            background: linear-gradient(120deg, #0b1324 0%, #172554 55%, #1d4ed8 100%);
            color: #ffffff;
            padding: 18px 24px;
            border-radius: 12px;
            margin-bottom: 12px;
            box-shadow: 0 8px 20px rgba(15, 23, 42, 0.14);
        }
        .pro-title {
            font-size: 1.8rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            margin: 0;
            color: #ffffff;
        }
        .receipt-box {
            background-color: #ffffff;
            border: 1px solid #cbd5e1;
            border-left: 5px solid #1d4ed8;
            border-radius: 10px;
            padding: 16px 20px;
            margin-top: 10px;
        }
        .alert-box {
            background-color: #fef2f2;
            border: 1px solid #fecaca;
            border-left: 5px solid #dc2626;
            color: #7f1d1d;
            border-radius: 8px;
            padding: 10px 14px;
            margin-bottom: 10px;
            font-weight: 600;
        }
        div[data-testid="stMetric"] {
            background-color: #ffffff;
            border: 1px solid #cbd5e1;
            border-top: 4px solid #1d4ed8;
            padding: 12px 14px;
            border-radius: 10px;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.05);
        }
        div[data-testid="stMetric"] label {
            color: #475569 !important;
            font-weight: 700 !important;
            font-size: 0.76rem !important;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }
        div[data-testid="stMetric"] [data-testid="stMetricValue"] {
            color: #0f172a !important;
            font-weight: 800 !important;
            font-size: 1.38rem !important;
        }
        .stButton > button,
        .stDownloadButton > button {
            background-color: #1d4ed8 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 0.52rem 1.1rem !important;
            font-weight: 600 !important;
            font-size: 0.88rem !important;
        }
        .stButton > button:hover,
        .stDownloadButton > button:hover {
            background-color: #1e40af !important;
            color: #ffffff !important;
        }
        div[role="radiogroup"] {
            background-color: #ffffff;
            border: 1px solid #cbd5e1;
            border-radius: 10px;
            padding: 6px 10px;
            gap: 8px;
        }
        div[role="radiogroup"] label {
            background-color: #f8fafc;
            border: 1px solid #cbd5e1;
            border-radius: 7px;
            padding: 7px 15px !important;
            font-weight: 700 !important;
            color: #1e293b !important;
        }
        div[role="radiogroup"] label:has(input:checked) {
            background-color: #0b1324 !important;
            border-color: #0b1324 !important;
            color: #ffffff !important;
        }
        div[role="radiogroup"] label:has(input:checked) p {
            color: #ffffff !important;
        }
        .sec-title {
            font-size: 1.08rem;
            font-weight: 800;
            color: #0f172a;
            margin-top: 0.7rem;
            margin-bottom: 0.55rem;
            padding-bottom: 0.32rem;
            border-bottom: 2px solid #cbd5e1;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def default_data():
    return {
        "store_name": "Al-Madina Mart & General Store",
        "catalog": [
            {"Code": "A101", "Product": "Almond Oil 500ml", "Rate": 1250.0, "Stock": 18, "Low_Stock": 5},
            {"Code": "B101", "Product": "Basmati Rice 5kg", "Rate": 1850.0, "Stock": 25, "Low_Stock": 6},
            {"Code": "B102", "Product": "Biscuit Carton", "Rate": 1400.0, "Stock": 4, "Low_Stock": 5},
            {"Code": "C101", "Product": "Cooking Oil 5L", "Rate": 2650.0, "Stock": 20, "Low_Stock": 5},
            {"Code": "D101", "Product": "Dishwash Liquid 1L", "Rate": 480.0, "Stock": 15, "Low_Stock": 5},
            {"Code": "M101", "Product": "Mineral Water Crate", "Rate": 840.0, "Stock": 3, "Low_Stock": 5},
            {"Code": "S101", "Product": "Sugar 5kg", "Rate": 920.0, "Stock": 30, "Low_Stock": 8},
            {"Code": "S102", "Product": "Shampoo Bottle", "Rate": 790.0, "Stock": 12, "Low_Stock": 4},
            {"Code": "T101", "Product": "Tea Pack 900g", "Rate": 1540.0, "Stock": 14, "Low_Stock": 4},
            {"Code": "W101", "Product": "Washing Powder 3kg", "Rate": 1150.0, "Stock": 16, "Low_Stock": 5},
        ],
        "transactions": [
            {
                "Invoice_ID": "INV-1001",
                "Date": "2026-12-09",
                "Time": "09:10 AM",
                "Customer": "Walk-in Customer",
                "Item": "Tea Pack 900g",
                "Qty": 2,
                "Unit_Price": 1540.0,
                "Discount": 0.0,
                "Tax": 0.0,
                "Total": 3080.0,
                "Cash_Paid": 3080.0,
                "Card_Paid": 0.0,
                "Credit_Added": 0.0,
                "Payment_Summary": "Cash",
                "Card_Ref": "-",
                "Status": "Completed",
            },
            {
                "Invoice_ID": "INV-1002",
                "Date": "2026-12-09",
                "Time": "10:30 AM",
                "Customer": "Usman General Store",
                "Item": "Basmati Rice 5kg",
                "Qty": 3,
                "Unit_Price": 1850.0,
                "Discount": 150.0,
                "Tax": 0.0,
                "Total": 5400.0,
                "Cash_Paid": 2400.0,
                "Card_Paid": 0.0,
                "Credit_Added": 3000.0,
                "Payment_Summary": "Split (Cash + Credit)",
                "Card_Ref": "-",
                "Status": "Completed",
            },
            {
                "Invoice_ID": "INV-1003",
                "Date": "2026-12-09",
                "Time": "12:15 PM",
                "Customer": "Bilal Ahmad",
                "Item": "Cooking Oil 5L",
                "Qty": 2,
                "Unit_Price": 2650.0,
                "Discount": 0.0,
                "Tax": 0.0,
                "Total": 5300.0,
                "Cash_Paid": 1300.0,
                "Card_Paid": 4000.0,
                "Credit_Added": 0.0,
                "Payment_Summary": "Split (Cash + Card)",
                "Card_Ref": "POS-7741",
                "Status": "Completed",
            },
        ],
        "credit_ledger": [
            {
                "Customer": "Usman General Store",
                "Credit_Amount": 3000.0,
                "Status": "Pending",
                "Note": "INV-1002 Split Balance",
            },
        ],
        "recovered_total": 1500.0,
    }


def save_data():
    payload = {
        "store_name": st.session_state.store_name,
        "catalog": st.session_state.catalog,
        "transactions": st.session_state.transactions,
        "credit_ledger": st.session_state.credit_ledger,
        "recovered_total": st.session_state.recovered_total,
    }
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
    except Exception:
        pass


def load_data():
    base = default_data()
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            if isinstance(data, dict) and data.get("catalog"):
                base.update(data)
        except Exception:
            return base
    return base


def get_product_rate(prod_name: str) -> float:
    for item in st.session_state.catalog:
        if item["Product"] == prod_name:
            return float(item.get("Rate", 0.0))
    return 0.0


def get_product_stock(prod_name: str) -> int:
    for item in st.session_state.catalog:
        if item["Product"] == prod_name:
            return int(item.get("Stock", 0))
    return 0


def adjust_stock(prod_name: str, delta_qty: int):
    for item in st.session_state.catalog:
        if item["Product"] == prod_name:
            current_stock = int(item.get("Stock", 0))
            item["Stock"] = max(0, current_stock + int(delta_qty))
            return


def fresh_bill_rows(catalog_list: list):
    names = [x["Product"] for x in catalog_list] if catalog_list else ["Item 1"]
    p1 = names[0]
    p2 = names[1] if len(names) > 1 else p1
    return [
        {"Item": p1, "Qty": 1, "Unit_Price": get_product_rate(p1)},
        {"Item": p2, "Qty": 1, "Unit_Price": get_product_rate(p2)},
    ]


def init_state():
    if "initialized" not in st.session_state:
        data = load_data()
        st.session_state.store_name = data["store_name"]
        st.session_state.catalog = data["catalog"]
        st.session_state.transactions = data["transactions"]
        st.session_state.credit_ledger = data["credit_ledger"]
        st.session_state.recovered_total = float(data.get("recovered_total", 0.0))
        st.session_state.bill_draft = fresh_bill_rows(data["catalog"])
        st.session_state.last_receipt = None
        st.session_state.initialized = True
        save_data()
    if "bill_draft" not in st.session_state:
        st.session_state.bill_draft = fresh_bill_rows(st.session_state.catalog)
    if "last_receipt" not in st.session_state:
        st.session_state.last_receipt = None


def add_credit_to_customer(customer: str, amount: float, note: str = "Credit Sale"):
    customer = customer.strip()
    amount = round(float(amount), 2)
    if amount <= 0:
        return
    for row in st.session_state.credit_ledger:
        if row["Customer"].lower() == customer.lower():
            row["Credit_Amount"] = round(float(row["Credit_Amount"]) + amount, 2)
            row["Status"] = "Pending"
            if note:
                row["Note"] = note
            return
    st.session_state.credit_ledger.append(
        {
            "Customer": customer,
            "Credit_Amount": amount,
            "Status": "Pending",
            "Note": note,
        }
    )


def recover_credit(customer: str, paid_amount: float):
    paid_amount = round(float(paid_amount), 2)
    if paid_amount <= 0:
        return False, "Enter an amount greater than 0."
    for row in st.session_state.credit_ledger:
        if row["Customer"] == customer:
            current_due = float(row["Credit_Amount"])
            if paid_amount > current_due:
                return False, f"Amount exceeds pending credit ({current_due:,.0f})."
            new_due = round(current_due - paid_amount, 2)
            row["Credit_Amount"] = new_due
            row["Status"] = "Cleared" if new_due == 0 else "Pending"
            st.session_state.recovered_total = round(
                float(st.session_state.recovered_total) + paid_amount, 2
            )
            save_data()
            return True, f"Received {paid_amount:,.0f} PKR from {customer}."
    return False, "Customer not found in credit ledger."


def generate_invoice_id():
    existing = [
        tx.get("Invoice_ID", "")
        for tx in st.session_state.transactions
        if str(tx.get("Invoice_ID", "")).startswith("INV-")
    ]
    nums = []
    for inv in existing:
        try:
            nums.append(int(inv.split("-")[1]))
        except Exception:
            pass
    next_num = max(nums) + 1 if nums else 1001
    return f"INV-{next_num}"


init_state()

with st.sidebar:
    st.markdown("### Store Branding")
    new_store_name = st.text_input("Store / Brand Name", value=st.session_state.store_name)
    if st.button("Apply Branding", use_container_width=True):
        if new_store_name.strip():
            st.session_state.store_name = new_store_name.strip()
            save_data()
            st.success("Branding saved.")
            st.rerun()

    st.divider()
    st.markdown("### Data Reset")
    if st.button("Safe Clear Sales", use_container_width=True):
        st.session_state.transactions = []
        save_data()
        st.success("Sales cleared. Credit ledger safe.")
        st.rerun()

st.markdown(
    f"""
    <div class="pro-header">
        <div class="pro-title">{st.session_state.store_name}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Low-Stock Alert Banner
low_items = [
    f"{x['Product']} ({x['Code']}) - Stock: {x['Stock']}"
    for x in st.session_state.catalog
    if int(x.get("Stock", 0)) <= int(x.get("Low_Stock", 5))
]
if low_items:
    st.markdown(
        f'<div class="alert-box">Low Stock Alert: {" | ".join(low_items)}</div>',
        unsafe_allow_html=True,
    )

nav_page = st.radio(
    "Navigation",
    options=[
        "POS Billing",
        "Products & Stock",
        "Analytics Dashboard",
        "Ledger & Credit",
        "Daily Closing & Customers",
    ],
    horizontal=True,
    label_visibility="collapsed",
)

df_tx = pd.DataFrame(st.session_state.transactions)
df_credit = pd.DataFrame(st.session_state.credit_ledger)

# ===================== PAGE 1: MULTI-ITEM POS + SPLIT PAYMENT + RETURN =====================
if nav_page == "POS Billing":
    st.markdown('<div class="sec-title">Quick Item Finder & Multi-Item Bill Grid</div>', unsafe_allow_html=True)

    q_col1, q_col2 = st.columns([1.2, 2.8])
    with q_col1:
        quick_key = st.text_input(
            "Quick Search / First Letter (e.g. A, B, C)",
            value="",
            placeholder="Type A, B, C or product/code...",
        ).strip()
    with q_col2:
        all_labels = [f"{x['Code']} - {x['Product']} (Rate: {x['Rate']:,.0f} | Stock: {x['Stock']})" for x in st.session_state.catalog]
        if quick_key:
            matched_labels = [
                lbl for lbl in all_labels
                if lbl.lower().startswith(quick_key.lower()) or quick_key.lower() in lbl.lower()
            ]
        else:
            matched_labels = all_labels
        st.caption(f"Matching Items Found: {len(matched_labels)} | Showing instant matches for '{quick_key or 'All'}'")

    matched_product_names = []
    for lbl in matched_labels:
        # Extract product name between "CODE - " and " (Rate:"
        try:
            after_code = lbl.split(" - ", 1)[1]
            p_name = after_code.split(" (Rate:", 1)[0].strip()
            matched_product_names.append(p_name)
        except Exception:
            pass

    selectable_products = matched_product_names if matched_product_names else [x["Product"] for x in st.session_state.catalog]

    draft_df = pd.DataFrame(st.session_state.bill_draft)
    edited_bill = st.data_editor(
        draft_df,
        num_rows="dynamic",
        use_container_width=True,
        hide_index=True,
        key="pos_multi_grid",
        column_config={
            "Item": st.column_config.SelectboxColumn(
                "Item Name",
                options=[x["Product"] for x in st.session_state.catalog],
                required=True,
            ),
            "Qty": st.column_config.NumberColumn(
                "Quantity",
                min_value=1,
                step=1,
                format="%d",
                required=True,
            ),
            "Unit_Price": st.column_config.NumberColumn(
                "Rate (PKR)",
                min_value=0.0,
                step=10.0,
                format="%.0f",
                required=True,
            ),
        },
    )

    if quick_key and matched_product_names:
        st.info("Instant Matches: " + ", ".join(matched_product_names))

    valid_lines = []
    subtotal_amount = 0.0
    if edited_bill is not None and not edited_bill.empty:
        for _, r in edited_bill.iterrows():
            itm = str(r.get("Item", "")).strip()
            if not itm or itm.lower() == "none":
                continue
            q_val = r.get("Qty", 1)
            p_val = r.get("Unit_Price", get_product_rate(itm))
            qty_clean = max(1, int(q_val)) if pd.notna(q_val) else 1
            price_clean = max(0.0, float(p_val)) if pd.notna(p_val) else 0.0
            line_sum = round(qty_clean * price_clean, 2)
            subtotal_amount += line_sum
            valid_lines.append(
                {
                    "Item": itm,
                    "Available_Stock": get_product_stock(itm),
                    "Qty": qty_clean,
                    "Unit_Price": price_clean,
                    "Line_Subtotal": line_sum,
                }
            )

    if valid_lines:
        st.dataframe(pd.DataFrame(valid_lines), use_container_width=True, hide_index=True)

    d_col1, d_col2, d_col3, d_col4 = st.columns([1.4, 1.2, 1.2, 1.4])
    with d_col1:
        customer_input = st.text_input("Customer Name", value="Walk-in Customer")
    with d_col2:
        discount_amt = st.number_input("Discount (PKR)", min_value=0.0, max_value=subtotal_amount, value=0.0, step=10.0)
    with d_col3:
        tax_rate = st.number_input("Tax % (Optional)", min_value=0.0, max_value=30.0, value=0.0, step=1.0)
    with d_col4:
        after_disc = max(0.0, subtotal_amount - float(discount_amt))
        tax_amt = round(after_disc * (float(tax_rate) / 100.0), 2)
        net_payable = round(after_disc + tax_amt, 2)
        st.metric("Net Bill Total (PKR)", f"{net_payable:,.0f}")

    st.markdown('<div class="sec-title">Split Payment Allocation (Cash + Card + Credit)</div>', unsafe_allow_html=True)
    p_col1, p_col2, p_col3, p_col4 = st.columns([1.2, 1.2, 1.2, 1.4])
    with p_col1:
        cash_paid = st.number_input("Cash Paid (PKR)", min_value=0.0, value=net_payable, step=50.0)
    with p_col2:
        card_paid = st.number_input("Card / ATM Paid (PKR)", min_value=0.0, value=0.0, step=50.0)
    with p_col3:
        credit_added = st.number_input("Credit Amount (PKR)", min_value=0.0, value=0.0, step=50.0)
    with p_col4:
        card_ref = st.text_input("Card Slip / Ref", value="", placeholder="e.g. POS-4821")

    allocated_sum = round(float(cash_paid) + float(card_paid) + float(credit_added), 2)
    diff_val = round(net_payable - allocated_sum, 2)

    if diff_val == 0:
        st.success(f"Payment Balanced: {allocated_sum:,.0f} PKR matches Net Bill Total.")
    else:
        st.warning(f"Payment Difference: {diff_val:,.0f} PKR (Allocated: {allocated_sum:,.0f} vs Net Bill: {net_payable:,.0f})")

    act1, act2 = st.columns([1.6, 1.4])
    with act1:
        if st.button("Save Bill & Deduct Stock", use_container_width=True):
            if not valid_lines:
                st.warning("Add at least one item in the bill grid.")
            elif diff_val != 0:
                st.error("Adjust Cash, Card, or Credit so total payment equals Net Bill Total.")
            else:
                now = datetime.now()
                inv_id = generate_invoice_id()
                clean_cust = customer_input.strip() if customer_input.strip() else "Walk-in Customer"
                clean_ref = card_ref.strip() if card_ref.strip() else "-"

                modes_used = []
                if cash_paid > 0:
                    modes_used.append("Cash")
                if card_paid > 0:
                    modes_used.append("Card")
                if credit_added > 0:
                    modes_used.append("Credit")
                pay_summary = " + ".join(modes_used) if modes_used else "Cash"
                if len(modes_used) > 1:
                    pay_summary = f"Split ({pay_summary})"

                n_lines = len(valid_lines)
                receipt_lines = []
                for idx, ln in enumerate(valid_lines):
                    # Distribute discount/tax proportionally across lines for clean per-row analytics
                    ratio = (ln["Line_Subtotal"] / subtotal_amount) if subtotal_amount > 0 else (1.0 / n_lines)
                    row_disc = round(float(discount_amt) * ratio, 2)
                    row_tax = round(tax_amt * ratio, 2)
                    row_net = round(max(0.0, ln["Line_Subtotal"] - row_disc + row_tax), 2)

                    row_cash = round(float(cash_paid) * ratio, 2)
                    row_card = round(float(card_paid) * ratio, 2)
                    row_cred = round(float(credit_added) * ratio, 2)

                    adjust_stock(ln["Item"], -int(ln["Qty"]))

                    st.session_state.transactions.append(
                        {
                            "Invoice_ID": inv_id,
                            "Date": now.strftime("%Y-%m-%d"),
                            "Time": now.strftime("%I:%M %p"),
                            "Customer": clean_cust,
                            "Item": ln["Item"],
                            "Qty": ln["Qty"],
                            "Unit_Price": ln["Unit_Price"],
                            "Discount": row_disc,
                            "Tax": row_tax,
                            "Total": row_net,
                            "Cash_Paid": row_cash,
                            "Card_Paid": row_card,
                            "Credit_Added": row_cred,
                            "Payment_Summary": pay_summary,
                            "Card_Ref": clean_ref,
                            "Status": "Completed",
                        }
                    )
                    receipt_lines.append(
                        f"{ln['Item']} | Qty: {ln['Qty']} x {ln['Unit_Price']:,.0f} = {ln['Line_Subtotal']:,.0f} PKR"
                    )

                if float(credit_added) > 0:
                    add_credit_to_customer(
                        clean_cust,
                        float(credit_added),
                        note=f"{inv_id} ({n_lines} items)",
                    )

                st.session_state.last_receipt = {
                    "Invoice_ID": inv_id,
                    "Timestamp": now.strftime("%Y-%m-%d %I:%M %p"),
                    "Customer": clean_cust,
                    "Payment_Summary": pay_summary,
                    "Cash": float(cash_paid),
                    "Card": float(card_paid),
                    "Credit": float(credit_added),
                    "Card_Ref": clean_ref,
                    "Subtotal": subtotal_amount,
                    "Discount": float(discount_amt),
                    "Tax": tax_amt,
                    "Net_Total": net_payable,
                    "Lines": receipt_lines,
                }
                st.session_state.bill_draft = fresh_bill_rows(st.session_state.catalog)
                save_data()
                st.success(f"Invoice {inv_id} saved and stock updated.")
                st.rerun()

    with act2:
        if st.button("Reset Bill Draft", use_container_width=True):
            st.session_state.bill_draft = fresh_bill_rows(st.session_state.catalog)
            st.rerun()

    if st.session_state.last_receipt:
        rc = st.session_state.last_receipt
        lines_html = "<br>".join(rc["Lines"])
        receipt_txt = (
            f"INVOICE: {rc['Invoice_ID']} | {rc['Timestamp']}\n"
            f"Customer: {rc['Customer']}\n"
            f"Payment: {rc['Payment_Summary']} (Cash: {rc['Cash']:,.0f}, Card: {rc['Card']:,.0f}, Credit: {rc['Credit']:,.0f}, Ref: {rc['Card_Ref']})\n"
            f"----------------------------------------\n"
            + "\n".join(rc["Lines"])
            + f"\n----------------------------------------\n"
            f"Subtotal: {rc['Subtotal']:,.0f} | Discount: {rc['Discount']:,.0f} | Tax: {rc['Tax']:,.0f}\n"
            f"NET TOTAL: {rc['Net_Total']:,.0f} PKR"
        )
        st.markdown(
            f"""
            <div class="receipt-box">
                <strong>Printable Receipt — {rc['Invoice_ID']}</strong> ({rc['Timestamp']})<br>
                <strong>Customer:</strong> {rc['Customer']} &bull; <strong>Mode:</strong> {rc['Payment_Summary']} (Ref: {rc['Card_Ref']})<br><br>
                {lines_html}<br><br>
                <strong>Subtotal:</strong> {rc['Subtotal']:,.0f} PKR &bull;
                <strong>Discount:</strong> {rc['Discount']:,.0f} PKR &bull;
                <strong>Tax:</strong> {rc['Tax']:,.0f} PKR<br>
                <strong>Net Payable: {rc['Net_Total']:,.0f} PKR</strong> (Cash: {rc['Cash']:,.0f} | Card: {rc['Card']:,.0f} | Credit: {rc['Credit']:,.0f})
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.download_button(
            label="Download Printable Receipt (.txt)",
            data=receipt_txt.encode("utf-8"),
            file_name=f"{rc['Invoice_ID']}_receipt.txt",
            mime="text/plain",
        )

    st.markdown('<div class="sec-title">Item Return / Refund & Credit Recovery</div>', unsafe_allow_html=True)
    ret_c1, ret_c2, ret_c3 = st.columns([2, 1, 1.5])
    completed_indices = [
        i for i, t in enumerate(st.session_state.transactions) if t.get("Status", "Completed") == "Completed"
    ]
    if completed_indices:
        with ret_c1:
            sel_ret_idx = st.selectbox(
                "Select Sold Item for Return",
                options=completed_indices,
                format_func=lambda i: f"{st.session_state.transactions[i]['Invoice_ID']} | {st.session_state.transactions[i]['Customer']} - {st.session_state.transactions[i]['Item']} (Qty: {st.session_state.transactions[i]['Qty']}, Total: {st.session_state.transactions[i]['Total']:,.0f})",
            )
        max_ret_qty = int(st.session_state.transactions[sel_ret_idx]["Qty"])
        with ret_c2:
            ret_qty = st.number_input("Return Qty", min_value=1, max_value=max_ret_qty, value=1, step=1)
        with ret_c3:
            if st.button("Process Return & Restock", use_container_width=True):
                orig = st.session_state.transactions[sel_ret_idx]
                unit_net = float(orig["Total"]) / max(1, int(orig["Qty"]))
                refund_val = round(unit_net * int(ret_qty), 2)
                adjust_stock(orig["Item"], int(ret_qty))
                now = datetime.now()
                st.session_state.transactions.append(
                    {
                        "Invoice_ID": f"RET-{orig['Invoice_ID']}",
                        "Date": now.strftime("%Y-%m-%d"),
                        "Time": now.strftime("%I:%M %p"),
                        "Customer": orig["Customer"],
                        "Item": orig["Item"],
                        "Qty": -int(ret_qty),
                        "Unit_Price": float(orig["Unit_Price"]),
                        "Discount": 0.0,
                        "Tax": 0.0,
                        "Total": -refund_val,
                        "Cash_Paid": -refund_val,
                        "Card_Paid": 0.0,
                        "Credit_Added": 0.0,
                        "Payment_Summary": "Refund",
                        "Card_Ref": orig.get("Card_Ref", "-"),
                        "Status": "Returned",
                    }
                )
                save_data()
                st.success(f"Returned {ret_qty} x {orig['Item']} (Refund: {refund_val:,.0f} PKR) & added back to stock.")
                st.rerun()
    else:
        st.info("No completed item sales available for return.")

    pending_rows = [r for r in st.session_state.credit_ledger if float(r["Credit_Amount"]) > 0]
    if pending_rows:
        rc1, rc2, rc3 = st.columns(3)
        with rc1:
            rec_cust = st.selectbox("Credit Customer Account", options=[r["Customer"] for r in pending_rows])
        cur_due = next(float(r["Credit_Amount"]) for r in pending_rows if r["Customer"] == rec_cust)
        with rc2:
            st.metric("Pending Credit (PKR)", f"{cur_due:,.0f}")
        with rc3:
            rec_amt = st.number_input("Credit Recovery Amount (PKR)", min_value=0.0, max_value=cur_due, value=min(500.0, cur_due), step=50.0)
        if st.button("Record Credit Recovery"):
            ok, msg = recover_credit(rec_cust, rec_amt)
            if ok:
                st.success(msg)
                st.rerun()
            else:
                st.error(msg)

# ===================== PAGE 2: PRODUCTS, RATES & STOCK =====================
elif nav_page == "Products & Stock":
    st.markdown('<div class="sec-title">Bulk Product Catalog, Rates & Inventory Stock</div>', unsafe_allow_html=True)
    st.caption("Edit product codes, names, rates, stock quantities, or low-stock alert limits directly in the table.")

    cat_df = pd.DataFrame(st.session_state.catalog)
    edited_cat = st.data_editor(
        cat_df,
        num_rows="dynamic",
        use_container_width=True,
        hide_index=True,
        column_config={
            "Code": st.column_config.TextColumn("Code", required=True),
            "Product": st.column_config.TextColumn("Product Name", required=True),
            "Rate": st.column_config.NumberColumn("Rate (PKR)", min_value=0.0, step=10.0, format="%.0f"),
            "Stock": st.column_config.NumberColumn("Stock Qty", min_value=0, step=1, format="%d"),
            "Low_Stock": st.column_config.NumberColumn("Low Alert", min_value=0, step=1, format="%d"),
        },
    )

    if st.button("Save Catalog & Stock"):
        new_cat = []
        for idx, row in edited_cat.iterrows():
            p_name = str(row.get("Product", "")).strip()
            if not p_name or p_name.lower() == "none":
                continue
            code_val = str(row.get("Code", f"P{idx+101}")).strip() or f"P{idx+101}"
            rate_val = float(row.get("Rate", 0.0)) if pd.notna(row.get("Rate", 0.0)) else 0.0
            stk_val = int(row.get("Stock", 0)) if pd.notna(row.get("Stock", 0)) else 0
            low_val = int(row.get("Low_Stock", 5)) if pd.notna(row.get("Low_Stock", 5)) else 5
            new_cat.append(
                {
                    "Code": code_val,
                    "Product": p_name,
                    "Rate": max(0.0, rate_val),
                    "Stock": max(0, stk_val),
                    "Low_Stock": max(0, low_val),
                }
            )
        if new_cat:
            st.session_state.catalog = new_cat
            save_data()
            st.success(f"Saved {len(new_cat)} catalog items.")
            st.rerun()
        else:
            st.warning("Keep at least one valid product.")

    if low_items:
        st.markdown('<div class="sec-title">Quick Restock Helper (Low Stock Items)</div>', unsafe_allow_html=True)
        rs1, rs2, rs3 = st.columns([2, 1, 1.5])
        low_names = [x["Product"] for x in st.session_state.catalog if int(x.get("Stock", 0)) <= int(x.get("Low_Stock", 5))]
        with rs1:
            restock_prod = st.selectbox("Select Low-Stock Product", options=low_names)
        with rs2:
            add_stk_qty = st.number_input("Add Stock Qty", min_value=1, value=10, step=1)
        with rs3:
            if st.button("Add Stock Now", use_container_width=True):
                adjust_stock(restock_prod, int(add_stk_qty))
                save_data()
                st.success(f"Added {add_stk_qty} units to {restock_prod}.")
                st.rerun()

# ===================== PAGE 3: ANALYTICS DASHBOARD =====================
elif nav_page == "Analytics Dashboard":
    st.markdown('<div class="sec-title">Business & Payment Analytics</div>', unsafe_allow_html=True)
    if not df_tx.empty:
        total_net = float(df_tx["Total"].sum())
        total_cash = float(df_tx["Cash_Paid"].sum()) if "Cash_Paid" in df_tx.columns else 0.0
        total_card = float(df_tx["Card_Paid"].sum()) if "Card_Paid" in df_tx.columns else 0.0
        total_credit = float(df_tx["Credit_Added"].sum()) if "Credit_Added" in df_tx.columns else 0.0
        inv_cnt = df_tx["Invoice_ID"].nunique() if "Invoice_ID" in df_tx.columns else len(df_tx)

        k1, k2, k3, k4, k5 = st.columns(5)
        k1.metric("Net Sales (PKR)", f"{total_net:,.0f}")
        k2.metric("Cash Collected", f"{total_cash:,.0f}")
        k3.metric("Card Collected", f"{total_card:,.0f}")
        k4.metric("Credit Issued", f"{total_credit:,.0f}")
        k5.metric("Invoices", f"{inv_cnt}")

        chart_df = df_tx.copy()
        chart_df["Total"] = pd.to_numeric(chart_df["Total"], errors="coerce").fillna(0.0)
        chart_df["Entry"] = [f"#{i+1}" for i in range(len(chart_df))]
        chart_df["Cumulative Sales"] = chart_df["Total"].cumsum()

        c1, c2 = st.columns(2)
        with c1:
            st.markdown('<div class="sec-title">Cumulative Sales Trend</div>', unsafe_allow_html=True)
            st.line_chart(chart_df.set_index("Entry")[["Cumulative Sales"]], height=290, use_container_width=True)
        with c2:
            st.markdown('<div class="sec-title">Payment Mode Totals (Cash vs Card vs Credit)</div>', unsafe_allow_html=True)
            pay_comp = pd.DataFrame(
                {
                    "Amount (PKR)": [
                        max(0.0, total_cash),
                        max(0.0, total_card),
                        max(0.0, total_credit),
                    ]
                },
                index=["Cash", "Card", "Credit"],
            )
            st.bar_chart(pay_comp, height=290, use_container_width=True)

        c3, c4 = st.columns(2)
        with c3:
            st.markdown('<div class="sec-title">Top Products by Sales</div>', unsafe_allow_html=True)
            top_p = chart_df.groupby("Item")["Total"].sum().sort_values(ascending=False).head(7)
            st.bar_chart(pd.DataFrame({"Sales (PKR)": top_p}), height=290, use_container_width=True)
        with c4:
            st.markdown('<div class="sec-title">Top Customers</div>', unsafe_allow_html=True)
            top_c = chart_df.groupby("Customer")["Total"].sum().sort_values(ascending=False).head(7)
            st.bar_chart(pd.DataFrame({"Billing (PKR)": top_c}), height=290, use_container_width=True)
    else:
        st.info("No transactions yet.")

# ===================== PAGE 4: LEDGER & CREDIT =====================
elif nav_page == "Ledger & Credit":
    st.markdown('<div class="sec-title">Transactions Ledger</div>', unsafe_allow_html=True)
    if not df_tx.empty:
        st.dataframe(df_tx, use_container_width=True, hide_index=True)
        del_i = st.selectbox(
            "Select Row to Delete",
            options=list(range(len(st.session_state.transactions))),
            format_func=lambda i: f"#{i+1} | {st.session_state.transactions[i]['Invoice_ID']} | {st.session_state.transactions[i]['Customer']} | {st.session_state.transactions[i]['Total']:,.0f}",
        )
        if st.button("Delete Selected Entry"):
            st.session_state.transactions.pop(del_i)
            save_data()
            st.success("Entry deleted.")
            st.rerun()

        st.download_button(
            label="Export Full Ledger CSV",
            data=df_tx.to_csv(index=False).encode("utf-8"),
            file_name="smart_pos_ledger.csv",
            mime="text/csv",
        )
    else:
        st.info("No transactions recorded.")

    st.markdown('<div class="sec-title">Customer Credit Ledger</div>', unsafe_allow_html=True)
    if not df_credit.empty:
        st.dataframe(df_credit, use_container_width=True, hide_index=True)
    else:
        st.info("No credit records.")

# ===================== PAGE 5: DAILY CLOSING & CUSTOMER PROFILES =====================
elif nav_page == "Daily Closing & Customers":
    st.markdown('<div class="sec-title">Daily Closing / Shift Summary</div>', unsafe_allow_html=True)
    if not df_tx.empty:
        available_dates = sorted(df_tx["Date"].dropna().unique().tolist(), reverse=True)
    else:
        available_dates = [datetime.now().strftime("%Y-%m-%d")]

    sel_date = st.selectbox("Select Closing Date", options=available_dates)
    day_df = df_tx[df_tx["Date"] == sel_date] if not df_tx.empty else pd.DataFrame()

    day_net = float(day_df["Total"].sum()) if not day_df.empty else 0.0
    day_cash = float(day_df["Cash_Paid"].sum()) if not day_df.empty else 0.0
    day_card = float(day_df["Card_Paid"].sum()) if not day_df.empty else 0.0
    day_credit = float(day_df["Credit_Added"].sum()) if not day_df.empty else 0.0
    day_rec = float(st.session_state.recovered_total)

    s1, s2, s3, s4, s5 = st.columns(5)
    s1.metric("Day Net Sales", f"{day_net:,.0f}")
    s2.metric("Day Cash", f"{day_cash:,.0f}")
    s3.metric("Day Card", f"{day_card:,.0f}")
    s4.metric("Day Credit", f"{day_credit:,.0f}")
    s5.metric("Total Credit Recovered", f"{day_rec:,.0f}")

    st.markdown('<div class="sec-title">Customer Profile & Purchase History</div>', unsafe_allow_html=True)
    cust_set = set()
    if not df_tx.empty and "Customer" in df_tx.columns:
        cust_set.update(df_tx["Customer"].dropna().unique().tolist())
    if not df_credit.empty and "Customer" in df_credit.columns:
        cust_set.update(df_credit["Customer"].dropna().unique().tolist())

    if cust_set:
        prof_cust = st.selectbox("Select Customer Profile", options=sorted(list(cust_set)))
        c_tx = df_tx[df_tx["Customer"] == prof_cust] if not df_tx.empty else pd.DataFrame()
        c_spent = float(c_tx["Total"].sum()) if not c_tx.empty else 0.0
        c_bills = c_tx["Invoice_ID"].nunique() if not c_tx.empty else 0
        c_due = 0.0
        for r in st.session_state.credit_ledger:
            if r["Customer"] == prof_cust:
                c_due = float(r["Credit_Amount"])
                break

        p1, p2, p3 = st.columns(3)
        p1.metric("Total Purchases (PKR)", f"{c_spent:,.0f}")
        p2.metric("Invoices Count", f"{c_bills}")
        p3.metric("Pending Credit (PKR)", f"{c_due:,.0f}")

        if not c_tx.empty:
            st.dataframe(c_tx, use_container_width=True, hide_index=True)
    else:
        st.info("No customer history available yet.")
        import os
import pandas as pd
import streamlit as st

if os.path.exists("orders.csv"):
    df_orders = pd.read_csv("orders.csv")
    st.subheader("WhatsApp Bot Orders & Stock")
    c1, c2, c3 = st.columns(3)
    c1.metric("Total Orders", len(df_orders))
    c2.metric("Total Sales", int(df_orders["total_price"].sum()))
    c3.metric("Low Stock Items", int((df_orders["stock_left"] < 10).sum()))
    st.dataframe(df_orders, use_container_width=True)
    
