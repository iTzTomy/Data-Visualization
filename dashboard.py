# 11. Übungszettel - Datenvisualisierung
# Rifat Abdur Rob (5569970), Tomy Duong (5574757), Lennard Scholz (5595162), Hristo Popovski (5576331)

import streamlit as st
import requests
import pandas as pd
import plotly.express as px

API_BASE = "http://127.0.0.1:5000"

st.set_page_config(page_title="OECD Economic Dashboard", layout="wide")
st.title("Economic Indicators Dashboard")

# Country name mapping
country_names = {
    'AUT': 'Austria', 'BEL': 'Belgium', 'CAN': 'Canada', 'DEU': 'Germany',
    'FRA': 'France', 'GBR': 'United Kingdom', 'ITA': 'Italy', 'USA': 'United States',
}

# Get available countries
@st.cache_data
def load_countries():
    try:
        r = requests.get(f"{API_BASE}/countries", timeout=5)
        if r.status_code == 200:
            return sorted(r.json())
    except:
        return []
    return []

countries = load_countries()

# Dropdown for country comparison
country_options = [f"{c} - {country_names.get(c, c)}" for c in countries]
st.sidebar.subheader("Country Selection")
selected_countries = st.sidebar.multiselect(
    "Select up to 2 countries to compare",
    country_options,
    max_selections=2,
    help="Choose 1 or 2 countries to compare data"
)
# Extract country codes
selected_country_codes = [label.split(" - ")[0] for label in selected_countries]

# Categories
st.sidebar.subheader("Categories")
show_gini      = st.sidebar.checkbox("Income Inequality (Gini)", value=True)
show_growth    = st.sidebar.checkbox("Income Growth", value=True)
show_enroll    = st.sidebar.checkbox("Adult Education Enrollment", value=False)
show_migration = st.sidebar.checkbox("Migration (World Map)", value=True)

# Visualization styles
viz_style1 = st.sidebar.selectbox("Visualization Style 1 (Gini)", ["Line", "Bar"])
viz_style2 = st.sidebar.selectbox("Visualization Style 2 (Growth)", ["Line", "Bar"])
viz_style3 = st.sidebar.selectbox("Visualization Style 3 (Enrollment)", ["Bar (Grouped)", "Bar (Stacked)"])

# Time range
min_y, max_y = 2000, 2024
time_range = st.sidebar.slider("Time Range (for Gini & Growth)", min_y, max_y, (2010, 2023))
migration_year = st.sidebar.slider("Migration Year", 2012, 2023, 2023) if show_migration else 2023

# World Map
st.subheader("World Map")
try:
    @st.cache_data
    def load_migration_data():
        r = requests.get(f"{API_BASE}/migration", timeout=5)
        if r.status_code == 200:
            df = pd.DataFrame(r.json())
            if not df.empty and 'TIME_PERIOD' in df.columns:
                return df
        return pd.DataFrame()

    df_mig_full = load_migration_data()

    if df_mig_full.empty:
        st.info("No migration data available.")
    else:
        # Filter for the selected year
        df_mig = df_mig_full[df_mig_full['TIME_PERIOD'] == migration_year].copy()

        if df_mig.empty:
            st.info(f"No migration data available for year {migration_year}")
        else:
            df_mig = df_mig[['REF_AREA', 'TIME_PERIOD', 'OBS_VALUE']].rename(columns={'OBS_VALUE': 'Inflows'})

            # Global min/max
            global_min = df_mig_full['OBS_VALUE'].min()
            global_max = df_mig_full['OBS_VALUE'].max()

            # Base map
            df_map = px.data.gapminder().query("year == 2007")[["iso_alpha", "country"]]
            df_map = df_map.rename(columns={"iso_alpha": "REF_AREA"})
            df_map["group"] = "Other"

            color_col   = "group"
            hover_data  = None
            color_scale = {"Other": "#1f2937"}
            map_title   = f"Migration Inflows - Year {migration_year} (select countries to highlight)"

            if selected_country_codes:
                df_map.loc[df_map["REF_AREA"].isin(selected_country_codes), "group"] = "Selected"

                selected_mig = df_mig[df_mig['REF_AREA'].isin(selected_country_codes)]
                if not selected_mig.empty:
                    df_map = df_map.merge(selected_mig, on="REF_AREA", how="left")
                    color_col   = "Inflows"
                    hover_data  = ["Inflows", "TIME_PERIOD"]
                    color_scale = "YlOrRd"               
                    map_title   = f"Migration Inflows {migration_year} - {', '.join(selected_countries)}"

                    fig_map = px.choropleth(
                        df_map,
                        locations="REF_AREA",
                        color=color_col,
                        hover_name="country",
                        hover_data=hover_data,
                        color_continuous_scale=color_scale,
                        range_color=[global_min, global_max],
                        title=map_title
                    )
                else:
                    fig_map = px.choropleth(
                        df_map,
                        locations="REF_AREA",
                        color="group",
                        color_discrete_map=color_scale,
                        title=f"Selected: {', '.join(selected_countries)} (no data in {migration_year})"
                    )
            else:
                df_map = df_map.merge(df_mig, on="REF_AREA", how="left")
                color_col = "Inflows"
                hover_data = ["Inflows", "TIME_PERIOD"]
                color_scale = "YlOrRd"

                fig_map = px.choropleth(
                    df_map,
                    locations="REF_AREA",
                    color=color_col,
                    hover_name="country",
                    hover_data=hover_data,
                    color_continuous_scale=color_scale,
                    range_color=[global_min, global_max],
                    title=map_title
                )

            fig_map.update_layout(
                geo=dict(
                    bgcolor="#0e1117",
                    showocean=True,
                    oceancolor="#0e1117",
                    showland=True,
                    landcolor="#1f2937",
                    showframe=False,
                    showcountries=True,
                    countrycolor="#64748b", 
                    coastlinecolor="#64748b",
                    lakecolor="#0e1117",
                ),
                paper_bgcolor="#0e1117",
                margin=dict(l=0, r=0, t=60, b=0),
                height=650,
                title_font_color="white",
                font_color="white",
                coloraxis_colorbar=dict(
                    title=dict(
                        text="Inflows of foreign population",
                        side="right",
                        font=dict(color="white", size=13)
                    ),
                    tickfont=dict(color="white", size=12)
                ) if color_col == "Inflows" else None
            )

            fig_map.update_geos(
                showcountries=True,
                countrycolor="#475569",
                showcoastlines=True,
                coastlinecolor="#475569",
            )

            st.plotly_chart(fig_map, use_container_width=True)

except Exception as e:
    st.warning(f"Error loading map: {str(e)}")

# Visualizations 
if show_gini or show_growth or show_enroll:
    if not selected_country_codes:
        st.warning("Please select at least one country to see visualizations")
    else:
        st.subheader("Visualizations")
        
        # Viz 1: Gini
        st.markdown("### Income Inequality (Gini)")
        if show_gini:
            try:
                gini_data = []
                for country in selected_country_codes:
                    resp = requests.get(f"{API_BASE}/gini", params={"country": country}, timeout=5)
                    if resp.status_code == 200:
                        data = resp.json()
                        for record in data:
                            record['country'] = country
                        gini_data.extend(data)
                
                if gini_data:
                    df = pd.DataFrame(gini_data)
                    df = df[(df['TIME_PERIOD'] >= time_range[0]) & (df['TIME_PERIOD'] <= time_range[1])]
                    df = df.sort_values("TIME_PERIOD")
                    
                    if not df.empty:
                        # Add country names for better readability
                        df['Country'] = df['country'].map(lambda x: f"{x} - {country_names.get(x, x)}")
                        
                        if viz_style1 == "Line":
                            fig = px.line(df, x="TIME_PERIOD", y="OBS_VALUE", color="Country", 
                                        title="Gini Comparison", markers=True)
                        else:
                            fig = px.bar(df, x="TIME_PERIOD", y="OBS_VALUE", color="Country", 
                                       barmode="group", title="Gini Comparison")
                        
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("No Gini data in selected years")
                else:
                    st.warning("No Gini data for selected countries")
            except Exception as e:
                st.error(f"Error loading Gini: {e}")
        
        # Viz 2: Income Growth
        st.markdown("### Income Growth")
        if show_growth:
            try:
                growth_data = []
                for country in selected_country_codes:
                    resp = requests.get(f"{API_BASE}/income_growth", params={"country": country}, timeout=5)
                    if resp.status_code == 200:
                        data = resp.json()
                        for record in data:
                            record['country'] = country
                        growth_data.extend(data)
                
                if growth_data:
                    df = pd.DataFrame(growth_data)
                    df = df[(df['TIME_PERIOD'] >= time_range[0]) & (df['TIME_PERIOD'] <= time_range[1])]
                    df = df.sort_values("TIME_PERIOD")
                    
                    if not df.empty:
                        df['Country'] = df['country'].map(lambda x: f"{x} - {country_names.get(x, x)}")
                        
                        if viz_style2 == "Line":
                            fig = px.line(df, x="TIME_PERIOD", y="OBS_VALUE", color="Country", 
                                        title="Income Growth Comparison", markers=True)
                        else:
                            fig = px.bar(df, x="TIME_PERIOD", y="OBS_VALUE", color="Country", 
                                       barmode="group", title="Income Growth Comparison")
                        
                        st.plotly_chart(fig, use_container_width=True)
                    else:
                        st.info("No growth data in selected years")
                else:
                    st.warning("No income growth data for selected countries")
            except Exception as e:
                st.error(f"Error loading growth: {e}")
        
        # Viz 3: Enrollment
        st.markdown("### Adult Education Enrollment")
        if show_enroll:
            try:
                enrollment_data = []
                for country in selected_country_codes:
                    resp = requests.get(f"{API_BASE}/enrollment", params={"country": country}, timeout=5)
                    if resp.status_code == 200:
                        data = resp.json()
                        for record in data:
                            record['country'] = country
                        enrollment_data.extend(data)
                
                if enrollment_data:
                    df_en = pd.DataFrame(enrollment_data)
                    df_en['Country'] = df_en['country'].map(lambda x: f"{x} - {country_names.get(x, x)}")
                    
                    barmode = "group" if viz_style3 == "Bar (Grouped)" else "stack"
                    fig_en = px.bar(
                        df_en,
                        x="AGE",
                        y="OBS_VALUE",
                        color="EDUCATION_LEV",
                        facet_col="Country" if len(selected_country_codes) > 1 else None,
                        barmode=barmode,
                        title="Enrollment Comparison"
                    )
                    st.plotly_chart(fig_en, use_container_width=True)
                else:
                    st.warning("No enrollment data found for selected countries")
            except Exception as e:
                st.error(f"Error loading enrollment: {e}")
else:
    st.info("Activate at least one category to see visualizations")

st.markdown("---")
st.caption("OECD Economic Dashboard")