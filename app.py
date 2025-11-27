import streamlit as st
import pandas as pd
from datetime import datetime
import json
from data_manager import save_data, load_data

# Load existing data if available
loaded_scenes, loaded_shots, loaded_cs, loaded_cont = load_data()
if loaded_scenes is not None and 'scenes' not in st.session_state:
    st.session_state.scenes = loaded_scenes
    st.session_state.shots = loaded_shots
    st.session_state.call_sheets = loaded_cs
    st.session_state.continuity = loaded_cont

# Page configuration
st.set_page_config(
    page_title="🎬 Film Production Tracker",
    page_icon="🎬",
    layout="wide"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main {
        background: linear-gradient(135deg, #1e293b 0%, #4338ca 50%, #1e293b 100%);
    }
    .stButton>button {
        width: 100%;
    }
    div[data-testid="stMetricValue"] {
        font-size: 28px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state for data persistence
if 'scenes' not in st.session_state:
    st.session_state.scenes = pd.DataFrame({
        'Scene #': ['1'],
        'Script Page': ['1'],
        'Location': ['INT. LIVING ROOM'],
        'Day/Night': ['DAY'],
        'Description': ['Sarah discovers the letter'],
        'Cast': ['Sarah, John'],
        'Status': ['Not Shot'],
        'Shoot Date': [''],
        'Notes': ['']
    })

if 'shots' not in st.session_state:
    st.session_state.shots = pd.DataFrame({
        'Scene #': ['1'],
        'Shot #': ['1A'],
        'Shot Type': ['Wide Shot'],
        'Camera': ['A Cam'],
        'Lens': ['35mm'],
        'Movement': ['Static'],
        'Takes': [3],
        'Selected Take': [2],
        'Duration': ['00:45'],
        'FPS': ['24'],
        'Notes': ['Good performance on take 2']
    })

if 'call_sheets' not in st.session_state:
    st.session_state.call_sheets = pd.DataFrame({
        'Date': ['2024-11-15'],
        'Call Time': ['06:00'],
        'Location': ['Studio A'],
        'Scenes': ['1-3, 5'],
        'Cast': ['Sarah, John, Mike'],
        'Crew Call': ['05:30'],
        'Weather': ['Clear'],
        'Notes': ['Early call for sunrise scenes']
    })

if 'continuity' not in st.session_state:
    st.session_state.continuity = pd.DataFrame({
        'Scene #': ['1'],
        'Shot #': ['1A'],
        'Timecode': ['00:00:45'],
        'Costume': ['Blue shirt, jeans'],
        'Props': ['Coffee mug (full)'],
        'Hair': ['Down, loose'],
        'Makeup': ['Natural'],
        'Notes': ['Watch continuity - mug level']
    })

# Header
st.markdown("<h1 style='text-align: center; color: white;'>🎬 Production Tracker</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center; color: #a5b4fc;'>Complete Shot List, Scenes & Continuity Manager</h3>",
            unsafe_allow_html=True)
st.markdown("---")

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["🎬 Scenes", "📷 Shots", "📅 Call Sheets", "✅ Continuity"])

# SCENES TAB
with tab1:
    st.header("Scene Breakdown")

    col1, col2, col3 = st.columns([2, 2, 1])

    with col1:
        if st.button("➕ Add New Scene", key="add_scene"):
            new_row = pd.DataFrame({
                'Scene #': [''],
                'Script Page': [''],
                'Location': [''],
                'Day/Night': ['DAY'],
                'Description': [''],
                'Cast': [''],
                'Status': ['Not Shot'],
                'Shoot Date': [''],
                'Notes': ['']
            })
            st.session_state.scenes = pd.concat([st.session_state.scenes, new_row], ignore_index=True)
            st.rerun()

    with col2:
        if st.button("🗑️ Delete Last Scene", key="del_scene"):
            if len(st.session_state.scenes) > 1:
                st.session_state.scenes = st.session_state.scenes[:-1]
                st.rerun()

    # Editable dataframe
    edited_scenes = st.data_editor(
        st.session_state.scenes,
        use_container_width=True,
        num_rows="dynamic",
        column_config={
            "Day/Night": st.column_config.SelectboxColumn(
                "Day/Night",
                options=["DAY", "NIGHT", "DAWN", "DUSK"]
            ),
            "Status": st.column_config.SelectboxColumn(
                "Status",
                options=["Not Shot", "In Progress", "Completed", "Pickup"]
            )
        }
    )
    st.session_state.scenes = edited_scenes

# SHOTS TAB
with tab2:
    st.header("Shot List")

    col1, col2, col3 = st.columns([2, 2, 1])

    with col1:
        if st.button("➕ Add New Shot", key="add_shot"):
            new_row = pd.DataFrame({
                'Scene #': [''],
                'Shot #': [''],
                'Shot Type': ['Wide Shot'],
                'Camera': ['A Cam'],
                'Lens': [''],
                'Movement': ['Static'],
                'Takes': [1],
                'Selected Take': [1],
                'Duration': [''],
                'FPS': ['24'],
                'Notes': ['']
            })
            st.session_state.shots = pd.concat([st.session_state.shots, new_row], ignore_index=True)
            st.rerun()

    with col2:
        if st.button("🗑️ Delete Last Shot", key="del_shot"):
            if len(st.session_state.shots) > 1:
                st.session_state.shots = st.session_state.shots[:-1]
                st.rerun()

    edited_shots = st.data_editor(
        st.session_state.shots,
        use_container_width=True,
        num_rows="dynamic",
        column_config={
            "Shot Type": st.column_config.SelectboxColumn(
                "Shot Type",
                options=["Wide Shot", "Medium Shot", "Close Up", "Extreme Close Up",
                         "Over Shoulder", "POV", "Two Shot", "Insert", "Establishing"]
            ),
            "Camera": st.column_config.SelectboxColumn(
                "Camera",
                options=["A Cam", "B Cam", "C Cam"]
            ),
            "Movement": st.column_config.SelectboxColumn(
                "Movement",
                options=["Static", "Pan", "Tilt", "Dolly", "Track", "Crane",
                         "Handheld", "Steadicam", "Gimbal"]
            ),
            "FPS": st.column_config.SelectboxColumn(
                "FPS",
                options=["24", "25", "30", "48", "60", "120"]
            ),
            "Takes": st.column_config.NumberColumn("Takes", min_value=1),
            "Selected Take": st.column_config.NumberColumn("Selected Take", min_value=1)
        }
    )
    st.session_state.shots = edited_shots

# CALL SHEETS TAB
with tab3:
    st.header("Call Sheets")

    col1, col2, col3 = st.columns([2, 2, 1])

    with col1:
        if st.button("➕ Add New Call Sheet", key="add_cs"):
            new_row = pd.DataFrame({
                'Date': [''],
                'Call Time': [''],
                'Location': [''],
                'Scenes': [''],
                'Cast': [''],
                'Crew Call': [''],
                'Weather': [''],
                'Notes': ['']
            })
            st.session_state.call_sheets = pd.concat([st.session_state.call_sheets, new_row], ignore_index=True)
            st.rerun()

    with col2:
        if st.button("🗑️ Delete Last Call Sheet", key="del_cs"):
            if len(st.session_state.call_sheets) > 1:
                st.session_state.call_sheets = st.session_state.call_sheets[:-1]
                st.rerun()

    edited_cs = st.data_editor(
        st.session_state.call_sheets,
        use_container_width=True,
        num_rows="dynamic"
    )
    st.session_state.call_sheets = edited_cs

# CONTINUITY TAB
with tab4:
    st.header("Continuity Notes")

    col1, col2, col3 = st.columns([2, 2, 1])

    with col1:
        if st.button("➕ Add Continuity Note", key="add_cont"):
            new_row = pd.DataFrame({
                'Scene #': [''],
                'Shot #': [''],
                'Timecode': [''],
                'Costume': [''],
                'Props': [''],
                'Hair': [''],
                'Makeup': [''],
                'Notes': ['']
            })
            st.session_state.continuity = pd.concat([st.session_state.continuity, new_row], ignore_index=True)
            st.rerun()

    with col2:
        if st.button("🗑️ Delete Last Note", key="del_cont"):
            if len(st.session_state.continuity) > 1:
                st.session_state.continuity = st.session_state.continuity[:-1]
                st.rerun()

    edited_cont = st.data_editor(
        st.session_state.continuity,
        use_container_width=True,
        num_rows="dynamic"
    )
    st.session_state.continuity = edited_cont

# Statistics Section
st.markdown("---")
st.header("📋 Production Statistics")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Scenes", len(st.session_state.scenes))

with col2:
    st.metric("Total Shots", len(st.session_state.shots))

with col3:
    completed = len(st.session_state.scenes[st.session_state.scenes['Status'] == 'Completed'])
    st.metric("Completed Scenes", completed)

with col4:
    st.metric("Call Sheets", len(st.session_state.call_sheets))

# Download Section
st.markdown("---")
st.header("💾 Export Data")

col1, col2, col3, col4 = st.columns(4)

with col1:
    csv_scenes = st.session_state.scenes.to_csv(index=False)
    st.download_button(
        "📥 Download Scenes (CSV)",
        csv_scenes,
        "scenes.csv",
        "text/csv"
    )

with col2:
    csv_shots = st.session_state.shots.to_csv(index=False)
    st.download_button(
        "📥 Download Shots (CSV)",
        csv_shots,
        "shots.csv",
        "text/csv"
    )

with col3:
    csv_cs = st.session_state.call_sheets.to_csv(index=False)
    st.download_button(
        "📥 Download Call Sheets (CSV)",
        csv_cs,
        "call_sheets.csv",
        "text/csv"
    )

with col4:
    csv_cont = st.session_state.continuity.to_csv(index=False)
    st.download_button(
        "📥 Download Continuity (CSV)",
        csv_cont,
        "continuity.csv",
        "text/csv"
    )

# Excel export (all sheets in one file)
st.markdown("---")
from io import BytesIO


def to_excel(scenes, shots, call_sheets, continuity):
    output = BytesIO()
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        scenes.to_excel(writer, sheet_name='Scenes', index=False)
        shots.to_excel(writer, sheet_name='Shots', index=False)
        call_sheets.to_excel(writer, sheet_name='Call Sheets', index=False)
        continuity.to_excel(writer, sheet_name='Continuity', index=False)
    return output.getvalue()


excel_data = to_excel(
    st.session_state.scenes,
    st.session_state.shots,
    st.session_state.call_sheets,
    st.session_state.continuity
)

st.download_button(
    "📊 Download Complete Production Book (Excel)",
    excel_data,
    "film_production_tracker.xlsx",
    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    use_container_width=True
)

# Auto-save button
if st.button("💾 Save All Data", use_container_width=True):
    save_data(
        st.session_state.scenes,
        st.session_state.shots,
        st.session_state.call_sheets,
        st.session_state.continuity
    )
    st.success("✅ Data saved successfully!")

# Quick Guide
st.markdown("---")
st.header("💡 Quick Guide")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    **🎬 Scenes Tab:**
    - Track all scenes from your script
    - Mark shooting status and dates
    - Note cast requirements per scene
    - Add location and time of day info

    **📷 Shots Tab:**
    - Detailed shot-by-shot breakdown
    - Track camera, lens, and movement
    - Record takes and select best one
    - Note duration and frame rate
    """)

with col2:
    st.markdown("""
    **📅 Call Sheets Tab:**
    - Daily shooting schedule
    - Call times for cast and crew
    - Location and weather info
    - Scenes scheduled per day

    **✅ Continuity Tab:**
    - Track costume details per shot
    - Props positioning and status
    - Hair and makeup consistency
    - Critical continuity notes
    """)