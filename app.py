import streamlit as st
import numpy as np
import pandas as pd
from PIL import Image
from src.predict import predict_emotion
import plotly.express as px
import os

DEPLOY = os.getenv("DEPLOY", "False") == "True"

if not DEPLOY:
    from streamlit_webrtc import webrtc_streamer
    from src.live.webcam_processor import EmotionProcessor
# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="EmotionSense",
    page_icon="😊",
    layout="wide"
)


st.markdown("""
<style>

div[data-testid="stMetric"]{
    background-color:#f8f9fa;
    border:1px solid #ddd;
    border-radius:10px;
    padding:15px;
}

div[data-testid="stMetric"] label{
    color:#000000 !important;
}

div[data-testid="stMetricValue"]{
    color:#000000 !important;
}

div[data-testid="stMetricDelta"]{
    color:#000000 !important;
}

</style>
""", unsafe_allow_html=True)

st.sidebar.title("🎭 EmotionSense")

st.sidebar.markdown("""
### AI Emotion Recognition

This application can:

- 😊 Detect emotions
- 📷 Analyze uploaded images
- 📸 Use your webcam
- 📊 Show analytics
- 📥 Export reports

---
Developed by Sandesh Charhate
""")



st.title("🎭 EmotionSense")

st.markdown("""
### AI-Powered Facial Emotion Recognition

Upload an image or capture one using your webcam to analyze facial emotions using Deep Learning.
""")
# Session history
if "history" not in st.session_state:
    st.session_state.history = []

if DEPLOY:
    tab1, tab2 = st.tabs([
        "📷 Detection",
        "📊 Analytics"
    ])
else:
    tab1, tab2, tab3 = st.tabs([
        "📷 Detection",
        "🎥 Live Webcam",
        "📊 Analytics"
    ])

# ===================================================
# Detection Tab
# ===================================================

with tab1:

    option = st.radio(
        "Choose Input",
        ["📁 Upload Image", "📷 Camera"],
        horizontal=True
    )

    image = None

    if option == "📁 Upload Image":

        uploaded = st.file_uploader(
            "Upload Image",
            type=["jpg", "jpeg", "png"]
        )

        if uploaded is not None:
            image = Image.open(uploaded).convert("RGB")

    else:

        camera = st.camera_input("Capture Image")

        if camera is not None:
            image = Image.open(camera).convert("RGB")

    if image is not None:

        img = np.array(image)

        with st.spinner("Analyzing Emotion..."):

            emotion, confidence, emoji, feedback, output, probabilities = predict_emotion(img)

        col1, col2 = st.columns([2,1])

        with col1:
            st.image(output, caption="Prediction", use_container_width=True)

        with col2:

            if emotion is None:
                st.error("No Face Detected")
            else:

                st.success(f"{emoji}  {emotion}")

                st.subheader("Confidence")

                st.progress(confidence)

                st.write(f"**{confidence*100:.2f}%**")


                #st.progress(confidence)

                if confidence > 0.90:
                    st.success(feedback)

                elif confidence > 0.70:
                    st.info(feedback)

                else:
                    st.warning(feedback)

                st.session_state.history.append(
                    {
                        "Emotion": emotion,
                        "Confidence": confidence
                    }
                )
                st.subheader("Emotion Probabilities")

                for emotion_name, score in sorted(
                    probabilities.items(),
                    key=lambda x: x[1],
                    reverse=True
                ):
                    st.write(f"**{emotion_name}**")
                    st.progress(score)
                    st.caption(f"{score*100:.2f}%")

# ===================================================
#Webcam Tab
# ===================================================
if not DEPLOY:

    with tab2:

        st.header("🎥 Live Emotion Detection")

        webrtc_streamer(
            key="emotion",
            video_processor_factory=EmotionProcessor,
            media_stream_constraints={
                "video": True,
                "audio": False
            }
        )

# ===================================================
# Analytics Tab
# ===================================================

analytics_tab = tab2 if DEPLOY else tab3

with analytics_tab:

    st.header("📊 Session Analytics")

    if len(st.session_state.history) == 0:

        st.warning("No predictions yet.")

    else:

        df = pd.DataFrame(st.session_state.history)

        # ---------------- Download CSV ----------------
        csv = df.to_csv(index=False)

        st.download_button(
            label="📥 Download CSV Report",
            data=csv,
            file_name="EmotionSense_Report.csv",
            mime="text/csv"
        )

        # ---------------- Prediction History ----------------
        st.subheader("Prediction History")

        st.dataframe(
            df,
            use_container_width=True
        )

        # ---------------- Emotion Frequency ----------------
        st.subheader("Emotion Frequency")

        counts = df["Emotion"].value_counts()

        st.bar_chart(counts)

        # ---------------- Pie Chart ----------------
        st.subheader("Emotion Distribution")

        import plotly.express as px

        fig = px.pie(
            df,
            names="Emotion",
            title="Emotion Distribution"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        # ---------------- Confidence Trend ----------------
        st.subheader("Confidence Trend")

        fig2 = px.line(
            df,
            y="Confidence",
            markers=True,
            title="Prediction Confidence"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

        # ---------------- Session Summary ----------------
        st.subheader("Session Summary")

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Total Predictions",
            len(df)
        )

        col2.metric(
            "Most Frequent Emotion",
            df["Emotion"].mode()[0]
        )

        col3.metric(
            "Average Confidence",
            f"{df['Confidence'].mean():.2f}%"
        )

        
        
        
        #-----Prediction Details--------
        
        
        st.subheader("Prediction Details")

        col1, col2 = st.columns(2)

        with col1:
            st.metric("Emotion", emotion)

        with col2:
            st.metric("Confidence", f"{confidence*100:.1f}%")
