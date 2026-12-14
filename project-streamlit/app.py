
import streamlit as st

# ---------- 1. Page setup ----------
st.set_page_config(
    page_title="BusBuddy AI",
    page_icon="🚌",
    layout="centered"
)

# ---------- 2. Memory (session_state) ----------
if "search_history" not in st.session_state:
    st.session_state.search_history = []

# Sample bus information
buses = [
    {
        "number": "101",
        "origin": "Main Gate",
        "destination": "City College",
        "arrival": "10 minutes"
    },
    {
        "number": "202",
        "origin": "Railway Station",
        "destination": "City College",
        "arrival": "15 minutes"
    },
    {
        "number": "303",
        "origin": "Main Gate",
        "destination": "Bus Stand",
        "arrival": "5 minutes"
    },
    {
        "number": "404",
        "origin": "Bus Stand",
        "destination": "Railway Station",
        "arrival": "20 minutes"
    }
]

# ---------- 3. Sidebar ----------
with st.sidebar:
    st.title("🚌 BusBuddy AI")
    st.write("Smart Bus Tracking Assistant")
    st.divider()

    st.subheader("About")
    st.write(
        "BusBuddy AI helps students and passengers "
        "find bus routes and estimated arrival information."
    )

    st.write("**Technology:** Python + Streamlit")
    st.write("**Event:** Buildathon 2")

    st.divider()

    if st.button("Clear Search History"):
        st.session_state.search_history = []
        st.rerun()

# ---------- 4. Title ----------
st.title("🚌 BusBuddy AI")
st.subheader("Smart Bus Tracking Assistant")

st.caption(
    "Find your bus and plan your journey easily!"
)

st.divider()

# ---------- 5. Inputs ----------
st.header("🔍 Search Your Bus")

origin = st.text_input(
    "Starting Location",
    placeholder="Example: Main Gate"
)

destination = st.text_input(
    "Destination",
    placeholder="Example: City College"
)

# ---------- 6. Action + Logic ----------
if st.button("Search Bus", type="primary"):

    if origin.strip() and destination.strip():

        results = []

        for bus in buses:
            if (
                bus["origin"].lower() == origin.strip().lower()
                and bus["destination"].lower()
                == destination.strip().lower()
            ):
                results.append(bus)

        st.session_state.search_history.append(
            f"{origin} → {destination}"
        )

        if results:
            st.success("Bus routes found successfully!")

            # ---------- 7. Output ----------
            st.header("🚌 Available Buses")

            for bus in results:
                with st.container(border=True):
                    st.subheader(
                        f"Bus Number: {bus['number']}"
                    )

                    col1, col2 = st.columns(2)

                    with col1:
                        st.write("**From:**")
                        st.write(bus["origin"])

                    with col2:
                        st.write("**To:**")
                        st.write(bus["destination"])

                    st.metric(
                        "Estimated Arrival",
                        bus["arrival"]
                    )

        else:
            st.warning(
                "No buses found for this route. "
                "Please try another location."
            )

    else:
        st.warning(
            "Please enter both starting location "
            "and destination."
        )

# ---------- Search History ----------
st.divider()
st.header("📋 Search History")

if st.session_state.search_history:

    for number, item in enumerate(
        reversed(st.session_state.search_history),
        start=1
    ):
        st.write(f"{number}. {item}")

else:
    st.info("No search history available.")

# ---------- Project Information ----------
st.divider()

st.header("✨ Project Features")

st.write("1. Search buses using starting and destination locations.")
st.write("2. Display available bus routes.")
st.write("3. Show estimated bus arrival information.")
st.write("4. Store previous searches.")
st.write("5. Simple and user-friendly interface.")

st.success(
    "BusBuddy AI – Making Bus Travel Smarter and Easier!"
)
