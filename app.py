import streamlit as st
import pandas as pd
from pathlib import Path

st.set_page_config(
    page_title="UPI Sentinel | Fraud Intelligence",
    page_icon="🛡️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #07111f, #10243b, #10172b);
    color: #f2f7ff;
}
[data-testid="stSidebar"] {
    background-color: #0b1728;
}
h1, h2, h3 {
    color: #43e8d0 !important;
}
div[data-testid="stMetric"] {
    background: #172941;
    border: 1px solid #31506c;
    border-radius: 14px;
    padding: 18px;
}
div[data-testid="stMetricValue"] {
    color: #43e8d0;
}
</style>
""", unsafe_allow_html=True)

ROOT = Path(__file__).resolve().parent

@st.cache_data
def load_data(path, modified):
    return pd.read_csv(path, low_memory=False)

st.markdown("# 🛡️ UPI SENTINEL")
st.markdown("### INTELLIGENT DIGITAL PAYMENT FRAUD DETECTION")
st.caption("A data-driven view of UPI payment activity and recorded fraud patterns.")
st.divider()

csv_files = list((ROOT / "data").rglob("*.csv")) if (ROOT / "data").exists() else []
dataset = None

for file in csv_files:
    try:
        preview = pd.read_csv(file, nrows=2)
        if "fraud_flag" in [str(c).strip().lower() for c in preview.columns]:
            dataset = file
            break
    except Exception:
        pass

if dataset is None:
    st.error("Dataset not found. Place your UPI transaction CSV inside the data folder.")
    st.write("CSV files discovered:", [str(p.relative_to(ROOT)) for p in csv_files])
    st.stop()

try:
    df = load_data(str(dataset), dataset.stat().st_mtime)
except Exception as error:
    st.error(f"Could not load dataset: {error}")
    st.stop()

df.columns = df.columns.astype(str).str.strip()
columns = {c.lower(): c for c in df.columns}
target = columns.get("fraud_flag")
amount = columns.get("amount (inr)")
tx_type = columns.get("transaction type")
merchant = columns.get("merchant_category")

if target is None:
    st.error("The fraud_flag column is missing.")
    st.write("Available columns:", list(df.columns))
    st.stop()

df["_fraud"] = pd.to_numeric(df[target], errors="coerce")
df = df[df["_fraud"].isin([0, 1])].copy()
df["_fraud"] = df["_fraud"].astype(int)

if amount:
    df["_amount"] = pd.to_numeric(df[amount], errors="coerce")

st.success(f"Dataset loaded: {dataset.name}")

st.sidebar.title("🎛️ Dashboard Controls")
status = st.sidebar.selectbox(
    "Transaction Status",
    ["All Transactions", "Genuine Only", "Fraud Only"]
)

view = df.copy()

if status == "Genuine Only":
    view = view[view["_fraud"] == 0]
elif status == "Fraud Only":
    view = view[view["_fraud"] == 1]

if tx_type:
    choices = ["All Types"] + sorted(view[tx_type].dropna().astype(str).unique())
    selected_type = st.sidebar.selectbox("Transaction Type", choices)
    if selected_type != "All Types":
        view = view[view[tx_type].astype(str) == selected_type]

if merchant:
    choices = ["All Categories"] + sorted(view[merchant].dropna().astype(str).unique())
    selected_merchant = st.sidebar.selectbox("Merchant Category", choices)
    if selected_merchant != "All Categories":
        view = view[view[merchant].astype(str) == selected_merchant]

total = len(view)
fraud = int((view["_fraud"] == 1).sum())
genuine = int((view["_fraud"] == 0).sum())
rate = fraud / total * 100 if total else 0

st.markdown("## ✦ Security Overview")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total Transactions", f"{total:,}")
c2.metric("Recorded Fraud", f"{fraud:,}")
c3.metric("Genuine Payments", f"{genuine:,}")
c4.metric("Fraud Rate", f"{rate:.3f}%")

if amount:
    st.caption(f"Transaction value in current view: ₹{view['_amount'].sum():,.2f}")

st.divider()
st.markdown("## 📊 Fraud Analytics")
left, right = st.columns(2)

with left:
    st.subheader("Transaction Composition")
    st.bar_chart(pd.DataFrame({
        "Transactions": [genuine, fraud]
    }, index=["Genuine", "Fraud"]), color="#43e8d0")

with right:
    st.subheader("Recorded Fraud vs Genuine")
    st.dataframe(pd.DataFrame({
        "Status": ["Genuine", "Fraud"],
        "Transactions": [genuine, fraud],
        "Share (%)": [
            genuine / total * 100 if total else 0,
            fraud / total * 100 if total else 0
        ]
    }).style.format({"Share (%)": "{:.3f}%"}), use_container_width=True)

st.divider()
st.markdown("## 🔍 Payment Intelligence")
left, right = st.columns(2)

with left:
    st.subheader("Fraud by Transaction Type")
    if tx_type:
        summary = view.groupby(tx_type).agg(
            Transactions=("_fraud", "size"),
            Fraud=("_fraud", "sum")
        ).sort_values("Fraud", ascending=False)
        st.dataframe(summary, use_container_width=True)
    else:
        st.info("Transaction type column unavailable.")

with right:
    st.subheader("Fraud by Merchant Category")
    if merchant:
        summary = view.groupby(merchant).agg(
            Transactions=("_fraud", "size"),
            Fraud=("_fraud", "sum")
        ).sort_values("Fraud", ascending=False)
        st.dataframe(summary, use_container_width=True)
    else:
        st.info("Merchant category column unavailable.")

if amount:
    st.divider()
    st.markdown("## 💸 Transaction Amount Analysis")
    amount_data = view[["_amount", "_fraud"]].dropna().copy()
    if not amount_data.empty:
        amount_data["Status"] = amount_data["_fraud"].map({
            0: "Genuine",
            1: "Fraud"
        })
        st.bar_chart(
            amount_data.groupby("Status")["_amount"].mean(),
            color="#70b7ff"
        )
        st.caption("Average recorded transaction amount by status.")

st.divider()
st.markdown("## 🧭 Transaction Explorer")
search = st.text_input("Search transaction ID or payment category")
results = view.copy()

id_col = columns.get("transaction_id")
search_cols = [c for c in [id_col, tx_type, merchant] if c]

if search.strip() and search_cols:
    mask = pd.Series(False, index=results.index)
    for col in search_cols:
        mask |= results[col].astype(str).str.contains(
            search.strip(), case=False, regex=False, na=False
        )
    results = results[mask]

results["Recorded Status"] = results["_fraud"].map({
    0: "Genuine",
    1: "Fraud"
})

display_cols = [c for c in [id_col, amount, tx_type, merchant, "Recorded Status"] if c]
if not display_cols:
    display_cols = [c for c in results.columns if not c.startswith("_")][:8]

st.caption(f"{len(results):,} matching records")
st.dataframe(results[display_cols].head(100), use_container_width=True, hide_index=True)

st.download_button(
    "⬇️ Download Filtered Transactions",
    data=results.drop(columns=["_fraud", "_amount"], errors="ignore").to_csv(index=False),
    file_name="UPI_Sentinel_Transactions.csv",
    mime="text/csv"
)

st.divider()
st.caption("UPI SENTINEL | Python • Pandas • Streamlit")
st.caption("Historical dataset analysis only — this dashboard does not block payments or provide live fraud detection.")
