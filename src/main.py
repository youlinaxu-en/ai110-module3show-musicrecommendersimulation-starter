"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

try:
    from .recommender import load_songs, recommend_songs
except ImportError:
    from recommender import load_songs, recommend_songs


def main() -> None:
    songs = load_songs("data/songs.csv")

    # Taste profiles: target values for each Song feature (Step 1).
    user_profiles = {
        "High-Energy Pop": {
            "favorite_genre": "pop",
            "favorite_mood": "happy",
            "target_energy": 0.90,
            "target_tempo_bpm": 125,
            "target_valence": 0.88,
            "target_danceability": 0.86,
            "target_acousticness": 0.15,
        },
        "Chill Lofi": {
            "favorite_genre": "lofi",
            "favorite_mood": "calm",
            "target_energy": 0.35,
            "target_tempo_bpm": 82,
            "target_valence": 0.50,
            "target_danceability": 0.45,
            "target_acousticness": 0.75,
        },
        "Deep Intense Rock": {
            "favorite_genre": "rock",
            "favorite_mood": "intense",
            "target_energy": 0.92,
            "target_tempo_bpm": 145,
            "target_valence": 0.40,
            "target_danceability": 0.48,
            "target_acousticness": 0.10,
        },
        # Edge cases: these profiles intentionally combine unusual or conflicting
        # preferences to test whether scoring produces surprising recommendations.
        "Sad High-Energy Dance": {
            "favorite_genre": "dance",
            "favorite_mood": "sad",
            "target_energy": 0.90,
            "target_tempo_bpm": 132,
            "target_valence": 0.20,
            "target_danceability": 0.92,
            "target_acousticness": 0.10,
        },
        "Acoustic Metal Ballad": {
            "favorite_genre": "metal",
            "favorite_mood": "calm",
            "target_energy": 0.25,
            "target_tempo_bpm": 70,
            "target_valence": 0.35,
            "target_danceability": 0.20,
            "target_acousticness": 0.95,
        },
        "Happy Slow Ambient": {
            "favorite_genre": "ambient",
            "favorite_mood": "happy",
            "target_energy": 0.15,
            "target_tempo_bpm": 55,
            "target_valence": 0.95,
            "target_danceability": 0.15,
            "target_acousticness": 0.85,
        },
        "Impossible Maximalist": {
            "favorite_genre": "classical",
            "favorite_mood": "angry",
            "target_energy": 1.00,
            "target_tempo_bpm": 220,
            "target_valence": 1.00,
            "target_danceability": 1.00,
            "target_acousticness": 1.00,
        },
    }

    for profile_name, user_prefs in user_profiles.items():
        recommendations = recommend_songs(user_prefs, songs, k=5)

        print(f"\nTop Recommendations: {profile_name}")
        print("=" * (21 + len(profile_name)))

        for index, rec in enumerate(recommendations, start=1):
            song, score, explanation = rec

            print(f"\n{index}. {song['title']} by {song['artist']}")
            print(f"   Score: {score:.2f}")
            print(f"   Reasons: {explanation}")


if __name__ == "__main__":
    main()
