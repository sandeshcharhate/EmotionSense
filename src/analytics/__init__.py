csv = df.to_csv(index=False)

st.download_button(
    "📥 Download CSV",
    csv,
    "emotion_report.csv",
    "text/csv"
)


fig = px.pie(
    df,
    names="Emotion",
    title="Emotion Distribution"
)

st.plotly_chart(
    fig,
    use_container_width=True
)