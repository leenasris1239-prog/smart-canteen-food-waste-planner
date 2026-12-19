
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import streamlit as st
import pandas as pd
import plotly.express as px

from src.config import ITEMS, DATA_DIR, RESULTS_DIR
from src.data_generator import generate_dataset
from src.preprocessing import clean_and_validate
from src.decision_engine import recommend_quantities, evaluate_policy
from src.manager_override import save_override


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Smart Canteen | Analytics",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# PROFESSIONAL DASHBOARD THEME
# --------------------------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #F3F6FB;
    color: #17243A;
    font-family: 'Segoe UI', sans-serif;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1500px;
}

/* Main text visibility */
.stApp p,
.stApp label,
.stApp li,
.stApp span {
    color: #26364F;
}

/* Main headings */
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #14243D !important;
    -webkit-text-fill-color: #14243D !important;
    font-weight: 750 !important;
}

h1 {
    font-size: 2.25rem !important;
}

h2 {
    font-size: 1.55rem !important;
}

h3 {
    font-size: 1.2rem !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #14243D;
    border-right: 1px solid #253B5C;
}

section[data-testid="stSidebar"] * {
    color: #F8FAFC !important;
}


/* Sidebar title visibility fix */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    font-weight: 800 !important;
}

/* Sidebar normal text */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
}


section[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: transparent;
    border-radius: 8px;
    padding: 7px 9px;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #263B5B;
}

section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
    color: #B7C7DD !important;
}

/* Metric cards */
[data-testid="stMetric"] {
    background: #FFFFFF;
    border: 1px solid #DCE5F0;
    border-radius: 14px;
    padding: 19px 20px;
    box-shadow: 0 3px 12px rgba(20, 36, 61, 0.05);
}

[data-testid="stMetricLabel"] {
    color: #52647D !important;
    font-size: 0.91rem !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: #14243D !important;
    font-weight: 750 !important;
    font-size: 1.8rem !important;
}

/* Content cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border-color: #DCE5F0;
    border-radius: 14px;
}

/* Buttons */
.stButton > button,
.stDownloadButton > button {
    background: #2457D6 !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 9px;
    font-weight: 650;
    padding: 0.55rem 1.1rem;
}

.stButton > button *,
.stDownloadButton > button * {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: #1745B5 !important;
}

/* Inputs */
.stTextInput input,
.stNumberInput input,
.stSelectbox div[data-baseweb="select"],
.stTextArea textarea {
    background: #FFFFFF !important;
    color: #17243A !important;
    border-color: #CBD5E1;
    border-radius: 8px;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    background: #FFFFFF !important;
    border: 1px solid #DCE5F0;
    border-radius: 10px;
}

/* Alerts */
[data-testid="stAlert"] {
    background-color: #FFF7E6 !important;
    border: 1px solid #F0C36D !important;
    border-radius: 10px;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] span {
    color: #59400B !important;
    -webkit-text-fill-color: #59400B !important;
    font-weight: 600 !important;
}

/* Captions */
.stApp [data-testid="stCaptionContainer"] p {
    color: #52647D !important;
}

/* Dividers */
hr {
    border-color: #DCE5F0;
}

/* Top header */
.hero {
    background: linear-gradient(115deg, #14243D, #2457D6);
    padding: 27px 30px;
    border-radius: 17px;
    margin-bottom: 25px;
    box-shadow: 0 5px 18px rgba(20, 36, 61, 0.12);
}

.hero h1 {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    margin: 0;
    font-size: 2rem !important;
    font-weight: 750 !important;
}

.hero p {
    color: #F8FAFC !important;
    -webkit-text-fill-color: #F8FAFC !important;
    margin-top: 8px;
    margin-bottom: 0;
    font-size: 0.98rem;
}

/* Section heading */
.section-heading {
    color: #14243D !important;
    font-size: 1.35rem;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 12px;
}

/* Professional ON/OFF toggles */
div[data-testid="stToggle"] {
    background: #FFFFFF;
    border: 1px solid #CBD5E1;
    border-radius: 12px;
    padding: 14px 16px;
    margin: 10px 0;
    min-height: 55px;
    box-shadow: 0 2px 6px rgba(20, 36, 61, 0.04);
}

div[data-testid="stToggle"] label {
    color: #17243A !important;
    font-size: 15px !important;
    font-weight: 700 !important;
}

div[data-testid="stToggle"] button[role="switch"] {
    min-width: 48px !important;
    min-height: 26px !important;
    background-color: #CBD5E1 !important;
    border: 2px solid #94A3B8 !important;
}

div[data-testid="stToggle"] button[role="switch"][aria-checked="true"] {
    background-color: #0D9488 !important;
    border-color: #0D9488 !important;
}

div[data-testid="stToggle"] button[role="switch"][aria-checked="false"] {
    background-color: #CBD5E1 !important;
    border-color: #94A3B8 !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #52647D !important;
    font-size: 0.88rem;
    padding: 28px 0 8px 0;
    margin-top: 35px;
    border-top: 1px solid #DCE5F0;
}

.footer strong {
    color: #14243D !important;
    font-size: 0.95rem;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DATA LOADING
# --------------------------------------------------

@st.cache_data
def load_data():
    path = DATA_DIR / "synthetic_canteen_data.csv"

    if not path.exists():
        return generate_dataset()

    return pd.read_csv(path)


@st.cache_resource
def load_trained():
    try:
        import joblib
        p = ROOT / "models" / "demand_model.joblib"

        return joblib.load(p)["pipeline"] if p.exists() else None

    except Exception:
        return None


df = load_data()


# --------------------------------------------------
# CHART THEME
# --------------------------------------------------

def style_chart(fig, height=390):

    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        font=dict(
            family="Segoe UI",
            size=12,
            color="#26364F"
        ),
        title_font=dict(
            size=17,
            color="#14243D"
        ),
        margin=dict(l=20, r=20, t=55, b=30),
        legend=dict(
            bgcolor="rgba(255,255,255,0)",
            font=dict(color="#26364F")
        ),
        hoverlabel=dict(
            bgcolor="#14243D",
            font_color="white"
        )
    )

    fig.update_xaxes(
        showgrid=False,
        linecolor="#DCE5F0",
        tickfont=dict(color="#52647D")
    )

    fig.update_yaxes(
        gridcolor="#E9EEF5",
        zerolinecolor="#DCE5F0",
        tickfont=dict(color="#52647D")
    )

    return fig


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

with st.sidebar:

    st.markdown("# 🥗 SMART CANTEEN")
    st.caption("FOOD WASTE INTELLIGENCE")

    st.markdown("---")

    page = st.radio(
        "NAVIGATION",
        [
            "Overview",
            "Demand Forecast",
            "Preparation Planner",
            "Scenario Simulator",
            "Inventory Audit",
            "Manager Controls",
            "Model Evaluation"
        ],
        label_visibility="visible"
    )

    st.markdown("---")

    st.markdown("**PROJECT INFORMATION**")
    st.caption("ML-05 | Demand Forecast + Decision Analytics")
    st.caption("Smart food preparation and waste reduction")

    st.markdown("---")
    st.caption("Version 1.0 | Demonstration Dashboard")


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>🥗 Smart Canteen Analytics</h1>
    <p>
        Intelligent demand forecasting · Food waste monitoring ·
        Preparation decision support
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# OVERVIEW
# --------------------------------------------------

if page == "Overview":

    st.markdown("## Dashboard Overview")
    st.caption("Monitor preparation, sales and food waste performance.")

    total_p = int(df.units_prepared.sum())
    total_s = int(df.units_sold.sum())
    total_l = int(df.leftover_units.sum())

    waste = 100 * total_l / max(total_p, 1)

    a, b, c, d = st.columns(4)

    a.metric("🍱 Units Prepared", f"{total_p:,}")
    b.metric("🛒 Units Sold", f"{total_s:,}")
    c.metric("♻️ Leftovers", f"{total_l:,}")
    d.metric("📊 Leftover Rate", f"{waste:.1f}%")

    st.markdown(
        '<div class="section-heading">Daily Canteen Performance</div>',
        unsafe_allow_html=True
    )

    daily = df.groupby(
        "service_date", as_index=False
    )[["units_prepared", "units_sold", "leftover_units"]].sum()

    fig = px.line(
        daily,
        x="service_date",
        y=["units_prepared", "units_sold", "leftover_units"],
        markers=True,
        color_discrete_sequence=["#2563EB", "#0D9488", "#F59E0B"],
        labels={
            "service_date": "Service Date",
            "value": "Units",
            "variable": "Category"
        }
    )

    st.plotly_chart(style_chart(fig, 420), use_container_width=True)

    st.markdown(
        '<div class="section-heading">Item Performance</div>',
        unsafe_allow_html=True
    )

    by_item = df.groupby(
        "item_name", as_index=False
    )[["units_sold", "leftover_units"]].sum()

    by_item = by_item.sort_values("units_sold", ascending=False)

    fig = px.bar(
        by_item,
        x="item_name",
        y=["units_sold", "leftover_units"],
        barmode="group",
        color_discrete_sequence=["#2563EB", "#F59E0B"],
        labels={
            "item_name": "Menu Item",
            "value": "Units",
            "variable": "Category"
        }
    )

    st.plotly_chart(style_chart(fig, 420), use_container_width=True)

    st.info(
        "Monitor canteen performance and identify opportunities "
        "to improve food preparation and reduce waste."
    )


# --------------------------------------------------
# DEMAND FORECAST
# --------------------------------------------------

elif page == "Demand Forecast":

    st.markdown("## Demand Forecast")
    st.caption(
        "Estimate next-service demand using historical patterns and model predictions."
    )

    item = st.selectbox(
        "Select menu item",
        ITEMS,
        format_func=lambda x: x["item_name"]
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        event = st.toggle("Campus event", False)

    with col2:
        exam = st.toggle("Exam period", False)

    with col3:
        weather = st.selectbox(
            "Weather",
            ["Sunny", "Cloudy", "Rainy"]
        )

    item_df = df[df.item_id == item["item_id"]].copy()
    recent = item_df.tail(14)

    base = float(recent.actual_demand.mean())

    factor = (
        (1.22 if event else 1)
        * (1.15 if exam else 1)
        * (
            0.9
            if weather == "Rainy"
            and item["item_id"] in {"I09", "I12"}
            else 1
        )
    )

    model = load_trained()
    forecast = None

    if model is not None:

        from src.modeling import CAT, NUM

        latest = item_df.iloc[-1]

        row = {
            "item_id": item["item_id"],
            "meal_slot": item["meal_slot"],
            "day_of_week": pd.Timestamp.today().dayofweek,
            "is_weekend": int(pd.Timestamp.today().dayofweek >= 5),
            "event_flag": int(event),
            "exam_flag": int(exam),
            "weather_condition": weather,
            "temperature_c": 30,
            "lag_7": float(latest.actual_demand),
            "rolling_mean_7": base
        }

        try:
            forecast = float(
                model.predict(pd.DataFrame([row])[CAT + NUM])[0]
            )
        except Exception:
            forecast = base * factor

    else:
        forecast = base * factor

    st.markdown("### Forecast Result")

    a, b = st.columns(2)

    a.metric(
        "Estimated Next-Service Demand",
        f"{max(0, forecast):.0f} units"
    )

    b.metric(
        "14-Day Average Demand",
        f"{base:.0f} units"
    )

    st.caption(
        "Uses the trained model when available; otherwise displays "
        "a rolling-history scenario estimate."
    )

    st.markdown("### Recent Demand History")

    fig = px.line(
        recent,
        x="service_date",
        y=["actual_demand", "units_sold"],
        markers=True,
        color_discrete_sequence=["#2563EB", "#0D9488"],
        labels={
            "service_date": "Date",
            "value": "Units",
            "variable": "Demand Type"
        }
    )

    st.plotly_chart(style_chart(fig), use_container_width=True)


# --------------------------------------------------
# PREPARATION PLANNER
# --------------------------------------------------

elif page == "Preparation Planner":

    st.markdown("## Preparation Planner")
    st.caption(
        "Compare preparation quantities under three decision policies."
    )

    item = st.selectbox(
        "Select menu item",
        ITEMS,
        format_func=lambda x: x["item_name"]
    )

    sub = df[df.item_id == item["item_id"]]

    baseline = float(sub.tail(7).actual_demand.mean())
    forecast = baseline * 1.04

    rec = recommend_quantities(
        forecast,
        baseline,
        item["unit_food_cost"],
        item["selling_price"],
        item["shortage_penalty"],
        item["shelf_life_hours"],
        item["capacity"]
    )

    st.markdown("### Forecast Summary")

    a, b, c = st.columns(3)

    a.metric("7-Day Average", f"{baseline:.0f} units")
    b.metric("Illustrative Forecast", f"{forecast:.0f} units")
    c.metric(
        "Recommended Preparation",
        f"{rec['cost_sensitive_policy']} units"
    )

    st.markdown("### Forecast Interval")

    st.write(
        f"**Lower:** {rec['forecast_lower']} units"
        f"  |  **Upper:** {rec['forecast_upper']} units"
    )

    policies = pd.DataFrame([
        {
            "Policy": "Rolling Average",
            "Prepare": rec["rolling_average_policy"]
        },
        {
            "Policy": "ML / Central Forecast",
            "Prepare": rec["ml_median_policy"]
        },
        {
            "Policy": "Cost Sensitive",
            "Prepare": rec["cost_sensitive_policy"]
        }
    ])

    st.markdown("### Policy Comparison")

    st.dataframe(
        policies,
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        policies,
        x="Policy",
        y="Prepare",
        color="Policy",
        color_discrete_sequence=["#2563EB", "#0D9488", "#F59E0B"],
        text="Prepare"
    )

    fig.update_traces(textposition="outside")

    st.plotly_chart(style_chart(fig, 350), use_container_width=True)

    st.caption(
        "Preparation recommendations are estimated using recent demand, "
        "food costs and shortage considerations."
    )


# --------------------------------------------------
# SCENARIO SIMULATOR
# --------------------------------------------------

elif page == "Scenario Simulator":

    st.markdown("## Scenario Simulator")
    st.caption(
        "Explore how changes in demand and costs affect preparation decisions."
    )

    item = st.selectbox(
        "Select item",
        ITEMS,
        format_func=lambda x: x["item_name"]
    )

    sub = df[df.item_id == item["item_id"]]
    base = float(sub.tail(7).actual_demand.mean())

    st.markdown("### Scenario Assumptions")

    a, b = st.columns(2)

    with a:
        demand = st.slider(
            "Scenario demand",
            0, 250,
            int(round(base)),
            1
        )

        penalty = st.number_input(
            "Shortage penalty (₹/unit)",
            0.0, 500.0,
            float(item["shortage_penalty"])
        )

    with b:
        cost = st.number_input(
            "Unit food cost (₹)",
            0.0, 500.0,
            float(item["unit_food_cost"])
        )

        price = st.number_input(
            "Selling price (₹)",
            0.0, 1000.0,
            float(item["selling_price"])
        )

    event = st.toggle(
        "Event cancelled? (turn off event uplift)",
        False
    )

    if not event:
        demand = int(round(demand * 1.15))

    rec = recommend_quantities(
        demand,
        base,
        cost,
        price,
        penalty,
        item["shelf_life_hours"],
        item["capacity"]
    )

    rows = []

    for label, key in [
        ("Rolling Average", "rolling_average_policy"),
        ("ML Median", "ml_median_policy"),
        ("Cost Sensitive", "cost_sensitive_policy")
    ]:

        result = evaluate_policy(
            rec[key],
            demand,
            cost,
            penalty,
            price
        )

        rows.append({
            "Policy": label,
            **result
        })

    result_df = pd.DataFrame(rows)

    st.markdown("### Policy Comparison")

    st.dataframe(
        result_df,
        use_container_width=True,
        hide_index=True
    )

    fig = px.bar(
        result_df,
        x="Policy",
        y="total_cost",
        color="Policy",
        color_discrete_sequence=["#2563EB", "#0D9488", "#F59E0B"],
        text="total_cost",
        labels={"total_cost": "Total Estimated Cost"}
    )

    fig.update_traces(
        texttemplate="₹%{text:.2f}",
        textposition="outside"
    )

    st.plotly_chart(style_chart(fig, 380), use_container_width=True)

    st.caption(
        "Explore different demand and cost scenarios to compare "
        "preparation strategies and estimated expenses."
    )


# --------------------------------------------------
# INVENTORY AUDIT
# --------------------------------------------------

elif page == "Inventory Audit":

    st.markdown("## Inventory Audit")
    st.caption(
        "Review stock records and preparation-sales reconciliation."
    )

    audited = clean_and_validate(df)

    a, b, c = st.columns(3)

    a.metric("Total Records", f"{len(audited):,}")
    b.metric(
        "Reconciled Records",
        f"{int(audited.reconciliation_ok.sum()):,}"
    )
    c.metric(
        "Stock-out Records",
        f"{int(audited.stockout_flag.sum()):,}"
    )

    st.warning(
        "Stock-out days are censored: observed sales are a lower bound "
        "on true demand, not proof that demand equalled sales."
    )

    st.markdown("### Records Requiring Attention")

    st.dataframe(
        audited.loc[~audited.reconciliation_ok],
        use_container_width=True
    )

    st.download_button(
        "⬇ Download Audit CSV",
        audited.to_csv(index=False),
        "inventory_audit.csv",
        "text/csv"
    )


# --------------------------------------------------
# MANAGER CONTROLS
# --------------------------------------------------

elif page == "Manager Controls":

    st.markdown("## Manager Controls")
    st.caption(
        "Review and record manual preparation overrides."
    )

    item = st.selectbox(
        "Select menu item",
        ITEMS,
        format_func=lambda x: x["item_name"]
    )

    original = int(
        round(
            df[df.item_id == item["item_id"]]
            .tail(7).actual_demand.mean()
        )
    )

    st.metric(
        "Illustrative Original Recommendation",
        f"{original} units"
    )

    override = st.number_input(
        "Override preparation quantity",
        0,
        1000,
        original
    )

    reason = st.text_area(
        "Reason for override (required)",
        placeholder="Enter the reason for changing the recommendation..."
    )

    if st.button("💾 Save Manager Override", type="primary"):

        try:
            path = save_override(
                item["item_id"],
                original,
                override,
                reason
            )

            st.success(
                f"Override saved successfully: {path.relative_to(ROOT)}"
            )

        except Exception as e:
            st.error(str(e))

    p = RESULTS_DIR / "manager_overrides.csv"

    if p.exists():

        st.markdown("### Override History")

        st.dataframe(
            pd.read_csv(p),
            use_container_width=True
        )


# --------------------------------------------------
# MODEL EVALUATION
# --------------------------------------------------

elif page == "Model Evaluation":

    st.markdown("## Model Evaluation")
    st.caption(
        "Review model metrics and synthetic holdout predictions."
    )

    p = RESULTS_DIR / "model_metrics.csv"

    if p.exists():

        metrics = pd.read_csv(p)

        st.markdown("### Model Performance Metrics")

        st.dataframe(
            metrics.T.rename(columns={0: "Value"}),
            use_container_width=True
        )

        pred = RESULTS_DIR / "holdout_predictions.csv"

        if pred.exists():

            results = pd.read_csv(pred)

            st.markdown("### Actual vs Predicted Demand")

            fig = px.scatter(
                results,
                x="target",
                y="ml_prediction",
                color="item_name",
                title="Synthetic Holdout: Actual Demand vs ML Prediction",
                labels={
                    "target": "Actual Demand",
                    "ml_prediction": "ML Prediction"
                }
            )

            st.plotly_chart(
                style_chart(fig, 420),
                use_container_width=True
            )

            st.markdown("### Holdout Prediction Records")

            st.dataframe(
                results,
                use_container_width=True
            )

    else:

        st.warning(
            "Model metrics not found. Run "
            "`python -m src.train_model` from the project root."
        )

        st.code("py -m src.train_model")


# --------------------------------------------------
# PROFESSIONAL FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    Smart Canteen Analytics
    <br>
    <strong>Smarter Decisions. Better Preparation. Less Food Waste.</strong>
</div>
""", unsafe_allow_html=True)
