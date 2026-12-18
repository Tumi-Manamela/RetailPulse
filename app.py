import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# RetailPulse chart colour palette
RETAIL_COLORS = ["#16324F", "#159A9C", "#5B8DB8", "#8FB9C8", "#D5E5EA"]


# Consistent chart styling
sns.set_theme(
    style="whitegrid",
    font="sans-serif",
    rc={
        "axes.edgecolor": "#E1E7EF",
        "grid.color": "#E8EDF3",
        "grid.linewidth": 0.8,
        "axes.labelcolor": "#16324F",
        "text.color": "#16324F"
    }
)

st.set_page_config(
    page_title="RetailPulse | Retail Intelligence",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
    /* Main dashboard background */
    .stApp {
        background-color: #F5F7FA;
    }

    /* Main dashboard headings and text */
    [data-testid="stAppViewContainer"] .stMarkdown,
    [data-testid="stAppViewContainer"] .stMarkdown p,
    [data-testid="stAppViewContainer"] label,
    [data-testid="stAppViewContainer"] h1,
    [data-testid="stAppViewContainer"] h2,
    [data-testid="stAppViewContainer"] h3 {
        color: #16324F !important;
    }

    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: #16324F;
    }

    [data-testid="stSidebar"] * {
        color: #FFFFFF !important;
    }

    /* KPI cards */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E1E7EF;
    border-left: 4px solid #159A9C;
    box-shadow: 0 3px 10px rgba(22, 50, 79, 0.06);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

div[data-testid="stMetric"]:hover {
    transform: translateY(-3px);
    box-shadow: 0 6px 16px rgba(22, 50, 79, 0.12);
}

div[data-testid="stMetric"] label {
    color: #64748B !important;
    font-size: 14px !important;
}

div[data-testid="stMetric"] [data-testid="stMetricValue"] {
    color: #16324F !important;
    font-size: 28px !important;
    font-weight: 700 !important;
}
</style>
""", unsafe_allow_html=True)
# Dashboard navigation
st.sidebar.title("RetailPulse")
st.sidebar.markdown("Retail Intelligence Platform")

page = st.sidebar.radio(
    "Navigate",
    [
        "Executive Overview",
        "Sales Analysis",
        "Returns Analysis",
        "Inventory Analysis",
        "Supplier Analysis",
        "Interactive Explorers"
    ]
)
st.title("RetailPulse")
st.markdown(
    "### Retail Intelligence Platform"
)

st.markdown(
    "Explore retail sales performance, customer returns, "
    "inventory trends and supplier insights through interactive analytics."
)

st.divider()

# Load cleaned datasets
@st.cache_data
def load_data():
    sales = pd.read_csv(
        "data/processed/cleaned_sales.csv",
        parse_dates=["Transaction Date"]
    )

    inventory = pd.read_csv(
        "data/processed/cleaned_inventory.csv",
        parse_dates=["Start Date", "End Date"]
    )

    return sales, inventory


sales, inventory = load_data()
if page == "Executive Overview":


    # Dataset overview
    
    st.header("Dataset Overview")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Sales Dataset")
        st.metric("Total Sales Records", f"{len(sales):,}")
        st.metric("Unique Stores", f"{sales['Store'].nunique():,}")
        st.metric("Unique Products", f"{sales['Product No'].nunique():,}")

    with col2:
        st.subheader("Inventory Dataset")
        st.metric("Inventory Records", f"{len(inventory):,}")
        st.metric("Unique Stores", f"{inventory['Store'].nunique():,}")
        st.metric("Unique Products", f"{inventory['Product No'].nunique():,}")

        # Sales performance calculations
    gross_sales = sales.loc[
        sales["Is Return"] == 0, "Sales Amount"
    ].sum()

    total_returns = abs(
        sales.loc[
            sales["Is Return"] == 1, "Sales Amount"
        ].sum()
    )

    net_sales = sales["Sales Amount"].sum()

    total_cogs = sales["Cogs"].sum()

    gross_profit = net_sales - total_cogs

    profit_margin = (
        gross_profit / net_sales * 100
        if net_sales != 0 else 0
    )

    return_rate = (
        total_returns / gross_sales * 100
        if gross_sales != 0 else 0
    )

    # Executive overview
    st.divider()
    st.header("Executive Overview")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Gross Sales", f"{gross_sales:,.2f}")
        st.metric("Net Sales", f"{net_sales:,.2f}")

    with col2:
        st.metric("Total Returns", f"{total_returns:,.2f}")
        st.metric("Return Value Rate", f"{return_rate:.2f}%")

    with col3:
        st.metric("Gross Profit", f"{gross_profit:,.2f}")
        st.metric("Gross Profit Margin", f"{profit_margin:.2f}%")

if page == "Sales Analysis":

        # Monthly sales trend
    
    st.header("Monthly Sales Performance")

    monthly_sales = (
        sales.groupby(sales["Transaction Date"].dt.to_period("M"))
        ["Sales Amount"]
        .sum()
        .reset_index()
    )

    monthly_sales["Transaction Date"] = (
        monthly_sales["Transaction Date"].astype(str)
    )

    fig, ax = plt.subplots(figsize=(12, 5))

    sns.lineplot(
    data=monthly_sales,
    x="Transaction Date",
    y="Sales Amount",
    marker="o",
    linewidth=2.5,
    color=RETAIL_COLORS[0],
    markerfacecolor=RETAIL_COLORS[1],
    markeredgecolor=RETAIL_COLORS[1],
    ax=ax
)

    ax.set_title("Monthly Net Sales Trend")
    ax.set_xlabel("Month")
    ax.set_ylabel("Net Sales")
    plt.xticks(rotation=45)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    # Sales by product division
    st.divider()
    st.header("Sales by Product Division")

    division_sales = (
        sales.groupby("Product Division")
        .agg(
            Net_Sales=("Sales Amount", "sum"),
            Net_Quantity=("Qty Sold", "sum")
        )
        .reset_index()
        .sort_values("Net_Sales", ascending=False)
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.barplot(
    data=division_sales,
    x="Product Division",
    y="Net_Sales",
    hue="Product Division",
    palette=RETAIL_COLORS[:3],
    legend=False,
    ax=ax
)

    ax.set_title("Net Sales by Product Division")
    ax.set_xlabel("Product Division")
    ax.set_ylabel("Net Sales")
    plt.xticks(rotation=15)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        division_sales.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Top 10 product categories
    st.divider()
    st.header("Top 10 Product Categories")

    category_sales = (
        sales.groupby("Product Category")
        .agg(
            Net_Sales=("Sales Amount", "sum"),
            Net_Quantity=("Qty Sold", "sum")
        )
        .reset_index()
        .sort_values("Net_Sales", ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(12, 6))

    sns.barplot(
    data=category_sales,
    x="Net_Sales",
    y="Product Category",
    color=RETAIL_COLORS[1],
    ax=ax
)

    ax.set_title("Top 10 Product Categories by Net Sales")
    ax.set_xlabel("Net Sales")
    ax.set_ylabel("Product Category")
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        category_sales.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Store performance
    st.divider()
    st.header("Top 10 Stores by Net Sales")

    store_sales = (
        sales.groupby("Store")
        .agg(
            Net_Sales=("Sales Amount", "sum"),
            Net_Quantity=("Qty Sold", "sum"),
            Sales_Records=("Sales Amount", "count")
        )
        .reset_index()
        .sort_values("Net_Sales", ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(11, 6))

    sns.barplot(
    data=store_sales,
    x="Net_Sales",
    y="Store",
    color=RETAIL_COLORS[2],
    ax=ax
)

    ax.set_title("Top 10 Stores by Net Sales")
    ax.set_xlabel("Net Sales")
    ax.set_ylabel("Store")
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        store_sales.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Sales by pricing type
    st.divider()
    st.header("Sales by Pricing Type")

    sales_type_analysis = (
        sales.groupby("Sales Type")
        .agg(
            Net_Sales=("Sales Amount", "sum"),
            Net_Quantity=("Qty Sold", "sum"),
            Sales_Records=("Sales Amount", "count")
        )
        .reset_index()
        .sort_values("Net_Sales", ascending=False)
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.barplot(
    data=sales_type_analysis,
    x="Sales Type",
    y="Net_Sales",
    hue="Sales Type",
    palette=RETAIL_COLORS,
    legend=False,
    ax=ax
)

    ax.set_title("Net Sales by Pricing Type")
    ax.set_xlabel("Sales Type")
    ax.set_ylabel("Net Sales")
    plt.xticks(rotation=20)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        sales_type_analysis.round(2),
        use_container_width=True,
        hide_index=True
    )

if page == "Returns Analysis":

    # Returns analysis
    
    st.header("Returns Analysis")

    returns = sales[sales["Is Return"] == 1].copy()

    returns_by_division = (
        returns.groupby("Product Division")
        .agg(
            Return_Value=("Sales Amount", lambda x: abs(x.sum())),
            Returned_Quantity=("Qty Sold", lambda x: abs(x.sum())),
            Return_Records=("Sales Amount", "count")
        )
        .reset_index()
        .sort_values("Return_Value", ascending=False)
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.barplot(
    data=returns_by_division,
    x="Product Division",
    y="Return_Value",
    hue="Product Division",
    palette=RETAIL_COLORS[:3],
    legend=False,
    ax=ax
)

    ax.set_title("Return Value by Product Division")
    ax.set_xlabel("Product Division")
    ax.set_ylabel("Return Value")
    plt.xticks(rotation=15)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        returns_by_division.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Return rate by product division
    st.subheader("Return Rate by Product Division")

    division_returns = (
        sales.groupby("Product Division")
        .agg(
            Gross_Sales=(
                "Sales Amount",
                lambda x: x[sales.loc[x.index, "Is Return"] == 0].sum()
            ),
            Return_Value=(
                "Sales Amount",
                lambda x: abs(x[sales.loc[x.index, "Is Return"] == 1].sum())
            )
        )
        .reset_index()
    )

    division_returns["Return_Rate (%)"] = (
        division_returns["Return_Value"] /
        division_returns["Gross_Sales"] * 100
    )

    division_returns = division_returns.sort_values(
        "Return_Rate (%)", ascending=False
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.barplot(
    data=division_returns,
    x="Product Division",
    y="Return_Rate (%)",
    hue="Product Division",
    palette=RETAIL_COLORS[:3],
    legend=False,
    ax=ax
)

    ax.set_title("Return Value Rate by Product Division")
    ax.set_xlabel("Product Division")
    ax.set_ylabel("Return Rate (%)")
    plt.xticks(rotation=15)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        division_returns.round(2),
        use_container_width=True,
        hide_index=True
    )

if page == "Inventory Analysis":

    # Inventory overview
    
    st.header("Inventory Overview")

    total_stock_quantity = inventory["Qty on hand"].sum()

    stock_selling_value = inventory["Stocks Selling Amount"].sum()

    stock_cost_value = inventory["Cost of Stocks"].sum()

    potential_inventory_margin = (
        stock_selling_value - stock_cost_value
    )

    negative_stock_records = inventory["Negative Stock Flag"].sum()

    zero_stock_records = inventory["Zero Stock Flag"].sum()

    clearance_records = (
        inventory["Stock Status"] == "Clearance"
    ).sum()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Stock Quantity", f"{total_stock_quantity:,}")
        st.metric("Stock Selling Value", f"{stock_selling_value:,.2f}")

    with col2:
        st.metric("Stock Cost Value", f"{stock_cost_value:,.2f}")
        st.metric("Potential Inventory Margin", f"{potential_inventory_margin:,.2f}")

    with col3:
        st.metric("Negative Stock Records", f"{negative_stock_records:,}")
        st.metric("Zero Stock Records", f"{zero_stock_records:,}")
        st.metric("Clearance Records", f"{clearance_records:,}")

        # Stock distribution by status
    st.divider()
    st.subheader("Inventory Distribution by Stock Status")

    stock_status = (
        inventory.groupby("Stock Status")
        .agg(
            Inventory_Records=("Product No", "count"),
            Total_Quantity=("Qty on hand", "sum"),
            Stock_Selling_Value=("Stocks Selling Amount", "sum")
        )
        .reset_index()
        .sort_values("Inventory_Records", ascending=False)
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.barplot(
    data=stock_status,
    x="Stock Status",
    y="Inventory_Records",
    hue="Stock Status",
    palette=RETAIL_COLORS,
    legend=False,
    ax=ax
)

    ax.set_title("Inventory Records by Stock Status")
    ax.set_xlabel("Stock Status")
    ax.set_ylabel("Number of Records")
    plt.xticks(rotation=15)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        stock_status.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Inventory by product division
    
    st.subheader("Inventory by Product Division")

    inventory_by_division = (
        inventory.groupby("Product Division")
        .agg(
            Inventory_Records=("Product No", "count"),
            Unique_Products=("Product No", "nunique"),
            Total_Quantity=("Qty on hand", "sum"),
            Stock_Selling_Value=("Stocks Selling Amount", "sum"),
            Stock_Cost_Value=("Cost of Stocks", "sum")
        )
        .reset_index()
        .sort_values("Stock_Selling_Value", ascending=False)
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    sns.barplot(
    data=inventory_by_division,
    x="Product Division",
    y="Stock_Selling_Value",
    hue="Product Division",
    palette=RETAIL_COLORS[:3],
    legend=False,
    ax=ax
)

    ax.set_title("Inventory Selling Value by Product Division")
    ax.set_xlabel("Product Division")
    ax.set_ylabel("Stock Selling Value")
    plt.xticks(rotation=15)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        inventory_by_division.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Top 10 inventory categories
    st.divider()
    st.subheader("Top 10 Product Categories by Inventory Value")

    inventory_categories = (
        inventory.groupby("Product Category")
        .agg(
            Total_Quantity=("Qty on hand", "sum"),
            Stock_Selling_Value=("Stocks Selling Amount", "sum"),
            Stock_Cost_Value=("Cost of Stocks", "sum")
        )
        .reset_index()
        .sort_values("Stock_Selling_Value", ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(12, 6))

    sns.barplot(
    data=inventory_categories,
    x="Stock_Selling_Value",
    y="Product Category",
    color=RETAIL_COLORS[1],
    ax=ax
)

    ax.set_title("Top 10 Categories by Inventory Selling Value")
    ax.set_xlabel("Stock Selling Value")
    ax.set_ylabel("Product Category")
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        inventory_categories.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Top 10 stores by inventory value
    st.divider()
    st.subheader("Top 10 Stores by Inventory Value")

    inventory_by_store = (
        inventory.groupby("Store")
        .agg(
            Inventory_Records=("Product No", "count"),
            Unique_Products=("Product No", "nunique"),
            Total_Quantity=("Qty on hand", "sum"),
            Stock_Selling_Value=("Stocks Selling Amount", "sum"),
            Stock_Cost_Value=("Cost of Stocks", "sum")
        )
        .reset_index()
        .sort_values("Stock_Selling_Value", ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(11, 6))

    sns.barplot(
    data=inventory_by_store,
    x="Stock_Selling_Value",
    y="Store",
    color=RETAIL_COLORS[2],
    ax=ax
)

    ax.set_title("Top 10 Stores by Inventory Selling Value")
    ax.set_xlabel("Stock Selling Value")
    ax.set_ylabel("Store")
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        inventory_by_store.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Inventory risk analysis
    st.divider()
    st.header("Inventory Risk Analysis")

    stock_issues = (
        inventory.groupby("Store")
        .agg(
            Negative_Stock_Records=("Negative Stock Flag", "sum"),
            Zero_Stock_Records=("Zero Stock Flag", "sum")
        )
        .reset_index()
        .sort_values("Negative_Stock_Records", ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(11, 6))

    sns.barplot(
    data=stock_issues,
    x="Negative_Stock_Records",
    y="Store",
    color=RETAIL_COLORS[0],
    ax=ax
)

    ax.set_title("Top 10 Stores by Negative Stock Records")
    ax.set_xlabel("Negative Stock Records")
    ax.set_ylabel("Store")
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        stock_issues,
        use_container_width=True,
        hide_index=True
    )

    # Clearance inventory analysis
    st.divider()
    st.header("Clearance Inventory Analysis")

    clearance = inventory[
        inventory["Stock Status"] == "Clearance"
    ].copy()

    clearance_by_division = (
        clearance.groupby("Product Division")
        .agg(
            Inventory_Records=("Product No", "count"),
            Total_Quantity=("Qty on hand", "sum"),
            Stock_Selling_Value=("Stocks Selling Amount", "sum"),
            Stock_Cost_Value=("Cost of Stocks", "sum")
        )
        .reset_index()
    )

    clearance_by_division["Potential_Margin"] = (
        clearance_by_division["Stock_Selling_Value"] -
        clearance_by_division["Stock_Cost_Value"]
    )

    fig, ax = plt.subplots(figsize=(10, 5))

    clearance_plot = clearance_by_division.melt(
        id_vars="Product Division",
        value_vars=["Stock_Selling_Value", "Stock_Cost_Value"],
        var_name="Value Type",
        value_name="Amount"
    )

    sns.barplot(
    data=clearance_plot,
    x="Product Division",
    y="Amount",
    hue="Value Type",
    palette=[RETAIL_COLORS[0], RETAIL_COLORS[1]],
    ax=ax
)

    ax.set_title("Clearance Stock: Selling Value vs Cost")
    ax.set_xlabel("Product Division")
    ax.set_ylabel("Recorded Value")
    plt.xticks(rotation=15)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        clearance_by_division.round(2),
        use_container_width=True,
        hide_index=True
    )

if page == "Supplier Analysis":

    # Supplier performance analysis
    
    st.header("Supplier Performance")

    supplier_analysis = (
        sales.groupby("Supplier")
        .agg(
            Net_Sales=("Sales Amount", "sum"),
            Net_Quantity=("Qty Sold", "sum"),
            Sales_Records=("Product No", "count"),
            Product_Categories=("Product Category", "nunique")
        )
        .reset_index()
        .sort_values("Net_Sales", ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(11, 6))

    sns.barplot(
    data=supplier_analysis,
    x="Net_Sales",
    y="Supplier",
    color=RETAIL_COLORS[0],
    ax=ax
)

    ax.set_title("Top 10 Suppliers by Net Sales")
    ax.set_xlabel("Net Sales")
    ax.set_ylabel("Supplier")
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        supplier_analysis.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Supplier inventory vs sales comparison
    st.divider()
    st.subheader("Supplier Inventory vs Sales")

    supplier_inventory = (
        inventory.groupby("Supplier")
        .agg(
            Stock_Selling_Value=("Stocks Selling Amount", "sum"),
            Stock_Cost_Value=("Cost of Stocks", "sum"),
            Stock_Quantity=("Qty on hand", "sum")
        )
        .reset_index()
    )

    supplier_sales = (
        sales.groupby("Supplier")
        .agg(
            Net_Sales=("Sales Amount", "sum"),
            Net_Quantity_Sold=("Qty Sold", "sum")
        )
        .reset_index()
    )

    supplier_comparison = pd.merge(
        supplier_inventory,
        supplier_sales,
        on="Supplier",
        how="inner"
    )

    supplier_comparison = supplier_comparison.sort_values(
        "Net_Sales", ascending=False
    ).head(10)

    supplier_plot = supplier_comparison.melt(
        id_vars="Supplier",
        value_vars=["Stock_Selling_Value", "Net_Sales"],
        var_name="Metric",
        value_name="Amount"
    )

    fig, ax = plt.subplots(figsize=(12, 6))

    sns.barplot(
    data=supplier_plot,
    x="Supplier",
    y="Amount",
    hue="Metric",
    palette=[RETAIL_COLORS[0], RETAIL_COLORS[1]],
    ax=ax
)

    ax.set_title("Supplier Inventory Value vs Net Sales")
    ax.set_xlabel("Supplier")
    ax.set_ylabel("Recorded Value")
    plt.xticks(rotation=45)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        supplier_comparison.round(2),
        use_container_width=True,
        hide_index=True
    )

if page == "Inventory Analysis":

    # Product inventory vs sales
    st.divider()
    st.header("Product Inventory vs Sales")

    product_inventory = (
        inventory.groupby("Product No")
        .agg(
            Stock_Quantity=("Qty on hand", "sum"),
            Stock_Selling_Value=("Stocks Selling Amount", "sum")
        )
        .reset_index()
    )

    product_sales = (
        sales.groupby("Product No")
        .agg(
            Net_Sales=("Sales Amount", "sum"),
            Net_Quantity_Sold=("Qty Sold", "sum")
        )
        .reset_index()
    )

    product_comparison = pd.merge(
        product_inventory,
        product_sales,
        on="Product No",
        how="inner"
    )

    top_products = (
        product_comparison
        .sort_values("Stock_Selling_Value", ascending=False)
        .head(10)
    )

    fig, ax = plt.subplots(figsize=(12, 6))

    product_plot = top_products.melt(
        id_vars="Product No",
        value_vars=["Stock_Quantity", "Net_Quantity_Sold"],
        var_name="Metric",
        value_name="Quantity"
    )

    sns.barplot(
        data=product_plot,
        x="Product No",
        y="Quantity",
        hue="Metric",
        ax=ax
    )

    ax.set_title("Stock Quantity vs Net Quantity Sold")
    ax.set_xlabel("Product")
    ax.set_ylabel("Quantity")
    plt.xticks(rotation=45)
    plt.tight_layout()

    st.pyplot(fig)
    plt.close(fig)

    st.dataframe(
        top_products.round(2),
        use_container_width=True,
        hide_index=True
    )

if page == "Interactive Explorers":

    # Interactive product explorer
    
    st.header("Interactive Product Explorer")

    divisions = ["All Divisions"] + sorted(
        sales["Product Division"].unique().tolist()
    )

    selected_division = st.selectbox(
        "Select a Product Division",
        divisions
    )

    if selected_division == "All Divisions":
        filtered_sales = sales.copy()
    else:
        filtered_sales = sales[
            sales["Product Division"] == selected_division
        ]

    product_summary = (
        filtered_sales.groupby("Product Category")
        .agg(
            Net_Sales=("Sales Amount", "sum"),
            Net_Quantity=("Qty Sold", "sum"),
            Sales_Records=("Product No", "count")
        )
        .reset_index()
        .sort_values("Net_Sales", ascending=False)
    )

    st.write(
        f"Showing results for: **{selected_division}**"
    )

    st.dataframe(
        product_summary.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Interactive sales date filter
    st.divider()
    st.header("Sales Date Range Explorer")

    min_date = sales["Transaction Date"].min().date()
    max_date = sales["Transaction Date"].max().date()

    selected_dates = st.date_input(
        "Select transaction date range",
        value=(min_date, max_date),
        min_value=min_date,
        max_value=max_date
    )

    if len(selected_dates) == 2:
        start_date, end_date = selected_dates

        filtered_dates = sales[
            sales["Transaction Date"].dt.date.between(
                start_date, end_date
            )
        ]

        st.metric(
            "Net Sales for Selected Period",
            f"{filtered_dates['Sales Amount'].sum():,.2f}"
        )

        st.metric(
            "Sales Records",
            f"{len(filtered_dates):,}"
        )

        st.metric(
            "Net Quantity Sold",
            f"{filtered_dates['Qty Sold'].sum():,}"
        )

        # Interactive inventory explorer
    st.divider()
    st.header("Interactive Inventory Explorer")

    stock_status_options = ["All Stock Statuses"] + sorted(
        inventory["Stock Status"].unique().tolist()
    )

    selected_status = st.selectbox(
        "Select Stock Status",
        stock_status_options
    )

    if selected_status == "All Stock Statuses":
        filtered_inventory = inventory.copy()
    else:
        filtered_inventory = inventory[
            inventory["Stock Status"] == selected_status
        ]

    inventory_summary = (
        filtered_inventory.groupby("Product Division")
        .agg(
            Inventory_Records=("Product No", "count"),
            Unique_Products=("Product No", "nunique"),
            Total_Quantity=("Qty on hand", "sum"),
            Stock_Selling_Value=("Stocks Selling Amount", "sum"),
            Stock_Cost_Value=("Cost of Stocks", "sum")
        )
        .reset_index()
    )

    st.write(f"Showing inventory for: **{selected_status}**")

    st.dataframe(
        inventory_summary.round(2),
        use_container_width=True,
        hide_index=True
    )

    # Footer
st.divider()

st.caption(
    "RetailPulse | Retail Sales Intelligence Platform"
)

st.caption(
    "Dataset: Retail Transactions and Stocks Data "
    "(Mendeley Data, CC BY 4.0)"
)