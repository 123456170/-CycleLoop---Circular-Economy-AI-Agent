import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="CycleLoop - Circular Economy AI Agent",
    page_icon="♻️",
    layout="wide"
)

st.title("♻️ CycleLoop - Circular Economy AI Agent")
st.markdown(
    """
    **Mission:** Ensure that nothing leaves the facility as waste if it can leave as value.

    Analyze waste streams, identify circular opportunities, estimate business value,
    reduce disposal costs, and quantify carbon savings.
    """
)

st.sidebar.header("Facility Information")

facility_name = st.sidebar.text_input(
    "Manufacturing Facility Name",
    "Example Manufacturing Plant"
)

annual_production = st.sidebar.number_input(
    "Annual Production Volume (tonnes)",
    min_value=0,
    value=10000
)

st.header("Step 1 — Waste Stream Inventory")

num_streams = st.number_input(
    "Number of Waste Streams",
    min_value=1,
    max_value=20,
    value=3
)

waste_data = []

for i in range(int(num_streams)):
    st.subheader(f"Waste Stream {i+1}")

    col1, col2 = st.columns(2)

    with col1:
        material = st.text_input(
            f"Material Type {i+1}",
            key=f"material_{i}"
        )

        quantity = st.number_input(
            f"Quantity (kg/month) {i+1}",
            min_value=0.0,
            value=1000.0,
            key=f"qty_{i}"
        )

        grade = st.selectbox(
            f"Quality Grade {i+1}",
            ["High", "Medium", "Low"],
            key=f"grade_{i}"
        )

    with col2:
        disposal_route = st.selectbox(
            f"Current Disposal Route {i+1}",
            [
                "Landfill",
                "Incineration",
                "Recycler",
                "Waste-to-Energy"
            ],
            key=f"route_{i}"
        )

        disposal_cost = st.number_input(
            f"Disposal Cost ($/month) {i+1}",
            min_value=0.0,
            value=500.0,
            key=f"cost_{i}"
        )

        contract = st.text_input(
            f"Existing Contract {i+1}",
            key=f"contract_{i}"
        )

    waste_data.append(
        {
            "Material": material,
            "Quantity": quantity,
            "Grade": grade,
            "Disposal Route": disposal_route,
            "Disposal Cost": disposal_cost,
            "Contract": contract,
        }
    )

analyze = st.button("Analyze Circular Opportunities")

if analyze:

    df = pd.DataFrame(waste_data)

    total_volume = df["Quantity"].sum()
    total_disposal_cost = df["Disposal Cost"].sum()

    st.success("Analysis Complete")

    st.header("1. Waste Stream Inventory Summary")

    st.metric(
        "Total Waste Volume (kg/month)",
        f"{total_volume:,.0f}"
    )

    st.metric(
        "Current Disposal Cost ($/month)",
        f"${total_disposal_cost:,.0f}"
    )

    st.dataframe(df, use_container_width=True)

    opportunities = []

    for _, row in df.iterrows():

        quantity_tonnes = row["Quantity"] * 12 / 1000

        if row["Material"].lower() in [
            "steel",
            "aluminum",
            "copper",
            "metal"
        ]:
            pathway = "Recycler Market"
            net_value = quantity_tonnes * 180
            partner = "Local Metal Recycler"
            carbon = quantity_tonnes * 1.8

        elif row["Material"].lower() in [
            "plastic",
            "hdpe",
            "pet",
            "pp"
        ]:
            pathway = "Mechanical Recycling"
            net_value = quantity_tonnes * 120
            partner = "Plastic Reprocessor"
            carbon = quantity_tonnes * 1.2

        elif row["Material"].lower() in [
            "wood",
            "organic",
            "food waste",
            "biomass"
        ]:
            pathway = "Energy Recovery"
            net_value = quantity_tonnes * 80
            partner = "Waste-to-Energy Facility"
            carbon = quantity_tonnes * 0.9

        else:
            pathway = "Industrial Symbiosis"
            net_value = quantity_tonnes * 100
            partner = "Regional Industrial Partner"
            carbon = quantity_tonnes * 1.0

        opportunities.append(
            {
                "Material": row["Material"],
                "Recommended Pathway": pathway,
                "Annual Net Value ($)": round(net_value, 2),
                "Potential Partner": partner,
                "CO2e Avoided (t/year)": round(carbon, 2)
            }
        )

    opp_df = pd.DataFrame(opportunities)

    st.header("2. Circular Value Opportunities")

    st.dataframe(
        opp_df.sort_values(
            "Annual Net Value ($)",
            ascending=False
        ),
        use_container_width=True
    )

    st.header("3. Industrial Symbiosis Matches")

    for _, row in opp_df.iterrows():
        st.markdown(
            f"""
            **Material:** {row['Material']}

            - Recommended Partner: {row['Potential Partner']}
            - Circular Pathway: {row['Recommended Pathway']}
            - Estimated Annual Value: ${row['Annual Net Value ($)']:,.0f}
            """
        )

    annual_value = opp_df["Annual Net Value ($)"].sum()

    annual_disposal_elimination = (
        total_disposal_cost * 12
    )

    total_business_case = (
        annual_value + annual_disposal_elimination
    )

    st.header("4. Total Circular Economy Business Case")

    st.metric(
        "Annual Disposal Cost Eliminated",
        f"${annual_disposal_elimination:,.0f}"
    )

    st.metric(
        "Annual Circular Revenue",
        f"${annual_value:,.0f}"
    )

    st.metric(
        "Total Annual P&L Impact",
        f"${total_business_case:,.0f}"
    )

    total_carbon = opp_df[
        "CO2e Avoided (t/year)"
    ].sum()

    st.header("5. Carbon Emissions Avoided")

    st.metric(
        "CO2e Avoided (tonnes/year)",
        f"{total_carbon:,.1f}"
    )

    st.info(
        """
        Scope 3 emissions reduced through diversion
        from landfill, recycling substitution, and
        industrial symbiosis opportunities.
        """
    )

    st.header("6. 12-Month Implementation Roadmap")

    roadmap = pd.DataFrame(
        {
            "Timeline": [
                "Month 1-2",
                "Month 3-4",
                "Month 5-6",
                "Month 7-9",
                "Month 10-12"
            ],
            "Action": [
                "Waste stream audit",
                "Partner qualification",
                "Pilot circular projects",
                "Scale successful initiatives",
                "Carbon reporting and optimization"
            ]
        }
    )

    st.table(roadmap)

    st.header("7. Carbon & Reporting")

    st.markdown(
        f"""
        ### Sustainability Impact

        - Annual CO2e Reduction: **{total_carbon:.1f} tonnes**
        - Scope 3 Waste Emissions Reduced
        - Reduced Landfill Dependency
        - Increased Circular Material Utilization
        - Potential Carbon Credit Evaluation Recommended
        """
    )

    st.success(
        "CycleLoop recommends prioritizing initiatives with the highest net value and lowest implementation complexity."
    )