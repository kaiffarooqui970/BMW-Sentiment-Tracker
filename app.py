import streamlit as pd_stream
import pandas as pd
import os

# Set page configuration for a sleek layout
pd_stream.set_page_config(
    page_title="BMW Connected Services Analytics",
    page_icon="🚗",
    layout="wide"
)

# Load the structured analytical dataset
data_path = 'data/bmw_reviews_analyzed.csv'

if not os.path.exists(data_path):
    pd_stream.error(f"❌ Analysis data file not found at {data_path}. Please execute analyzer.py first!")
else:
    df = pd.read_csv(data_path)

    # --- Header Banner ---
    pd_stream.title("🚗 My BMW App - Software Quality Intelligence")
    pd_stream.markdown(
        "**Executive Portfolio Asset** | Automated Sentiment Clustering and Quality Assurance Insights for BMW ConnectedDrive Services."
    )
    pd_stream.markdown("---")

    # --- High-Impact Metrics (The 3-Second Rule) ---
    total_reviews = len(df)
    
    # Calculate the most prevalent failing component dynamically
    top_feature = df['feature'].value_counts().idxmax()
    top_feature_pct = (df['feature'].value_counts().max() / total_reviews) * 100
    
    # Calculate High Severity percentage
    high_sev_count = len(df[df['severity'] == 'High'])
    high_sev_pct = (high_sev_count / total_reviews) * 100

    col1, col2, col3 = pd_stream.columns(3)
    with col1:
        pd_stream.metric(label="Total Critical Feedback Analyzed", value=total_reviews)
    with col2:
        pd_stream.metric(label="Primary Vulnerability Pillar", value=top_feature, delta=f"{top_feature_pct:.1f}% of volume")
    with col3:
        pd_stream.metric(label="High-Severity Core Outages", value=f"{high_sev_count} Bugs", delta=f"{high_sev_pct:.1f}% Critical Risk")

    pd_stream.markdown("---")

    # --- Analytics & Visualizations Layer ---
    col_left, col_right = pd_stream.columns([1, 1])

    with col_left:
        pd_stream.subheader("📊 Vulnerability Volume by App Feature")
        feature_counts = df['feature'].value_counts().reset_index()
        feature_counts.columns = ['Feature Component', 'Complaint Count']
        
        # Native Streamlit bar chart for high-speed performance rendering
        pd_stream.bar_chart(data=feature_counts, x='Feature Component', y='Complaint Count', use_container_width=True)

    with col_right:
        pd_stream.subheader("⚠️ Technical Bug Severity Matrix")
        severity_counts = df['severity'].value_counts().reset_index()
        severity_counts.columns = ['Severity Level', 'Count']
        
        # Native Streamlit area/bar representation for severity layers
        pd_stream.bar_chart(data=severity_counts, x='Severity Level', y='Count', use_container_width=True)

    pd_stream.markdown("---")

    # --- Interactive Deep Dive Explorer ---
    pd_stream.subheader("🔍 Deep-Dive Quality Assurance Logs")
    pd_stream.markdown("Filter down to specific core pillars to isolate exact customer feedback and extracted bug strings.")

    # Dropdown interactive filter selector
    selected_feature = pd_stream.selectbox(
        "Select App Feature to Isolate:",
        options=["All Components"] + list(df['feature'].unique())
    )

    # Filter data based on dropdown state
    if selected_feature == "All Components":
        filtered_df = df
    else:
        filtered_df = df[df['feature'] == selected_feature]

    # Render clean interactive data frame for audit review
    pd_stream.dataframe(
        filtered_df[['rating', 'severity', 'sub_issue', 'review_text']].sort_values(by='rating'),
        column_config={
            "rating": "⭐ Rating",
            "severity": "Severity",
            "sub_issue": "Extracted Technical Bug",
            "review_text": "Raw Customer Feedback Log"
        },
        use_container_width=True,
        hide_index=True
    )