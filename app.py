import streamlit as st
import helper
import seaborn as sns
import matplotlib.pyplot as plt

st.sidebar.title("Olympics Analysis")

# Load data FIRST
df, medal_df = helper.load_data()

# Sidebar options
option = st.sidebar.radio(
    "Select Option",
    ["Medal Tally", "Overall Analysis", "Country-wise Analysis", "Top Athletes"]
)

# ------------------ MEDAL TALLY ------------------
if option == "Medal Tally":
    st.title("🥇 Medal Tally")

    years = ['Overall'] + sorted(df['Year'].dropna().unique().tolist())
    countries = ['Overall'] + sorted(df['region'].dropna().unique().tolist())

    selected_year = st.selectbox("Select Year", years)
    selected_country = st.selectbox("Select Country", countries)

    result = helper.medal_tally(medal_df, selected_year, selected_country)

    st.dataframe(result)

# ------------------ OVERALL ------------------
elif option == "Overall Analysis":
    st.title("📊 Overall Analysis")

    years, countries, events, athletes = helper.overall_stats(df)

    st.metric("Editions", years)
    st.metric("Countries", countries)
    st.metric("Events", events)
    st.metric("Athletes", athletes)

    # Heatmap
    st.subheader("Medal Heatmap (Country vs Year)")
    heatmap_data = helper.medal_heatmap(medal_df)

    fig, ax = plt.subplots(figsize=(12, 6))
    sns.heatmap(heatmap_data, ax=ax)

    st.pyplot(fig)

    # Nations over time
    st.subheader("Participating Nations Over Time")
    nations = df.groupby('Year')['region'].nunique()
    st.line_chart(nations)

# ------------------ COUNTRY ------------------
elif option == "Country-wise Analysis":
    st.title("🌍 Country Analysis")

    countries = sorted(df['region'].dropna().unique().tolist())
    selected_country = st.selectbox("Select Country", countries)

    country_df = helper.country_year_medals(medal_df, selected_country)

    st.subheader("Medals Over Time")
    st.line_chart(country_df)
    st.bar_chart(country_df)

    # Top sports
    st.subheader("Top Sports")
    sports_df = helper.top_sports_country(medal_df, selected_country)
    st.bar_chart(sports_df)

# ------------------ TOP ATHLETES ------------------
elif option == "Top Athletes":
    st.title("🏅 Top Athletes")

    sports = sorted(df['Sport'].dropna().unique().tolist())
    selected_sport = st.selectbox("Select Sport", sports)

    result = helper.top_athletes(medal_df, selected_sport)

    st.bar_chart(result.set_index('Name'))
