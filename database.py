
import sqlite3

# Connect to database
def get_connection():
    return sqlite3.connect("sportstat.db")


# Create database tables
def create_tables():
    conn = get_connection()
    cursor = conn.cursor()

    # Teams table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS teams (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            team_name TEXT UNIQUE NOT NULL,
            sport TEXT NOT NULL
        )
    """)

    # Matches table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS matches (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            team1 TEXT NOT NULL,
            team2 TEXT NOT NULL,
            score1 INTEGER DEFAULT 0,
            score2 INTEGER DEFAULT 0,
            status TEXT DEFAULT 'Scheduled'
        )
    """)

    conn.commit()
    conn.close()


# Register a team
def add_team(team_name, sport):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute(
            "INSERT INTO teams (team_name, sport) VALUES (?, ?)",
            (team_name, sport)
        )
        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


# Display registered teams
def get_teams():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM teams")
    teams = cursor.fetchall()

    conn.close()
    return teams


# Schedule a match
def add_match(team1, team2):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO matches (team1, team2) VALUES (?, ?)",
        (team1, team2)
    )

    conn.commit()
    conn.close()


# Display matches
def get_matches():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM matches")
    matches = cursor.fetchall()

    conn.close()
    return matches


# Update match results
def update_match_result(match_id, score1, score2):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE matches
        SET score1 = ?, score2 = ?, status = 'Completed'
        WHERE id = ?
    """, (score1, score2, match_id))

    conn.commit()
    conn.close()

def delete_match(match_id):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM matches WHERE id = ?",
        (match_id,)
    )

    conn.commit()
    conn.close()

