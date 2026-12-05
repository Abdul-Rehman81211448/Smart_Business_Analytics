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
            padding-top: 1.4rem;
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
            padding: 20px 26px;
            border-radius: 12px;
            margin-bottom: 14px;
            box-shadow: 0 8px 20px rgba(15, 23, 42, 0.14);
        }
        .pro-title {
            font-size: 1.85rem;
            font-weight: 800;
            letter-spacing: -0.02em;
            margin: 0;
            color: #ffffff;
        }
        .pro-sub {
            font-size: 0.9rem;
            color: #dbeafe;
            margin-top: 4px;
        }
        .receipt-box {
            background-color: #ffffff;
            border: 1px solid #cbd5e1;
            border-left: 5px solid #1d4ed8;
            border-radius: 10px;
            padding: 16px 20px;
            margin-top: 10px;
        }
        div[data-testid="stMetric"] {
            background-color: #ffffff;
            border: 1px solid #cbd5e1;
            border-top: 4px solid #1d4ed8;
            padding: 14px 16px;
            border-radius: 10px;
            box-shadow: 0 2px 6px rgba(15, 23, 42, 0.05);
        }
        div[data-testid="stMetric"] label {
            color: #475569 !important;
            font-weight: 700 !important;
            font-size: 0.78rem !important;
            text-transform: uppercase;
            letter-spacing: 0.04em;
        }
        div[data-testid="stMetric"] [data-testid="stMetricValue"] {
            color: #0f172a !important;
            font-weight: 800 !important;
            font-size: 1.45rem !important;
        }
        .stButton > button,
        .stDownloadButton > button {
            background-color: #1d4ed8 !important;
            color: #ffffff !important;
            border: none !important;
            border-radius: 8px !important;
            padding: 0.55rem 1.15rem !important;
            font-weight: 600 !important;
            font-size: 0.9rem !important;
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
            padding: 7px 16px !important;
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
            font-size: 1.1rem;
            font-weight: 800;
            color: #0f172a;
            margin-top: 0.7rem;
            margin-bottom: 0.6rem;
            padding-bottom: 0.35rem;
            border-bottom: 2px solid #cbd5e1;
        }
    </style>
    """,
    unsafe_allow_html=True,
)


def default_data():
    return {
        "store_name": "Al-Madina Mart & General Store",
        "tagline": "Smart POS • Cash, Card & Udhaar Ledger • Real-Time Business Analytics",
        "products": {
            "Basmati Rice 5kg": 1850.0,
            "Cooking Oil 5L": 2650.0,
            "Sugar 5kg": 920.0,
            "Tea Pack 900g": 1540.0,
            "Washing Powder 3kg": 1150.0,
            "Dishwash Liquid 1L": 480.0,
            "Shampoo Bottle": 790.0,
            "Biscuit Carton": 1400.0,
            "Mineral Water Crate": 840.0,
            "Tissue Box Pack": 650.0,
        },
        "transactions": [
            {
                "Invoice_ID": "INV-1001",
                "Date": "2026-11-21",
                "Time": "08:45 AM",
                "Customer": "Walk-in Cash",
                "Item": "Tea Pack 900g",
                "Qty": 2,
                "Unit_Price": 1540.0,
                "Total": 3080.0,
                "Payment_Type": "Cash",
                "Card_Ref": "-",
            },
            {
                "Invoice_ID": "INV-1002",
                "Date": "2026-11-21",
                "Time": "09:15 AM",
                "Customer": "Usman General Store",
                "Item": "Basmati Rice 5kg",
                "Qty": 5,
                "Unit_Price": 1850.0,
                "Total": 9250.0,
                "Payment_Type": "Udhaar",
                "Card_Ref": "-",
            },
            {
                "Invoice_ID": "INV-1002",
                "Date": "2026-11-21",
                "Time": "09:15 AM",
                "Customer": "Usman General Store",
                "Item": "Washing Powder 3kg",
                "Qty": 4,
                "Unit_Price": 1150.0,
                "Total": 4600.0,
                "Payment_Type": "Udhaar",
                "Card_Ref": "-",
            },
            {
                "Invoice_ID": "INV-1003",
                "Date": "2026-11-21",
                "Time": "10:25 AM",
                "Customer": "Bilal Ahmad",
                "Item": "Cooking Oil 5L",
                "Qty": 3,
                "Unit_Price": 2650.0,
                "Total": 7950.0,
                "Payment_Type": "Card",
                "Card_Ref": "POS-4821",
            },
            {
                "Invoice_ID": "INV-1003",
                "Date": "2026-11-21",
                "Time": "10:25 AM",
                "Customer": "Bilal Ahmad",
                "Item": "Tissue Box Pack",
                "Qty": 4,
                "Unit_Price": 650.0,
                "Total": 2600.0,
                "Payment_Type": "Card",
                "Card_Ref": "POS-4821",
            },
            {
                "Invoice_ID": "INV-1004",
                "Date": "2026-11-21",
                "Time": "11:05 AM",
                "Customer": "Ayesha Provision",
                "Item": "Sugar 5kg",
                "Qty": 6,
                "Unit_Price": 920.0,
                "Total": 5520.0,
                "Payment_Type": "Cash",
                "Card_Ref": "-",
            },
            {
                "Invoice_ID": "INV-1005",
                "Date": "2026-11-21",
                "Time": "01:20 PM",
                "Customer": "Faisal Traders",
                "Item": "Biscuit Carton",
                "Qty": 3,
                "Unit_Price": 1400.0,
                "Total": 4200.0,
                "Payment_Type": "Udhaar",
                "Card_Ref": "-",
            },
            {
                "Invoice_ID": "INV-1006",
                "Date": "2026-11-21",
                "Time": "04:20 PM",
                "Customer": "Sana Departmental",
                "Item": "Cooking Oil 5L",
                "Qty": 2,
                "Unit_Price": 2650.0,
                "Total": 5300.0,
                "Payment_Type": "Card",
                "Card_Ref": "POS-9014",
            },
        ],
        "udhaar_ledger": [
            {
                "Customer": "Usman General Store",
                "Udhaar_Amount": 13850.0,
                "Status": "Pending",
                "Note": "INV-1002 (Rice & Washing Powder)",
            },
            {
                "Customer": "Faisal Traders",
                "Udhaar_Amount": 4200.0,
                "Status": "Pending",
                "Note": "INV-1005 (Biscuit Carton)",
            },
        ],
        "recovered_total": 4500.0,
    }


def save_data():
    payload = {
        "store_name": st.session_state.store_name,
        "tagline": st.session_state.tagline,
        "products": st.session_state.products,
        "transactions": st.session_state.transactions,
        "udhaar_ledger": st.session_state.udhaar_ledger,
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
            if isinstance(data, dict) and data.get("products"):
                base.update(data)
        except Exception:
            return base
    return base


def init_state():
    if "initialized" not in st.session_state:
        data = load_data()
        st.session_state.store_name = data["store_name"]
        st.session_state.tagline = data.get(
            "tagline",
            "Smart POS • Cash, Card & Udhaar Ledger • Real-Time Business Analytics",
        )
        st.session_state.products = data["products"]
        st.session_state.transactions = data["transactions"]
        st.session_state.udhaar_ledger = data["udhaar_ledger"]
        st.session_state.recovered_total = float(data.get("recovered_total", 0.0))
        st.session_state.cart = []
        st.session_state.last_receipt = None
        st.session_state.initialized = True
        save_data()
    if "cart" not in st.session_state:
        st.session_state.cart = []
    if "last_receipt" not in st.session_state:
        st.session_state.last_receipt = None


def add_udhaar_to_customer(customer: str, amount: float, note: str = "Udhaar Sale"):
    customer = customer.strip()
    amount = round(float(amount), 2)
    if amount <= 0:
        return
    for row in st.session_state.udhaar_ledger:
        if row["Customer"].lower() == customer.lower():
            row["Udhaar_Amount"] = round(float(row["Udhaar_Amount"]) + amount, 2)
            row["Status"] = "Pending"
            if note:
                row["Note"] = note
            return
    st.session_state.udhaar_ledger.append(
        {
            "Customer": customer,
            "Udhaar_Amount": amount,
            "Status": "Pending",
            "Note": note,
        }
    )


def recover_udhaar(customer: str, paid_amount: float):
    paid_amount = round(float(paid_amount), 2)
    if paid_amount <= 0:
        return False, "Enter an amount greater than 0."
    for row in st.session_state.udhaar_ledger:
        if row["Customer"] == customer:
            current_due = float(row["Udhaar_Amount"])
            if paid_amount > current_due:
                return False, f"Amount exceeds pending udhaar ({current_due:,.0f})."
            new_due = round(current_due - paid_amount, 2)
            row["Udhaar_Amount"] = new_due
            row["Status"] = "Cleared" if new_due == 0 else "Pending"
            st.session_state.recovered_total = round(
                float(st.session_state.recovered_total) + paid_amount, 2
            )
            save_data()
            return True, f"Received {paid_amount:,.0f} PKR from {customer}."
    return False, "Customer not found in udhaar ledger."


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
    new_tagline = st.text_input("Subtitle / Tagline", value=st.session_state.tagline)
    if st.button("Apply Branding", use_container_width=True):
        if new_store_name.strip():
            st.session_state.store_name = new_store_name.strip()
        if new_tagline.strip():
            st.session_state.tagline = new_tagline.strip()
        save_data()
        st.success("Branding saved.")
        st.rerun()

    st.divider()
    st.markdown("### Data Reset")
    if st.button("Safe Clear Sales", use_container_width=True):
        st.session_state.transactions = []
        save_data()
        st.success("Sales cleared. Udhaar ledger safe.")
        st.rerun()

st.markdown(
    f"""
    <div class="pro-header">
        <div class="pro-title">{st.session_state.store_name}</div>
        <div class="pro-sub">{st.session_state.tagline}</div>
    </div>
    """,
    unsafe_allow_html=True,
)

nav_page = st.radio(
    "Navigation",
    options=["POS Billing", "Products & Rates", "Analytics Dashboard", "Ledger & Khata"],
    horizontal=True,
    label_visibility="collapsed",
)

df_tx = pd.DataFrame(st.session_state.transactions)
df_udhaar = pd.DataFrame(st.session_state.udhaar_ledger)

# ===================== PAGE 1: POS BILLING (CASH + CARD + UDHAAR) =====================
if nav_page == "POS Billing":
    st.markdown('<div class="sec-title">Multi-Item Invoice Builder</div>', unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns([2.2, 1.2, 1, 1.2])
    with c1:
        item_choice = st.selectbox(
            "Product", options=list(st.session_state.products.keys())
        )
    with c2:
        default_price = float(st.session_state.products.get(item_choice, 0.0))
        unit_price = st.number_input(
            "Rate (PKR)", min_value=0.0, value=default_price, step=50.0
        )
    with c3:
        qty = st.number_input("Qty", min_value=1, value=1, step=1)
    with c4:
        item_total = float(unit_price) * int(qty)
        st.metric("Line Total (PKR)", f"{item_total:,.0f}")

    if st.button("Add Item to Cart"):
        merged = False
        for c_item in st.session_state.cart:
            if c_item["Item"] == item_choice and float(c_item["Unit_Price"]) == float(unit_price):
                c_item["Qty"] += int(qty)
                c_item["Total"] = round(c_item["Qty"] * float(unit_price), 2)
                merged = True
                break
        if not merged:
            st.session_state.cart.append(
                {
                    "Item": item_choice,
                    "Qty": int(qty),
                    "Unit_Price": float(unit_price),
                    "Total": round(item_total, 2),
                }
            )
        st.rerun()

    if st.session_state.cart:
        st.markdown('<div class="sec-title">Active Cart & Checkout</div>', unsafe_allow_html=True)
        st.dataframe(pd.DataFrame(st.session_state.cart), use_container_width=True, hide_index=True)

        grand_total = sum(float(x["Total"]) for x in st.session_state.cart)
        chk1, chk2, chk3, chk4 = st.columns([1.8, 1.3, 1.4, 1.5])
        with chk1:
            customer_input = st.text_input("Customer Name", value="Walk-in Customer")
        with chk2:
            payment_type = st.selectbox("Payment Mode", options=["Cash", "Card", "Udhaar"])
        with chk3:
            card_ref = st.text_input(
                "Card Last 4 / POS Slip",
                value="" if payment_type != "Card" else "POS-",
                placeholder="e.g. 4821",
                disabled=(payment_type != "Card"),
            )
        with chk4:
            st.metric("Bill Payable (PKR)", f"{grand_total:,.0f}")

        b_left, b_right = st.columns([1.5, 1.5])
        with b_left:
            if st.button("Generate & Save Bill", use_container_width=True):
                now = datetime.now()
                inv_id = generate_invoice_id()
                clean_cust = customer_input.strip() if customer_input.strip() else "Walk-in Customer"
                clean_ref = card_ref.strip() if (payment_type == "Card" and card_ref.strip()) else "-"
                summary_items = []
                for c_item in st.session_state.cart:
                    st.session_state.transactions.append(
                        {
                            "Invoice_ID": inv_id,
                            "Date": now.strftime("%Y-%m-%d"),
                            "Time": now.strftime("%I:%M %p"),
                            "Customer": clean_cust,
                            "Item": c_item["Item"],
                            "Qty": int(c_item["Qty"]),
                            "Unit_Price": float(c_item["Unit_Price"]),
                            "Total": float(c_item["Total"]),
                            "Payment_Type": payment_type,
                            "Card_Ref": clean_ref,
                        }
                    )
                    summary_items.append(f"{c_item['Item']} (x{c_item['Qty']}) = {c_item['Total']:,.0f}")

                if payment_type == "Udhaar":
                    add_udhaar_to_customer(
                        clean_cust,
                        grand_total,
                        note=f"{inv_id} ({len(st.session_state.cart)} items)",
                    )

                st.session_state.last_receipt = {
                    "Invoice_ID": inv_id,
                    "Customer": clean_cust,
                    "Payment_Type": payment_type,
                    "Card_Ref": clean_ref,
                    "Total": grand_total,
                    "Lines": summary_items,
                    "Timestamp": now.strftime("%Y-%m-%d %I:%M %p"),
                }
                st.session_state.cart = []
                save_data()
                st.success(f"Invoice {inv_id} saved under {payment_type}.")
                st.rerun()
        with b_right:
            if st.button("Clear Cart", use_container_width=True):
                st.session_state.cart = []
                st.rerun()
    else:
        st.info("Select items above and click 'Add Item to Cart' to create a multi-item invoice.")

    if st.session_state.last_receipt:
        rc = st.session_state.last_receipt
        lines_html = "<br>".join(rc["Lines"])
        st.markdown(
            f"""
            <div class="receipt-box">
                <strong>Last Receipt: {rc['Invoice_ID']}</strong> • {rc['Timestamp']}<br>
                <strong>Customer:</strong> {rc['Customer']} • <strong>Mode:</strong> {rc['Payment_Type']} (Ref: {rc['Card_Ref']})<br><br>
                {lines_html}<br><br>
                <strong>Grand Total: {rc['Total']:,.0f} PKR</strong>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown('<div class="sec-title">Udhaar Recovery</div>', unsafe_allow_html=True)
    pending_rows = [
        r for r in st.session_state.udhaar_ledger if float(r["Udhaar_Amount"]) > 0
    ]
    if pending_rows:
        r1, r2, r3 = st.columns(3)
        with r1:
            rec_cust = st.selectbox(
                "Customer Account",
                options=[r["Customer"] for r in pending_rows],
            )
        current_bal = next(
            float(r["Udhaar_Amount"])
            for r in pending_rows
            if r["Customer"] == rec_cust
        )
        with r2:
            st.metric("Pending Balance (PKR)", f"{current_bal:,.0f}")
        with r3:
            rec_amt = st.number_input(
                "Payment Received (PKR)",
                min_value=0.0,
                max_value=current_bal,
                value=min(500.0, current_bal),
                step=50.0,
            )

        if st.button("Record Recovery"):
            ok, msg = recover_udhaar(rec_cust, rec_amt)
            if ok:
                st.success(msg)
                st.rerun()
            else:
                st.error(msg)
    else:
        st.info("No pending udhaar accounts.")

# ===================== PAGE 2: PRODUCTS & RATES (MAIN SCREEN) =====================
elif nav_page == "Products & Rates":
    st.markdown('<div class="sec-title">Product Catalog & Bulk Rate Editor</div>', unsafe_allow_html=True)
    st.caption("Edit rates directly in the table or add multiple new items at once, then save.")

    prod_df = pd.DataFrame(
        [{"Product Name": k, "Rate (PKR)": float(v)} for k, v in st.session_state.products.items()]
    )
    edited_df = st.data_editor(
        prod_df,
        num_rows="dynamic",
        use_container_width=True,
        hide_index=True,
        column_config={
            "Product Name": st.column_config.TextColumn("Product Name", required=True),
            "Rate (PKR)": st.column_config.NumberColumn(
                "Rate (PKR)", min_value=0.0, step=10.0, format="%.0f"
            ),
        },
    )

    if st.button("Save Product Catalog"):
        updated = {}
        for _, row in edited_df.iterrows():
            name = str(row.get("Product Name", "")).strip()
            rate = row.get("Rate (PKR)", 0.0)
            if name and name.lower() != "none" and pd.notna(rate):
                updated[name] = float(rate)
        if updated:
            st.session_state.products = updated
            save_data()
            st.success(f"Saved {len(updated)} products.")
            st.rerun()
        else:
            st.warning("Keep at least one valid product.")

# ===================== PAGE 3: ANALYTICS DASHBOARD =====================
elif nav_page == "Analytics Dashboard":
    mode_filter = st.selectbox(
        "Filter by Payment Mode",
        options=["All Modes", "Cash", "Card", "Udhaar"],
    )

    if not df_tx.empty and mode_filter != "All Modes":
        filtered_tx = df_tx[df_tx["Payment_Type"] == mode_filter].copy()
    else:
        filtered_tx = df_tx.copy()

    total_rev = float(filtered_tx["Total"].sum()) if not filtered_tx.empty else 0.0
    cash_total = (
        float(df_tx[df_tx["Payment_Type"] == "Cash"]["Total"].sum())
        if not df_tx.empty
        else 0.0
    )
    card_total = (
        float(df_tx[df_tx["Payment_Type"] == "Card"]["Total"].sum())
        if not df_tx.empty
        else 0.0
    )
    udhaar_total = (
        float(df_tx[df_tx["Payment_Type"] == "Udhaar"]["Total"].sum())
        if not df_tx.empty
        else 0.0
    )
    inv_total = (
        filtered_tx["Invoice_ID"].nunique()
        if (not filtered_tx.empty and "Invoice_ID" in filtered_tx.columns)
        else len(filtered_tx)
    )

    st.markdown('<div class="sec-title">Executive & Payment Analytics</div>', unsafe_allow_html=True)
    m1, m2, m3, m4, m5 = st.columns(5)
    m1.metric("Filtered Sales (PKR)", f"{total_rev:,.0f}")
    m2.metric("Cash Sales (PKR)", f"{cash_total:,.0f}")
    m3.metric("Card / POS (PKR)", f"{card_total:,.0f}")
    m4.metric("Udhaar Sales (PKR)", f"{udhaar_total:,.0f}")
    m5.metric("Invoices Count", f"{inv_total}")

    if not filtered_tx.empty:
        chart_df = filtered_tx.copy()
        chart_df["Total"] = pd.to_numeric(chart_df["Total"], errors="coerce").fillna(0.0)
        chart_df["Entry"] = [f"#{i + 1}" for i in range(len(chart_df))]
        chart_df["Cumulative Sales (PKR)"] = chart_df["Total"].cumsum()

        g1, g2 = st.columns(2)
        with g1:
            st.markdown('<div class="sec-title">Cumulative Sales Curve</div>', unsafe_allow_html=True)
            st.line_chart(
                chart_df.set_index("Entry")[["Cumulative Sales (PKR)"]],
                height=300,
                use_container_width=True,
            )
        with g2:
            st.markdown('<div class="sec-title">Cash vs Card vs Udhaar</div>', unsafe_allow_html=True)
            mode_grp = df_tx.groupby("Payment_Type")["Total"].sum()
            st.bar_chart(
                pd.DataFrame({"Amount (PKR)": mode_grp}),
                height=300,
                use_container_width=True,
            )

        g3, g4 = st.columns(2)
        with g3:
            st.markdown('<div class="sec-title">Top Products by Sales</div>', unsafe_allow_html=True)
            top_p = (
                chart_df.groupby("Item")["Total"]
                .sum()
                .sort_values(ascending=False)
                .head(7)
            )
            st.bar_chart(
                pd.DataFrame({"Revenue (PKR)": top_p}),
                height=300,
                use_container_width=True,
            )
        with g4:
            st.markdown('<div class="sec-title">Top Customers</div>', unsafe_allow_html=True)
            top_c = (
                chart_df.groupby("Customer")["Total"]
                .sum()
                .sort_values(ascending=False)
                .head(7)
            )
            st.bar_chart(
                pd.DataFrame({"Total Billed (PKR)": top_c}),
                height=300,
                use_container_width=True,
            )
    else:
        st.info("No transactions found for this payment filter.")

# ===================== PAGE 4: LEDGER & UDHAAR KHATA =====================
elif nav_page == "Ledger & Khata":
    st.markdown('<div class="sec-title">All Transactions Ledger</div>', unsafe_allow_html=True)
    if not df_tx.empty:
        st.dataframe(df_tx, use_container_width=True, hide_index=True)

        del_idx = st.selectbox(
            "Select Entry to Delete",
            options=list(range(len(st.session_state.transactions))),
            format_func=lambda i: f"#{i+1} | {st.session_state.transactions[i].get('Invoice_ID', '')} | {st.session_state.transactions[i]['Customer']} | {st.session_state.transactions[i]['Payment_Type']} | {st.session_state.transactions[i]['Total']:,.0f}",
        )
        if st.button("Delete Entry"):
            st.session_state.transactions.pop(del_idx)
            save_data()
            st.success("Entry deleted.")
            st.rerun()

        csv_bytes = df_tx.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="Export Ledger CSV",
            data=csv_bytes,
            file_name="pos_transactions.csv",
            mime="text/csv",
        )
    else:
        st.info("No transactions recorded yet.")

    st.markdown('<div class="sec-title">Udhaar Khata</div>', unsafe_allow_html=True)
    if not df_udhaar.empty:
        st.dataframe(df_udhaar, use_container_width=True, hide_index=True)
    else:
        st.info("No udhaar records.")
