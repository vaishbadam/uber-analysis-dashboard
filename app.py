import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Uber Trip Analytics", page_icon="🚕", layout="wide")
st.title("🚕 Uber Trip Analytics Dashboard")
st.caption("Interactive analytics demo • Dataset is synthetic and for learning only")

@st.cache_data
def load_data():
    df = pd.read_csv("uber_trips.csv", parse_dates=["trip_datetime"])
    df["trip_date"] = df["trip_datetime"].dt.date
    df["hour"] = df["trip_datetime"].dt.hour
    df["day_name"] = df["trip_datetime"].dt.day_name()
    df["month"] = df["trip_datetime"].dt.strftime("%b %Y")
    return df

df = load_data()
st.sidebar.header("Dashboard filters")
cities = st.sidebar.multiselect("City", sorted(df.city.unique()), default=sorted(df.city.unique()))
vehicles = st.sidebar.multiselect("Vehicle type", sorted(df.vehicle_type.unique()), default=sorted(df.vehicle_type.unique()))
statuses = st.sidebar.multiselect("Trip status", sorted(df.trip_status.unique()), default=["Completed"])
min_date, max_date = df.trip_date.min(), df.trip_date.max()
date_range = st.sidebar.date_input("Trip date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)

filtered = df[df.city.isin(cities) & df.vehicle_type.isin(vehicles) & df.trip_status.isin(statuses)].copy()
if isinstance(date_range, tuple) and len(date_range) == 2:
    filtered = filtered[(filtered.trip_date >= date_range[0]) & (filtered.trip_date <= date_range[1])]

if filtered.empty:
    st.warning("No trips match these filters. Change one or more filters.")
    st.stop()

completed = filtered[filtered.trip_status == "Completed"]
revenue = completed.fare_amount.sum()
avg_fare = completed.fare_amount.mean() if not completed.empty else 0
avg_distance = completed.distance_km.mean() if not completed.empty else 0
cancel_rate = (filtered.trip_status.eq("Cancelled").mean() * 100) if len(filtered) else 0

c1,c2,c3,c4 = st.columns(4)
c1.metric("Trips in selection", f"{len(filtered):,}")
c2.metric("Completed-trip revenue", f"₹{revenue:,.0f}")
c3.metric("Average completed fare", f"₹{avg_fare:,.0f}")
c4.metric("Cancellation rate", f"{cancel_rate:.1f}%")

st.divider()
left,right=st.columns(2)
with left:
    by_date=completed.groupby("trip_date",as_index=False).agg(trips=("trip_id","count"),revenue=("fare_amount","sum"))
    fig=px.line(by_date,x="trip_date",y="revenue",markers=True,title="Revenue trend")
    st.plotly_chart(fig,use_container_width=True)
with right:
    by_city=completed.groupby("city",as_index=False).fare_amount.sum().sort_values("fare_amount",ascending=False)
    fig=px.bar(by_city,x="city",y="fare_amount",title="Revenue by city",labels={"fare_amount":"Revenue (₹)","city":"City"})
    st.plotly_chart(fig,use_container_width=True)

left,right=st.columns(2)
with left:
    by_vehicle=completed.groupby("vehicle_type",as_index=False).agg(trips=("trip_id","count"),revenue=("fare_amount","sum"))
    fig=px.bar(by_vehicle,x="vehicle_type",y="trips",color="vehicle_type",title="Completed trips by vehicle type")
    st.plotly_chart(fig,use_container_width=True)
with right:
    by_hour=filtered.groupby("hour",as_index=False).size().rename(columns={"size":"trips"})
    fig=px.line(by_hour,x="hour",y="trips",markers=True,title="Demand by hour")
    st.plotly_chart(fig,use_container_width=True)

st.subheader("Trip data")
st.dataframe(filtered.sort_values("trip_datetime",ascending=False),use_container_width=True,hide_index=True)
csv_bytes=filtered.to_csv(index=False).encode("utf-8")
st.download_button("Download filtered data as CSV",csv_bytes,"filtered_uber_trips.csv","text/csv")
st.info("Learning note: the sample records and fares are synthetic. They do not represent official Uber data or actual pricing.")
