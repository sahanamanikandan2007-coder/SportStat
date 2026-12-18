
import streamlit as st
import pandas as pd

from database import (
    create_tables,
    add_team,
    get_teams,
    add_match,
    get_matches,
    update_match_result
)

from ranking import calculate_rankings


# Page Configuration
st.set_page_config(
    page_title="SportStat",
    page_icon="🏆",
    layout="wide"
)


# Custom SportStat Theme
st.markdown("""
<style>

/* Main Background */
.stApp {
    background-color: #0B1120;
    color: #FFFFFF;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
}

/* Main Headings */
h1, h2, h3 {
    color: #FFFFFF !important;
}

/* Metric Cards */
div[data-testid="stMetric"] {
    background-color: #172337;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #263B55;
}

/* Metric Values */
div[data-testid="stMetricValue"] {
    color: #22C55E;
}

/* Buttons */
.stButton > button {
    background-color: #16A34A;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 8px 18px;
}

/* Input Fields */
.stTextInput input,
.stNumberInput input {
    background-color: #172337;
    color: white;
}

/* Dataframes */
div[data-testid="stDataFrame"] {
    border: 1px solid #263B55;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)
# Create Database Tables
create_tables()


# Main Heading
st.title("🏆 SportStat")
st.subheader("Tournament Ranking Manager")

st.write(
    "Manage sports tournaments, track match results "
    "and monitor team rankings in one place."
)

st.divider()


# Sidebar Menu
st.sidebar.title("SportStat Menu")

menu = st.sidebar.selectbox(
    "Choose a section",
    [
        "Dashboard",
        "Teams",
        "Matches",
        "Leaderboard",
        "Statistics"
    ]
)


# DASHBOARD

if menu == "Dashboard":

    teams = get_teams()
    matches = get_matches()

    completed = sum(
        1 for match in matches
        if match[5] == "Completed"
    )

    pending = len(matches) - completed

    st.markdown("""
        <div style="
            background: linear-gradient(120deg, #12352B, #172337);
            padding: 30px;
            border-radius: 15px;
            border-left: 6px solid #22C55E;
            margin-bottom: 25px;
        ">
            <h1 style="color: white; margin-bottom: 8px;">
                🏆 Welcome to SportStat
            </h1>
            <p style="color: #CBD5E1; font-size: 17px;">
                Your complete sports tournament management system.
                Track teams, matches and tournament performance.
            </p>
        </div>
    """, unsafe_allow_html=True)

    st.subheader("📊 Tournament Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("👥 Total Teams", len(teams))
    col2.metric("🏏 Total Matches", len(matches))
    col3.metric("✅ Completed", completed)
    col4.metric("⏳ Pending", pending)

    st.divider()

    st.subheader("🚀 Quick Overview")

    st.write(
        "Use the sidebar to manage your teams, "
        "schedule matches, view leaderboards "
        "and analyse tournament statistics."
    )



# TEAM MANAGEMENT
elif menu == "Teams":

    st.header("Team Management")

    st.subheader("Register a New Team")

    with st.form("team_form"):

        team_name = st.text_input("Enter Team Name")

        sport = st.selectbox(
            "Select Sport",
            ["Cricket", "Football", "Basketball", "Volleyball"]
        )

        submitted = st.form_submit_button("Add Team")

        if submitted:

            team_name = team_name.strip()

            if team_name == "":
                st.error("Please enter a team name!")

            else:

                teams = get_teams()

                duplicate = any(
                    team[1].strip().lower() == team_name.lower()
                    for team in teams
                )

                if duplicate:
                    st.error("Team already exists!")

                else:

                    result = add_team(team_name, sport)

                    if result:
                        st.success("Team added successfully!")

                    else:
                        st.error("Unable to add team. Please try again.")


    st.divider()

    st.subheader("Registered Teams")

    teams = get_teams()

    if teams:

        df = pd.DataFrame(
            teams,
            columns=["ID", "Team Name", "Sport"]
        )

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No teams registered yet.")


# MATCH MANAGEMENT
elif menu == "Matches":

    st.header("Match Management")

    teams = get_teams()

    team_names = [team[1] for team in teams]

    st.subheader("Schedule a New Match")

    if len(team_names) < 2:

        st.warning("Register at least two teams first.")

    else:

        with st.form("match_form"):

            team1 = st.selectbox(
                "Select First Team",
                team_names
            )

            team2 = st.selectbox(
                "Select Second Team",
                team_names,
                index=1
            )

            schedule = st.form_submit_button("Schedule Match")

            if schedule:

                if team1 == team2:

                    st.error("Please select two different teams.")

                else:

                    add_match(team1, team2)

                    st.success("Match scheduled successfully!")

                    st.rerun()


    st.divider()

    st.subheader("Enter Match Results")

    matches = get_matches()

    pending_matches = [
        match for match in matches
        if match[5] == "Scheduled"
    ]

    if pending_matches:

        match_options = {
            match[0]: match[1] + " vs " + match[2]
            for match in pending_matches
        }

        with st.form("result_form"):

            selected_match = st.selectbox(
                "Select Match",
                list(match_options.keys()),
                format_func=lambda x: match_options[x]
            )

            score1 = st.number_input(
                "First Team Score",
                min_value=0,
                step=1
            )

            score2 = st.number_input(
                "Second Team Score",
                min_value=0,
                step=1
            )

            submit_result = st.form_submit_button(
                "Save Match Result"
            )

            if submit_result:

                update_match_result(
                    selected_match,
                    score1,
                    score2
                )

                st.success("Match result saved!")

                st.rerun()

    else:

        st.info("No pending matches available.")


    st.divider()

    st.subheader("All Matches")

    matches = get_matches()

    if matches:

        match_data = []

        for match in matches:

            match_data.append({
                "Match ID": match[0],
                "Team 1": match[1],
                "Team 2": match[2],
                "Score 1": match[3],
                "Score 2": match[4],
                "Status": match[5]
            })

        df = pd.DataFrame(match_data)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No matches scheduled yet.")


# LEADERBOARD
elif menu == "Leaderboard":

    st.header("🏆 Tournament Leaderboard")

    rankings = calculate_rankings()

    if rankings:

        st.subheader("Team Rankings")

        df = pd.DataFrame(rankings)

        df = df[
            [
                "Rank",
                "Team",
                "Played",
                "Won",
                "Lost",
                "Tied",
                "Points"
            ]
        ]

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.success("Rankings updated successfully!")

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Leaderboard",
            data=csv,
            file_name="sportstat_leaderboard.csv",
            mime="text/csv"
        )

    else:

        st.info("No teams registered yet.")


# STATISTICS
elif menu == "Statistics":

    st.header("📊 Tournament Statistics")

    teams = get_teams()

    matches = get_matches()

    rankings = calculate_rankings()

    total_teams = len(teams)

    total_matches = len(matches)

    completed_matches = 0

    pending_matches = 0

    for match in matches:

        if match[5] == "Completed":

            completed_matches += 1

        else:

            pending_matches += 1


    st.subheader("Tournament Overview")

    col1, col2 = st.columns(2)

    col1.metric("Total Teams", total_teams)

    col2.metric("Total Matches", total_matches)

    col3, col4 = st.columns(2)

    col3.metric("Completed Matches", completed_matches)

    col4.metric("Pending Matches", pending_matches)


    st.divider()

    st.subheader("Team Performance")

    if rankings:

        performance_data = []

        for team in rankings:

            performance_data.append({
                "Team": team["Team"],
                "Wins": team["Won"],
                "Losses": team["Lost"],
                "Points": team["Points"]
            })

        df = pd.DataFrame(performance_data)

        st.bar_chart(
            df.set_index("Team")[["Wins", "Losses"]]
        )

        st.subheader("Points Comparison")

        points_df = df.set_index("Team")[["Points"]]

        st.bar_chart(points_df)

        st.subheader("Detailed Statistics")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info("No team statistics available yet.")
