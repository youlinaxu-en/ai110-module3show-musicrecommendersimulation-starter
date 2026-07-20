# 🎵 Music Recommender Simulation

## Project Summary

In this project you will build and explain a small music recommender system.

Your goal is to:

- Represent songs and a user "taste profile" as data
- Design a scoring rule that turns that data into recommendations
- Evaluate what your system gets right and wrong
- Reflect on how this mirrors real world AI recommenders

Replace this paragraph with your own summary of what your version does.

---

## How The System Works

Real-world recommendation systems try to predict what a user will like by comparing information about the user with information about the available items. Some systems use behavior from many users, such as listens, skips, likes, and playlist adds. My simulation is simpler: it will prioritize content-based matching, so songs score higher when their genre, mood, energy, and acoustic style are close to the user's stated preferences.

Each `Song` uses these features:

- `id`
- `title`
- `artist`
- `genre`
- `mood`
- `energy`
- `tempo_bpm`
- `valence`
- `danceability`
- `acousticness`

The object-based `UserProfile` uses these features:

- `favorite_genre`
- `favorite_mood`
- `target_energy`
- `likes_acoustic`

The dictionary-based taste profile used by the simulation is:

```python
user_prefs = {
    "favorite_genre": "pop",
    "favorite_mood": "happy",
    "target_energy": 0.80,
    "target_tempo_bpm": 120,
    "target_valence": 0.85,
    "target_danceability": 0.80,
    "target_acousticness": 0.20,
}
```

I chose this profile because it describes a listener who likes upbeat pop music with a happy mood, high valence, strong danceability, and low acousticness. It should score a song like "Sunrise City" highly, while separating it from very intense rock songs and very chill lofi songs.

AI critique prompt:

```text
I am building a content-based music recommender. My proposed user taste profile is:

{
    "favorite_genre": "pop",
    "favorite_mood": "happy",
    "target_energy": 0.80,
    "target_tempo_bpm": 120,
    "target_valence": 0.85,
    "target_danceability": 0.80,
    "target_acousticness": 0.20
}

Will these preferences allow my recommender to differentiate between an intense rock song and a chill lofi song? Is this profile specific enough to create useful recommendations, or is it too narrow because it focuses too strongly on one genre and mood?
```

This profile should differentiate between intense rock and chill lofi because it uses several numerical features, not just genre. Intense rock may match the higher energy but will usually be too fast, less happy, and less close to the target genre. Chill lofi may match a calmer listening style but will usually be too low-energy, too slow, and too acoustic. The main limitation is that the profile is fairly narrow, so the recommender may over-favor pop and miss nearby styles unless numerical similarity is weighted strongly enough.

Algorithm recipe:

The recommender will give each song a score based on a mix of exact category matches and numerical similarity. Genre should matter the most because it is a strong signal for the overall style of the song. Mood should also matter, but slightly less, because two songs can share a mood while sounding very different. Numerical features should reward closeness to the user's target values instead of simply rewarding higher values.

Scoring Logic Design prompt:

```text
I am designing scoring logic for a content-based music recommender and I attached songs.csv. Each song has genre, mood, energy, tempo_bpm, valence, danceability, and acousticness. My user profile has favorite_genre, favorite_mood, target_energy, target_tempo_bpm, target_valence, target_danceability, and target_acousticness.

What point-weighting strategy should I use to balance exact matches and numerical similarity? For example, should a mood match count as much as a genre match, or should genre be worth more? I want the system to clearly distinguish between intense rock and chill lofi while still allowing songs from nearby styles to score well if their numerical features are close to the user's targets.
```

Final scoring rule:

- Add `2.0` points if the song's `genre` matches `favorite_genre`.
- Add `1.0` point if the song's `mood` matches `favorite_mood`.
- Add up to `1.0` point for `energy` similarity using `1 - abs(song_energy - target_energy)`.
- Add up to `0.75` points for `tempo_bpm` similarity, with closer tempos scoring higher.
- Add up to `0.75` points for `valence` similarity using closeness to `target_valence`.
- Add up to `0.75` points for `danceability` similarity using closeness to `target_danceability`.
- Add up to `0.75` points for `acousticness` similarity using closeness to `target_acousticness`.

After scoring every song, the recommender will sort songs from highest score to lowest score and return the top results. This means a perfect genre match helps a lot, but a song can still rank well if several numerical features are close to the user's taste profile.

The `Recommender` will score each song by checking whether its genre and mood match the user's favorites, whether its energy is close to the user's target energy, and whether its acousticness fits the user's acoustic preference. After each song has a score, the system will rank the songs from highest score to lowest score and recommend the top results.

Input
user_prefs dictionary
favorite_genre, favorite_mood, target_energy, target_tempo_bpm,
target_valence, target_danceability, target_acousticness

        ↓

Load Songs
read data/songs.csv
turn each row into a song dictionary

        ↓

Process: Scoring Loop
for each song in songs:
    start score at 0
    add points for genre match
    add points for mood match
    add similarity points for energy
    add similarity points for tempo
    add similarity points for valence
    add similarity points for danceability
    add similarity points for acousticness
    save song + score + explanation

        ↓

Output: Ranking
sort scored songs from highest score to lowest score
take the top k songs
return top recommendations
---

## Getting Started

### Setup

1. Create a virtual environment (optional but recommended):

   ```bash
   python -m venv .venv
   source .venv/bin/activate      # Mac or Linux
   .venv\Scripts\activate         # Windows

2. Install dependencies

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m src.main
```

### Running Tests

Run the starter tests with:

```bash
pytest
```

You can add more tests in `tests/test_recommender.py`.

---

## Sample Recommendation Output

Loaded songs: 17

Top Recommendations: High-Energy Pop
====================================

1. Sunrise City by Neon Echo
   Score: 6.76
   Reasons: genre match (+2.0); mood match (+1.0); energy similarity (+0.92); tempo_bpm similarity (+0.70); valence similarity (+0.72); danceability similarity (+0.70); acousticness similarity (+0.73)

2. Gym Hero by Max Pulse
   Score: 5.74
   Reasons: genre match (+2.0); energy similarity (+0.97); tempo_bpm similarity (+0.70); valence similarity (+0.67); danceability similarity (+0.73); acousticness similarity (+0.68)

3. Rooftop Lights by Indigo Parade
   Score: 4.62
   Reasons: mood match (+1.0); energy similarity (+0.86); tempo_bpm similarity (+0.74); valence similarity (+0.70); danceability similarity (+0.72); acousticness similarity (+0.60)

4. Carnival Sky by Solar Marimba
   Score: 3.75
   Reasons: energy similarity (+0.89); tempo_bpm similarity (+0.73); valence similarity (+0.75); danceability similarity (+0.74); acousticness similarity (+0.64)

5. Redline Anthem by Bassline Kings
   Score: 3.55
   Reasons: energy similarity (+0.98); tempo_bpm similarity (+0.53); valence similarity (+0.63); danceability similarity (+0.71); acousticness similarity (+0.70)

---

## Experiments You Tried

I tested several different user profiles.

The High-Energy Pop profile recommended bright and fast songs like "Sunrise City" and "Gym Hero."

The Chill Lofi profile shifted toward slower and more acoustic songs like "Focus Flow," "Midnight Coding," and "Library Rain."

The Deep Intense Rock profile preferred high-energy songs with a stronger mood, such as "Storm Runner."

I also tested edge-case profiles like Sad High-Energy Dance and Acoustic Metal Ballad.

Those profiles showed that the system can be tricked by conflicting preferences.

For example, Sad High-Energy Dance wanted a sad mood, but it still recommended energetic songs first because energy and danceability added many points.

I also experimented with the scoring weights.

Lowering genre and mood weights made numeric features matter more.

This allowed nearby songs from other genres to rank higher, but it also made exact genre matches less important.

Adding tempo, valence, danceability, and acousticness made the recommendations feel more specific than using only genre, mood, and energy.

---

## Limitations and Risks

This recommender only works on a tiny catalog of 17 songs.

It does not understand lyrics, language, artist history, or real listener behavior.

It may over-favor songs that match numeric features even when the genre or mood feels wrong.

It may also be unfair to users who like genres that only appear once in the dataset.

Those users may get "close enough" songs instead of true matches.

The system could also create filter bubbles because it keeps rewarding songs that are similar to the user's stated profile.

---

## Reflection

Read and complete `model_card.md`:

[**Model Card**](model_card.md)

I learned that recommenders turn data into predictions by turning user preferences and song features into a score. Even a simple scoring rule can create recommendations that feel personal. I also learned that small changes in weights can change the results a lot. If genre is weighted too strongly, the system may ignore interesting songs from nearby genres. If numeric features are weighted too strongly, the system may ignore the user's emotional goal.

I also learned that bias can show up in simple systems. A small dataset can make some genres or moods easier to recommend than others. A user with unusual taste may get weaker results because the catalog does not represent them well. AI tools helped me think of edge cases, but I had to double-check the actual output to see what the recommender really did.

