import pandas as pd

# ---------------- LOAD DATA ----------------
def load_data():
    df = pd.read_csv("data/athlete_events.csv")
    region_df = pd.read_csv("data/noc_regions.csv")

    df = df.merge(region_df, on='NOC', how='left')

    # Remove duplicates
    df.drop_duplicates(inplace=True)

    # Only medal winners
    medal_df = df.dropna(subset=['Medal'])

    return df, medal_df


# ---------------- MEDAL TALLY ----------------
def medal_tally(df, year, country):
    temp_df = df.copy()

    if year != 'Overall':
        temp_df = temp_df[temp_df['Year'] == year]

    if country != 'Overall':
        temp_df = temp_df[temp_df['region'] == country]

    x = temp_df.groupby('region')['Medal'].value_counts().unstack().fillna(0)

    # Ensure all columns exist
    for col in ['Gold', 'Silver', 'Bronze']:
        if col not in x.columns:
            x[col] = 0

    x['Total'] = x['Gold'] + x['Silver'] + x['Bronze']

    x = x.reset_index().sort_values(by='Total', ascending=False)

    return x


# ---------------- OVERALL STATS ----------------
def overall_stats(df):
    years = df['Year'].nunique()
    countries = df['region'].nunique()
    events = df['Event'].nunique()
    athletes = df['Name'].nunique()

    return years, countries, events, athletes


# ---------------- COUNTRY YEAR MEDALS ----------------
def country_year_medals(df, country):
    temp_df = df[df['region'] == country]

    x = temp_df.groupby('Year')['Medal'].count().reset_index()

    x.columns = ['Year', 'Medals']

    return x.set_index('Year')


# ---------------- HEATMAP ----------------
def medal_heatmap(df):
    heatmap_data = df.pivot_table(
        index='region',
        columns='Year',
        values='Medal',
        aggfunc='count'
    ).fillna(0)

    return heatmap_data


# ---------------- TOP ATHLETES ----------------
def top_athletes(df, sport):
    temp_df = df[df['Sport'] == sport]

    # Remove duplicate medals
    temp_df = temp_df.drop_duplicates(
        subset=['Name', 'Team', 'Games', 'Event', 'Medal']
    )

    x = temp_df.groupby('Name')['Medal'].count() \
        .reset_index() \
        .sort_values(by='Medal', ascending=False) \
        .head(10)

    return x


# ---------------- TOP SPORTS BY COUNTRY ----------------
def top_sports_country(df, country):
    temp_df = df[df['region'] == country]

    x = temp_df.groupby('Sport')['Medal'].count() \
        .sort_values(ascending=False) \
        .head(10)

    return x