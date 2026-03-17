import streamlit as st
from methods import prompt, get_tracks,convert_to_pdf

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Tech Track Guide",
    page_icon="🚀",
    layout="centered"
)

# -----------------------------
# UI Header
# -----------------------------
st.title("🚀 Tech Industry Roadmap Guide")
st.markdown("Discover **technology career tracks** and generate a **learning roadmap**.")

# -----------------------------
# Load Tracks (Cached)
# -----------------------------
@st.cache_data(show_spinner="Loading tech tracks...")
def load_tracks_data():
    try:
        return get_tracks()
    except Exception as e:
        st.error("Failed to load tracks. Please check your setup.")
        st.stop()
        return None

tracks_data = load_tracks_data()

if tracks_data:
    tracks_dict = tracks_data.tracks

    # -----------------------------
    # Selection UI
    # -----------------------------
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader(" What is the field that you want to pursue?")
        field = st.selectbox("Choose a field:", options=list(tracks_dict.keys()))

    with col2:
        if field:
            st.subheader(" What is the track you want to pursue in that field?")
            track = st.selectbox("Choose a track:", options=tracks_dict[field])
        else:
            st.info("Please select a field first to see the tracks in that field.")
            track = None

    st.divider()

    # -----------------------------
    # Roadmap Generation
    # -----------------------------
   
    if st.button(f"Generate My Roadmap for {track}", use_container_width=True , disabled = not track ):
        with st.spinner(f"Designing your {track} roadmap..."):
            try:
                roadmap = prompt(track)
                st.markdown(roadmap)

                # Convert roadmap to PDF bytes
                pdf_bytes = convert_to_pdf(roadmap)

                # Streamlit download button
                st.download_button(
                    label="📄 Download PDF of Roadmap",
                    data=pdf_bytes,
                    file_name=f"{track.replace(' ', '_')}_Roadmap.pdf",
                    mime="application/pdf"
                )

            except Exception as e:
                st.error("Roadmap generation failed because of a technical error.")
=======
import streamlit as st
from methods import prompt, get_tracks,convert_to_pdf

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Tech Track Guide",
    page_icon="🚀",
    layout="centered"
)

# -----------------------------
# UI Header
# -----------------------------
st.title("🚀 Tech Industry Roadmap Guide")
st.markdown("Discover **technology career tracks** and generate a **learning roadmap**.")

# -----------------------------
# Load Tracks (Cached)
# -----------------------------
@st.cache_data(show_spinner="Loading tech tracks...")
def load_tracks_data():
    try:
        return get_tracks()
    except Exception as e:
        st.error("Failed to load tracks. Please check your setup.")
        st.stop()
        return None

tracks_data = load_tracks_data()

if tracks_data:
    tracks_dict = tracks_data.tracks

    # -----------------------------
    # Selection UI
    # -----------------------------
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader(" What is the field that you want to pursue?")
        field = st.selectbox("Choose a field:", options=list(tracks_dict.keys()))

    with col2:
        if field:
            st.subheader(" What is the track you want to pursue in that field?")
            track = st.selectbox("Choose a track:", options=tracks_dict[field])
        else:
            st.info("Please select a field first to see the tracks in that field.")
            track = None

    st.divider()

    # -----------------------------
    # Roadmap Generation
    # -----------------------------
   
    if st.button(f"Generate My Roadmap for {track}", use_container_width=True , disabled = not track ):
        with st.spinner(f"Designing your {track} roadmap..."):
            try:
                roadmap = prompt(track)
                st.markdown(roadmap)

                # Convert roadmap to PDF bytes
                pdf_bytes = convert_to_pdf(roadmap)

                # Streamlit download button
                st.download_button(
                    label="📄 Download PDF of Roadmap",
                    data=pdf_bytes,
                    file_name=f"{track.replace(' ', '_')}_Roadmap.pdf",
                    mime="application/pdf"
                )

            except Exception as e:
                st.error("Roadmap generation failed because of a technical error.")
>>>>>>> 042f0aa (Initial commit for the Tool_for_Guide)
                st.exception(e)