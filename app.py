import streamlit as st
from airline_routes import FlightGraph
import pandas as pd

st.set_page_config(page_title="Airline Route Manager", layout="wide")
st.title("Airline Route Management System")

# --- Persist graph object using Streamlit session state ---
if 'graph' not in st.session_state:
    st.session_state['graph'] = FlightGraph()
graph = st.session_state['graph']

st.header("Load Dataset")
uploaded = st.file_uploader("Upload flights.csv (must contain 'origin' and 'dest' columns)", type=['csv'])
if uploaded:
    df = pd.read_csv(uploaded)
    if 'origin' in df and 'dest' in df:
        for _, row in df.iterrows():
           
            if pd.notnull(row['origin']) and pd.notnull(row['dest']):
                graph.add_route(str(row['origin']), str(row['dest']))
        st.success("Dataset loaded successfully!")
    else:
        st.error("CSV must contain 'origin' and 'dest' columns.")

st.header("Display All Routes")
if st.button("Show Routes"):
    all_routes = {}
    for airport in graph.graph:
        all_routes[airport] = graph.graph[airport].to_list()
    st.json(all_routes)

st.header("Add Flight Route")
col1, col2 = st.columns(2)
with col1:
    src = st.text_input("Source Airport (e.g., LAX)", key="add_src")
with col2:
    dst = st.text_input("Destination Airport (e.g., JFK)", key="add_dst")
if st.button("Add Route"):
    if src and dst:
        graph.add_route(src, dst)
        st.success(f"Route added: {src} → {dst}")
    else:
        st.error("Both fields are required.")

st.header("Remove Flight Route")
col3, col4 = st.columns(2)
with col3:
    src_rem = st.text_input("Source Airport to Remove Route From", key="rem_src")
with col4:
    dst_rem = st.text_input("Destination Airport to Remove", key="rem_dst")
if st.button("Remove Route"):
    if graph.remove_route(src_rem, dst_rem):
        st.success("Route removed successfully!")
    else:
        st.error("Route not found.")

st.header("Find Shortest Path (BFS)")
col5, col6 = st.columns(2)
with col5:
    start = st.text_input("Start Airport (e.g., LAX)", key="start")
with col6:
    goal = st.text_input("Goal Airport (e.g., ATL)", key="goal")
if st.button("Find Shortest Path"):
    path = graph.shortest_route(start, goal)
    if path:
        st.success(f"Shortest Path: {' → '.join(path)}")
    else:
        st.error("No route found.")
