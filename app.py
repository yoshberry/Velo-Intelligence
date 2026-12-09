
import streamlit as st
import pandas as pd
import plotly.express as px
import joblib


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="VELO INTELLIGENCE",
    page_icon="🚲",
    layout="wide"
)


# ============================================================
# CUSTOM DASHBOARD STYLING
# ============================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background: linear-gradient(135deg, #101820 0%, #17252f 55%, #102b27 100%);
    color: #f2f5f2;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Main title */
h1 {
    color: #c5f85c !important;
    font-size: 2.8rem !important;
    font-weight: 800 !important;
}

/* Section headings */
h2, h3 {
    color: #e8f0e9 !important;
}

/* Paragraph text */
p {
    color: #b8c7c0;
}

/* KPI metric cards */
div[data-testid="stMetric"] {
    background-color: #1d3038;
    border: 1px solid #354b4b;
    padding: 20px;
    border-radius: 12px;
}

/* KPI labels */
div[data-testid="stMetricLabel"] {
    color: #a9bbb1 !important;
}

/* KPI values */
div[data-testid="stMetricValue"] {
    color: #c5f85c !important;
    font-weight: 700;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111d25;
}

/* Dataset table */
div[data-testid="stDataFrame"] {
    background-color: #1d3038 !important;
    border: 1px solid #354b4b;
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #354b4b;
}

/* VELO INTELLIGENCE hero */
.hero-section {
    position: relative;
    overflow: hidden;
    min-height: 260px;
    padding: 38px 42px;
    margin-bottom: 28px;
    border: 1px solid #354b4b;
    border-radius: 18px;
    background:
        radial-gradient(
            circle at 85% 20%,
            rgba(197, 248, 92, 0.18),
            transparent 35%
        ),
        linear-gradient(110deg, #102522, #173b35 65%, #102820);
}

.hero-content {
    position: relative;
    z-index: 2;
    max-width: 720px;
}

.hero-eyebrow {
    display: block;
    color: #c5f85c !important;
    font-size: 0.95rem !important;
    font-weight: 800 !important;
    letter-spacing: 4px;
    margin-bottom: 15px;
    opacity: 1 !important;
}

.hero-section .hero-title {
    color: #f2f5f2 !important;
    font-size: 3.2rem !important;
    margin: 15px 0 5px;
    font-weight: 800;
}

.hero-section .hero-title span {
    color: #c5f85c;
}

.hero-subtitle {
    color: #e8f0e9 !important;
    margin-top: 8px;
}

.hero-description {
    color: #c0d0c8 !important;
    font-size: 1.05rem;
    line-height: 1.7;
    max-width: 650px;
}

.hero-bike {
    position: absolute;
    right: 7%;
    top: 50%;
    transform: translateY(-50%);
    font-size: 7rem;
    opacity: 0.8;
}

/* Premium KPI Cards */
.kpi-container {
    display: flex;
    gap: 20px;
    margin-top: 25px;
    margin-bottom: 25px;
}

.kpi-card {
    background: linear-gradient(
        145deg,
        #1c3328,
        #111827
    );
    border: 1px solid #36563d;
    border-radius: 16px;
    padding: 24px;
    flex: 1;
    text-align: left;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.25);
}

.kpi-label {
    color: #B5C4B8;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 2px;
}

.kpi-value {
    color: #C5F85C;
    font-size: 2.4rem;
    font-weight: 800;
    margin: 12px 0;
}

.kpi-description {
    color: #D1D5DB;
    font-size: 0.85rem;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

st.sidebar.markdown("""
<div style="padding: 15px 5px;">
    <h2 style="color: #c5f85c; margin-bottom: 0;">
        🚲 VELO
    </h2>
    <p style="color: #8fa99b; font-size: 12px; letter-spacing: 2px;">
        INTELLIGENCE
    </p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")

selected_page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Demand Analysis",
        "Weather Impact",
        "Usage Patterns",
        "Demand Predictions",
        "Business Insights"
    ]
)

st.sidebar.markdown("---")

st.sidebar.caption("URBAN MOBILITY ANALYTICS")
st.sidebar.caption("Historical Data: 2011–2012")


# ============================================================
# LOAD DATASET
# ============================================================

@st.cache_data
def load_data():

    day = pd.read_csv('Data/day.csv')
    day['dteday'] = pd.to_datetime(day['dteday'])
    day = day.sort_values('dteday').reset_index(drop=True)

    hour = pd.read_csv('Data/hour.csv')
    hour['dteday'] = pd.to_datetime(hour['dteday'])
    hour = hour.sort_values(['dteday', 'hr']).reset_index(drop=True)

    return day, hour


day, hour = load_data()

# Load trained machine learning model
@st.cache_resource
def load_model():

    return joblib.load('bike_sharing_model.pkl')


model = load_model()

# Month names
month_names = {
    1: 'January',
    2: 'February',
    3: 'March',
    4: 'April',
    5: 'May',
    6: 'June',
    7: 'July',
    8: 'August',
    9: 'September',
    10: 'October',
    11: 'November',
    12: 'December'
}

# Season names
season_names = {
    1: 'Winter',
    2: 'Spring',
    3: 'Summer',
    4: 'Fall'
}

# ============================================================
# PAGE 1: OVERVIEW PAGE
# ============================================================

if selected_page == "Overview":

        # Hero section
    st.markdown("""
<div class="hero-section">
<div class="hero-content">
<p class="hero-eyebrow">URBAN MOBILITY ANALYTICS</p>
<h1 class="hero-title">VELO <span>INTELLIGENCE</span></h1>
<h3 class="hero-subtitle">🚲 Bike Sharing Demand Analysis</h3>
<p class="hero-description">
    An interactive urban mobility analytics dashboard exploring
    Capital Bikeshare demand in Washington, D.C., using
    historical rental data from 2011 to 2012.
    The project combines data analytics, statistical analysis
    and machine learning to support informed decisions on
    fleet management, demand planning and customer behaviour.
</p>
</div>
<div class="hero-bike">🚴</div>
</div>
""", unsafe_allow_html=True)

    # Calculate key performance indicators
    total_rentals = day['cnt'].sum()
    average_rentals = day['cnt'].mean()
    maximum_rentals = day['cnt'].max()
    minimum_rentals = day['cnt'].min()

    # Display KPI metrics
    st.subheader("Bike Sharing Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Total Rentals",
        f"{total_rentals:,.0f}"
    )

    col2.metric(
        "Average Daily Rentals",
        f"{average_rentals:,.0f}"
    )

    col3.metric(
        "Highest Daily Rentals",
        f"{maximum_rentals:,.0f}"
    )

    col4.metric(
        "Lowest Daily Rentals",
        f"{minimum_rentals:,.0f}"
    )

    # Display dataset
    st.subheader("Daily Bike Sharing Dataset")

    # Style the dataset table
    styled_day = (
        day.head()
        .style
        .set_properties(**{
            'background-color': '#1d3038',
            'color': '#f2f5f2',
            'border-color': '#354b4b'
        })
        .set_table_styles([
            {
                'selector': 'th',
                'props': [
                    ('background-color', '#263c42'),
                    ('color', '#c5f85c'),
                    ('border-color', '#354b4b')
                ]
            }
        ])
    )

    st.table(styled_day)

    # Monthly rental analysis
    monthly_rentals = day.groupby('mnth')['cnt'].mean().reset_index()


    monthly_rentals['month_name'] = monthly_rentals['mnth'].map(month_names)

    # Monthly demand visualisation
    st.subheader("Average Monthly Bike Rentals")

    fig = px.bar(
        monthly_rentals,
        x='month_name',
        y='cnt',
        title='Average Daily Bike Rentals by Month',
        labels={
            'month_name': 'Month',
            'cnt': 'Average Daily Rentals'
        },
        text_auto='.0f'
    )

    fig.update_layout(
        xaxis_title='Month',
        yaxis_title='Average Daily Rentals',
        paper_bgcolor='#17252f',
        plot_bgcolor='#17252f',
        font=dict(color='#f2f5f2'),
        title_font=dict(color='#c5f85c'),
        xaxis=dict(
            categoryorder='array',
            categoryarray=list(month_names.values()),
            title_font=dict(color='#c5f85c'),
            tickfont=dict(color='#f2f5f2'),
            gridcolor='#354b4b'
        ),
        yaxis=dict(
            title_font=dict(color='#c5f85c'),
            tickfont=dict(color='#f2f5f2'),
            gridcolor='#354b4b'
        )
    )

    st.plotly_chart(fig, use_container_width=True)


# ============================================================
# PAGE 2: DEMAND ANALYSIS PAGE
# ============================================================


elif selected_page == "Demand Analysis":

    # Page heading
    st.title("Demand Analysis")

    st.write(
        "Explore how bike-sharing demand changes throughout "
        "the week and across different periods."
    )

    # Average daily rentals by weekday
    weekday_rentals = (
        day.groupby('weekday')['cnt']
        .mean()
        .reset_index()
    )

    # Create weekday labels
    weekday_names = {
        0: 'Sunday',
        1: 'Monday',
        2: 'Tuesday',
        3: 'Wednesday',
        4: 'Thursday',
        5: 'Friday',
        6: 'Saturday'
    }

    weekday_rentals['day_name'] = (
        weekday_rentals['weekday'].map(weekday_names)
    )

    # Weekday demand visualisation
    st.subheader("Average Daily Rentals by Weekday")

    fig_weekday = px.bar(
        weekday_rentals,
        x='day_name',
        y='cnt',
        title='Average Bike Rentals Across the Week',
        labels={
            'day_name': 'Day of the Week',
            'cnt': 'Average Daily Rentals'
        },
        text_auto='.0f'
    )

    fig_weekday.update_traces(
        marker_color='#c5f85c',
        textposition='outside'
    )

    fig_weekday.update_layout(
        paper_bgcolor='#17252f',
        plot_bgcolor='#17252f',
        font=dict(color='#f2f5f2'),
        title_font=dict(color='#c5f85c'),
        xaxis=dict(
            title='Day of the Week',
            tickfont=dict(color='#f2f5f2'),
            gridcolor='#354b4b'
        ),
        yaxis=dict(
            title='Average Daily Rentals',
            tickfont=dict(color='#f2f5f2'),
            gridcolor='#354b4b'
        ),
        showlegend=False
    )

    st.plotly_chart(
        fig_weekday,
        use_container_width=True
    )


    # Average hourly rentals
    hourly_rentals = (
        hour.groupby('hr')['cnt']
        .mean()
        .reset_index()
    )

    # Hourly demand visualisation
    st.subheader("Average Bike Rentals by Hour")

    fig_hourly = px.line(
        hourly_rentals,
        x='hr',
        y='cnt',
        title='Hourly Bike Rental Demand',
        labels={
            'hr': 'Hour of the Day',
            'cnt': 'Average Rentals'
        },
        markers=True
    )

    fig_hourly.update_traces(
        line=dict(color='#c5f85c', width=3),
        marker=dict(size=7)
    )

    fig_hourly.update_layout(
        paper_bgcolor='#17252f',
        plot_bgcolor='#17252f',
        font=dict(color='#f2f5f2'),
        title_font=dict(color='#c5f85c'),
        xaxis=dict(
            title='Hour of the Day',
            tickmode='linear',
            dtick=1,
            tickfont=dict(color='#f2f5f2'),
            gridcolor='#354b4b'
        ),
        yaxis=dict(
            title='Average Rentals',
            tickfont=dict(color='#f2f5f2'),
            gridcolor='#354b4b'
        ),
        showlegend=False
    )

    st.plotly_chart(
        fig_hourly,
        use_container_width=True
    )

 
    # Average rentals by working day
    workingday_rentals = (
        day.groupby('workingday')['cnt']
        .mean()
        .reset_index()
    )

    # Create working day labels
    workingday_names = {
        0: 'Non-working Day',
        1: 'Working Day'
    }

    workingday_rentals['day_type'] = (
        workingday_rentals['workingday'].map(workingday_names)
    )

    # Working day demand visualisation
    st.subheader("Working Day vs Non-working Day Demand")

    fig_workingday = px.bar(
        workingday_rentals,
        x='day_type',
        y='cnt',
        title='Average Bike Rentals by Day Type',
        labels={
            'day_type': 'Day Type',
            'cnt': 'Average Daily Rentals'
        },
        text_auto='.0f',
        color='day_type',
        color_discrete_sequence=['#8fa99b', '#c5f85c']
    )

    fig_workingday.update_layout(
        paper_bgcolor='#17252f',
        plot_bgcolor='#17252f',
        font=dict(color='#f2f5f2'),
        title_font=dict(color='#c5f85c'),
        xaxis=dict(
            title='Day Type',
            tickfont=dict(color='#f2f5f2'),
            gridcolor='#354b4b'
        ),
        yaxis=dict(
            title='Average Daily Rentals',
            tickfont=dict(color='#f2f5f2'),
            gridcolor='#354b4b'
        ),
        showlegend=False
    )

    st.plotly_chart(
        fig_workingday,
        use_container_width=True
    )
   

    # Average rentals by season
    seasonal_rentals = (
        day.groupby('season')['cnt']
        .mean()
        .reset_index()
    )
    # Create season labels
    seasonal_rentals['season_name'] = (
        seasonal_rentals['season'].map(season_names)
    )

    # Seasonal demand visualisation
    st.subheader("Average Bike Rentals by Season")

    fig_seasonal = px.bar(
        seasonal_rentals,
        x='season_name',
        y='cnt',
        title='Average Daily Bike Rentals by Season',
        labels={
            'season_name': 'Season',
            'cnt': 'Average Daily Rentals'
        },
        text_auto='.0f',
        color='season_name',
        color_discrete_sequence=[
            '#8fa99b',
            '#b1d86a',
            '#c5f85c',
            '#477c70'
        ]
    )

    fig_seasonal.update_layout(
        paper_bgcolor='#17252f',
        plot_bgcolor='#17252f',
        font=dict(color='#f2f5f2'),
        title_font=dict(color='#c5f85c'),
        xaxis=dict(
            title='Season',
            tickfont=dict(color='#f2f5f2'),
            gridcolor='#354b4b'
        ),
        yaxis=dict(
            title='Average Daily Rentals',
            tickfont=dict(color='#f2f5f2'),
            gridcolor='#354b4b'
        ),
        showlegend=False
    )

    st.plotly_chart(
        fig_seasonal,
        use_container_width=True
    )


    # Average rentals by month
    monthly_demand = (
        day.groupby('mnth')['cnt']
        .mean()
        .reset_index()
    )

    # Create month labels
    monthly_demand['month_name'] = (
        monthly_demand['mnth'].map(month_names)
    )

    # Monthly demand visualisation
    st.subheader("Monthly Bike Rental Demand")

    fig_monthly = px.bar(
        monthly_demand,
        x='month_name',
        y='cnt',
        title='Average Daily Bike Rentals by Month',
        labels={
            'month_name': 'Month',
            'cnt': 'Average Daily Rentals'
        },
        text_auto='.0f'
    )

    fig_monthly.update_traces(
        marker_color='#c5f85c',
        textposition='outside'
    )

    fig_monthly.update_layout(
        paper_bgcolor='#17252f',
        plot_bgcolor='#17252f',
        font=dict(color='#f2f5f2'),
        title_font=dict(color='#c5f85c'),
        xaxis=dict(
            title='Month',
            categoryorder='array',
            categoryarray=list(month_names.values()),
            tickfont=dict(color='#f2f5f2'),
            gridcolor='#354b4b'
        ),
        yaxis=dict(
            title='Average Daily Rentals',
            tickfont=dict(color='#f2f5f2'),
            gridcolor='#354b4b'
        ),
        showlegend=False
    )

    st.plotly_chart(
        fig_monthly,
        use_container_width=True
    )


# ============================================================
# PAGE 3: WEATHER IMPACT PAGE
# ============================================================

elif selected_page == "Weather Impact":

    st.title("Weather Impact")

    st.write(
        "Explore how weather conditions relate to bike rental demand."
    )

    # Weather condition labels
    weather_names = {
        1: 'Clear / Partly Cloudy',
        2: 'Mist / Cloudy',
        3: 'Light Rain / Snow',
        4: 'Heavy Rain / Snow'
    }

    # Average rentals by weather condition
    weather_demand = (
        day.groupby('weathersit')['cnt']
        .mean()
        .reset_index()
    )

    # Add weather condition labels
    weather_demand['weather_name'] = (
        weather_demand['weathersit'].map(weather_names)
    )

    # Average rentals by weather condition chart
    fig_weather = px.bar(
        weather_demand,
        x='weather_name',
        y='cnt',
        title='Average Bike Rentals by Weather Condition',
        labels={
            'weather_name': 'Weather Condition',
            'cnt': 'Average Rentals'
        },
        color='cnt',
        color_continuous_scale=['#315b35', '#c5f85c']
    )

    fig_weather.update_layout(
        plot_bgcolor='#111827',
        paper_bgcolor='#111827',

        font=dict(
            color='#F9FAFB',
            size=13
        ),

        title=dict(
            font=dict(
                color='#F9FAFB',
                size=22
            )
        ),

        xaxis=dict(
            title=None,
            tickfont=dict(
                color='#E5E7EB',
                size=13
            ),
            showgrid=False
        ),

        yaxis=dict(
            title='Average Rentals',
            title_font=dict(
                color='#E5E7EB',
                size=14
            ),
            tickfont=dict(
                color='#E5E7EB',
                size=12
            ),
            gridcolor='#374151'
        ),

        coloraxis_showscale=False
    )

    st.plotly_chart(
        fig_weather,
        use_container_width=True
    ) 

    # Average rentals by weather condition and customer type
    weather_users = (
        day.groupby('weathersit')[['casual', 'registered']]
        .mean()
        .reset_index()
    )

    # Add weather condition labels
    weather_users['weather_name'] = (
        weather_users['weathersit'].map(weather_names)
    )

    # Casual vs Registered Rentals by Weather Condition
    fig_weather_users = px.bar(
        weather_users,
        x='weather_name',
        y=['casual', 'registered'],
        title='Casual vs Registered Riders by Weather Condition',
        labels={
            'weather_name': 'Weather Condition',
            'value': 'Average Rentals',
            'variable': 'Customer Type'
        },
        barmode='group',
        color_discrete_map={
            'casual': '#c5f85c',
            'registered': '#4b8f5c'
        }
    )

    fig_weather_users.update_layout(
        plot_bgcolor='#111827',
        paper_bgcolor='#111827',

        font=dict(
            color='#F9FAFB',
            size=13
        ),

        title=dict(
            font=dict(
                color='#F9FAFB',
                size=22
            )
        ),

        xaxis=dict(
            title=None,
            tickfont=dict(
                color='#E5E7EB',
                size=13
            ),
            showgrid=False
        ),

        yaxis=dict(
            title='Average Rentals',
            title_font=dict(
                color='#E5E7EB',
                size=14
            ),
            tickfont=dict(
                color='#E5E7EB',
                size=12
            ),
            gridcolor='#374151'
        ),

        legend=dict(
            font=dict(color='#F9FAFB')
        )
    )

    st.plotly_chart(
        fig_weather_users,
        use_container_width=True
    )

# ============================================================
# PAGE 4: USAGE PATTERNS PAGE
# ============================================================

elif selected_page == "Usage Patterns":

    st.title("Usage Patterns")

    st.write(
        "Explore differences in bike usage across working days, "
        "weekends and seasons."
    )

    # Usage Patterns Page

    # Average hourly rentals by customer type
    hourly_users = (
        hour.groupby('hr')[['casual', 'registered']]
        .mean()
        .reset_index()
    )

    # Casual vs Registered Rentals by Hour
    fig_hourly_users = px.line(
        hourly_users,
        x='hr',
        y=['casual', 'registered'],
        title='Casual vs Registered Bike Rentals by Hour',
        labels={
            'hr': 'Hour of the Day',
            'value': 'Average Rentals',
            'variable': 'Customer Type'
        },
        color_discrete_map={
            'casual': '#c5f85c',
            'registered': '#4b8f5c'
        },
        markers=True
    )

    fig_hourly_users.update_layout(
        plot_bgcolor='#111827',
        paper_bgcolor='#111827',

        font=dict(
            color='#F9FAFB',
            size=13
        ),

        title=dict(
            font=dict(
                color='#F9FAFB',
                size=22
            )
        ),

        xaxis=dict(
            title='Hour of the Day',
            tickmode='linear',
            dtick=1,
            tickfont=dict(color='#E5E7EB'),
            gridcolor='#374151'
        ),

        yaxis=dict(
            title='Average Rentals',
            tickfont=dict(color='#E5E7EB'),
            gridcolor='#374151'
        ),

        legend=dict(
            font=dict(color='#F9FAFB')
        )
    )

    st.plotly_chart(
        fig_hourly_users,
        use_container_width=True
    )

    # Average hourly rentals by working day
    workingday_demand = (
        hour.groupby(['hr', 'workingday'])['cnt']
        .mean()
        .reset_index()
    )

    # Add working day labels
    workingday_demand['day_type'] = (
        workingday_demand['workingday'].map({
            0: 'Non-working Day',
            1: 'Working Day'
        })
    )

    # Working Day vs Non-working Day Rentals by Hour
    fig_workingday = px.line(
        workingday_demand,
        x='hr',
        y='cnt',
        color='day_type',
        title='Working Day vs Non-working Day Rentals by Hour',
        labels={
            'hr': 'Hour of the Day',
            'cnt': 'Average Rentals',
            'day_type': 'Day Type'
        },
        color_discrete_map={
            'Working Day': '#c5f85c',
            'Non-working Day': '#4b8f5c'
        },
        markers=True
    )

    fig_workingday.update_layout(
        plot_bgcolor='#111827',
        paper_bgcolor='#111827',

        font=dict(
            color='#F9FAFB',
            size=13
        ),

        title=dict(
            font=dict(
                color='#F9FAFB',
                size=22
            )
        ),

        xaxis=dict(
            title='Hour of the Day',
            tickmode='linear',
            dtick=1,
            tickfont=dict(color='#E5E7EB'),
            gridcolor='#374151'
        ),

        yaxis=dict(
            title='Average Rentals',
            tickfont=dict(color='#E5E7EB'),
            gridcolor='#374151'
        ),

        legend=dict(
            font=dict(color='#F9FAFB')
        )
    )

    st.plotly_chart(
        fig_workingday,
        use_container_width=True
    )

# ============================================================
# PAGE 5: DEMAND PREDICTIONS PAGE
# ============================================================

elif selected_page == "Demand Predictions":

    st.title("Demand Predictions")

    st.write(
        "Explore historical bike-sharing demand scenarios using "
        "a trained Random Forest model, previous rental demand "
        "and selected weather conditions."
    )

    st.markdown("""
    <div style="
        background-color: #1c3328;
        border: 1px solid #36563d;
        border-left: 5px solid #c5f85c;
        border-radius: 10px;
        padding: 20px;
        margin: 20px 0;
        color: #f2f5f2;
        font-size: 1.05rem;
    ">
        <strong style="color: #c5f85c;">
            HISTORICAL DEMAND SIMULATOR
        </strong>
        <br><br>
        This simulator uses historical dates from 2011–2012.
        It is not a live forecasting system.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <h3 style="
        color: #c5f85c !important;
        font-size: 1.5rem;
        font-weight: 700;
        margin-top: 25px;
    ">
        Model Performance and Limitations
    </h3>
    """, unsafe_allow_html=True)

    with st.expander("View Model Validation Results", expanded=True):

        st.markdown("""
        ### Time-Series Cross-Validation

        | Forecasting Method | MAE | RMSE | R² |
        |---|---:|---:|---:|
        | Random Forest | 896.34 | 1090.36 | -0.4665 |
        | 14-Day Moving Average | 708.48 | 933.03 | 0.0284 |

        The 14-day moving average achieved approximately 21%
        lower mean absolute error than the Random Forest
        and performed better in four of five validation folds.

        The Random Forest is retained for historical scenario
        exploration rather than as the preferred operational
        forecasting method.

        The evaluation uses actual previous rental demand
        and observed weather conditions. The historical test
        period was also used during earlier model comparisons,
        so it is not a fully independent evaluation.
        """)

    # Prepare historical demand data
    prediction_data = day.copy()

    # Calculate historical rolling averages
    prediction_data['rolling_mean_7'] = (
        prediction_data['cnt']
        .shift(1)
        .rolling(window=7)
        .mean()
    )

    prediction_data['rolling_mean_14'] = (
        prediction_data['cnt']
        .shift(1)
        .rolling(window=14)
        .mean()
    )

    # Remove rows with missing rolling averages
    prediction_data = prediction_data.dropna(
        subset=['rolling_mean_7', 'rolling_mean_14']
    )

    # Prediction Input Form
    st.subheader("Bike Rental Demand Prediction")

    with st.form("prediction_form"):

        st.write(
            "Select a historical date and adjust the weather "
            "conditions to explore estimated bike rental demand."
        )

        st.caption(
            "Weather sliders use normalised values from 0 to 1, "
            "consistent with the model's training data. "
            "These values are not direct measurements in degrees, "
            "percentages or kilometres per hour."
        )

        col1, col2 = st.columns(2)

        with col1:

            selected_date = st.date_input(
                "Prediction Date",
                min_value=prediction_data['dteday'].min().date(),
                max_value=prediction_data['dteday'].max().date(),
                value=prediction_data['dteday'].max().date()
            )

            weathersit = st.selectbox(
                "Weather Condition",
                options=[1, 2, 3],
                format_func=lambda x: {
                    1: "Clear / Partly Cloudy",
                    2: "Mist / Cloudy",
                    3: "Light Rain / Snow"
                }[x]
            )

        with col2:

            temp = st.slider(
                "Temperature",
                min_value=0.0,
                max_value=1.0,
                value=0.5
            )

            atemp = st.slider(
                "Feels-like Temperature",
                min_value=0.0,
                max_value=1.0,
                value=0.5
            )

            hum = st.slider(
                "Humidity",
                min_value=0.0,
                max_value=1.0,
                value=0.5
            )

            windspeed = st.slider(
                "Windspeed",
                min_value=0.0,
                max_value=1.0,
                value=0.2
            )

        submitted = st.form_submit_button("Predict Bike Demand")

    # Generate bike demand prediction
    if submitted:

        # Get historical data before the selected prediction date
        historical_data = day[
            day['dteday'] < pd.Timestamp(selected_date)
        ]

        # Check that enough historical data is available
        if len(historical_data) < 14:
            st.error(
                "At least 14 previous days of historical data are required."
            )
            st.stop()

        # Calculate rolling averages using previous days only
        rolling_mean_7 = historical_data['cnt'].tail(7).mean()
        rolling_mean_14 = historical_data['cnt'].tail(14).mean()

        # Store historical demand averages for display
        average_7_days = rolling_mean_7
        average_14_days = rolling_mean_14

        # Retrieve calendar features for the selected date
        selected_day = day[
            day['dteday'] == pd.Timestamp(selected_date)
        ].iloc[0]

        season = selected_day['season']
        yr = selected_day['yr']
        mnth = selected_day['mnth']
        holiday = selected_day['holiday']
        weekday = selected_day['weekday']
        workingday = selected_day['workingday']

        # Prepare model input
        input_data = pd.DataFrame([{
            'season': season,
            'yr': yr,
            'mnth': mnth,
            'holiday': holiday,
            'weekday': weekday,
            'workingday': workingday,
            'weathersit': weathersit,
            'temp': temp,
            'atemp': atemp,
            'hum': hum,
            'windspeed': windspeed,
            'rolling_mean_7': rolling_mean_7,
            'rolling_mean_14': rolling_mean_14
        }])

        # Predict demand
        prediction = model.predict(input_data)[0]

        # Display prediction result
        predicted_rentals = max(0, round(prediction))

        # Display premium KPI cards
        st.markdown(
            f"""
    <div class="kpi-container">

    <div class="kpi-card">
        <p class="kpi-label">PREDICTED RENTALS</p>
        <h2 class="kpi-value">{predicted_rentals:,}</h2>
        <p class="kpi-description">Estimated daily demand</p>
    </div>

    <div class="kpi-card">
        <p class="kpi-label">7-DAY AVERAGE</p>
        <h2 class="kpi-value">{average_7_days:,.0f}</h2>
        <p class="kpi-description">Recent historical demand</p>
    </div>

    <div class="kpi-card">
        <p class="kpi-label">14-DAY AVERAGE</p>
        <h2 class="kpi-value">{average_14_days:,.0f}</h2>
        <p class="kpi-description">Longer-term historical demand</p>
    </div>

    </div>
""",
            unsafe_allow_html=True
        )

        # Prepare demand comparison data
        comparison_data = pd.DataFrame({
            'Metric': [
                'Predicted Demand',
                '7-Day Average',
                '14-Day Average'
            ],
            'Rentals': [
                predicted_rentals,
                average_7_days,
                average_14_days
            ]
        })

        # Create demand comparison chart
        fig_comparison = px.bar(
            comparison_data,
            x='Metric',
            y='Rentals',
            title='Predicted Demand vs Historical Averages',
            color='Metric',
            color_discrete_map={
                'Predicted Demand': '#C5F85C',
                '7-Day Average': '#4B8F5C',
                '14-Day Average': '#315B35'
            }
        )

        fig_comparison.update_layout(
            plot_bgcolor='#111827',
            paper_bgcolor='#111827',

            font=dict(
                color='#F9FAFB',
                size=13
            ),

            title=dict(
                font=dict(
                    color='#F9FAFB',
                    size=22
                )
            ),

            xaxis=dict(
                title=None,
                tickfont=dict(color='#E5E7EB'),
                showgrid=False
            ),

            yaxis=dict(
                title='Average Bike Rentals',
                tickfont=dict(color='#E5E7EB'),
                gridcolor='#374151'
            ),

            showlegend=False
        )

        st.plotly_chart(
            fig_comparison,
            use_container_width=True
        )

# ============================================================
# PAGE 6: BUSINESS INSIGHTS PAGE
# ============================================================

elif selected_page == "Business Insights":

    st.title("Business Insights")

    st.write(
        "Explore analytical findings and recommendations "
        "for bike-sharing operations."
    )

    # Business Insights Page

    st.subheader("Business Performance Insights")

    st.write(
        "Explore key findings from our bike-sharing analysis "
        "and their implications for business operations."
    )

    # Demand Outlook
    st.subheader("Demand Outlook")

    # Calculate average historical demand
    average_daily_demand = day['cnt'].mean()

    # Display historical demand
    st.metric(
        label="Historical Average Daily Rentals",
        value=f"{average_daily_demand:,.0f}"
    )

    # Business interpretation
    st.markdown(
        f"""
<div class="insight-card">
    <p>
        The bike-sharing system recorded an average of
        <strong>{average_daily_demand:,.0f} rentals per day</strong>
        across the historical dataset. This provides a baseline
        for evaluating demand fluctuations and planning
        bike availability.
    </p>
</div>
""",
        unsafe_allow_html=True
    )

    # Weather Impact Insight
    st.subheader("Weather Impact")

    weather_insight = (
        "Our analysis shows that bike rentals are highest "
        "during clear or partly cloudy weather. Demand "
        "decreases as weather conditions become less favourable. "
        "Bike-sharing operators should consider weather forecasts "
        "when planning bike availability and operational resources."
    )

    st.markdown(
        f"""
<div class="insight-card">
    <p>
        {weather_insight}
    </p>
</div>
""",
        unsafe_allow_html=True
    )
    # Weather-Based Business Recommendations
    st.subheader("Operational Recommendations")

    st.markdown(
        """
<div class="insight-card">
    <p>
        <strong>Clear Weather:</strong>
        Prepare for potentially higher rental demand by
        ensuring sufficient fleet availability.
    </p>
    <br>
    <p>
        <strong>Cloudy or Misty Weather:</strong>
        Monitor demand patterns and adjust operational
        resources according to customer activity.
    </p>
    <br>
    <p>
        <strong>Rainy or Snowy Weather:</strong>
        Prepare for potentially lower rental activity and
        consider adjusting operational schedules.
    </p>
    <br>
    <p>
        <strong>Operational Limitation:</strong>
        Station-level data would be required to make
        specific bike redistribution and station
        availability recommendations.
    </p>
</div>
""",
        unsafe_allow_html=True
    )

    # Customer Behaviour Insights
    st.subheader("Customer Behaviour Insights")

    st.markdown(
        """
<div class="insight-card">
    <p>
        <strong>Registered Riders:</strong>
        Rental activity shows clear morning and evening
        peaks, suggesting that commuting may be an
        important use of the bike-sharing system.
    </p>
    <br>
    <p>
        <strong>Casual Riders:</strong>
        Rental activity is more concentrated around midday
        and afternoon, suggesting a stronger recreational
        usage pattern.
    </p>
    <br>
    <p>
        <strong>Business Opportunity:</strong>
        Operators could explore targeted promotions for
        casual riders while maintaining sufficient bike
        availability during peak demand periods.
    </p>
</div>
""",
        unsafe_allow_html=True
    )

    # Seasonal Demand Insights
    st.subheader("Seasonal Demand Insights")

    seasonal_demand = (
        day.groupby('season')['cnt']
        .mean()
        .sort_values(ascending=False)
    )

    highest_demand_season = seasonal_demand.index[0]
    highest_demand_value = seasonal_demand.iloc[0]

    lowest_demand_season = seasonal_demand.index[-1]
    lowest_demand_value = seasonal_demand.iloc[-1]


    # Map season codes to season names
    highest_demand_name = season_names[highest_demand_season]
    lowest_demand_name = season_names[lowest_demand_season]

    st.markdown(
        f"""
<div class="insight-card">
    <p>
        <strong>Highest Average Demand:</strong>
        {highest_demand_name} (Season {highest_demand_season}), with
        {highest_demand_value:,.0f} average daily rentals.
    </p>
    <br>
    <p>
        <strong>Lowest Average Demand:</strong>
        {lowest_demand_name} (Season {lowest_demand_season}), with
        {lowest_demand_value:,.0f} average daily rentals.
    </p>
    <br>
    <p>
        <strong>Business Opportunity:</strong>
        Bike-sharing operators can use seasonal demand patterns
        to plan fleet availability, maintenance schedules and
        operational resources throughout the year.
    </p>
</div>
""",
        unsafe_allow_html=True
    )
    # Strategic Business Recommendations
    st.subheader("Strategic Business Recommendations")

    st.markdown(
        """
<div class="insight-card">
    <p>
        <strong>1. Fleet Management:</strong>
        Adjust bike availability according to historical
        demand patterns and expected customer activity.
    </p>
    <p>
        <strong>2. Weather Planning:</strong>
        Incorporate weather forecasts into operational
        planning to anticipate changes in rental demand.
    </p>
    <p>
        <strong>3. Customer Engagement:</strong>
        Develop targeted promotions for casual riders
        while maintaining reliable service for registered users.
    </p>
    <p>
        <strong>4. Seasonal Planning:</strong>
        Align maintenance schedules and fleet capacity
        with seasonal demand fluctuations.
    </p>
</div>
""",
        unsafe_allow_html=True
    )

    