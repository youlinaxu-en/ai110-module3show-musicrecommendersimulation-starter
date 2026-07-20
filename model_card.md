# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name

MusicFinder

MusicFinder is a simple name because the system helps find songs that match a user's music taste.

---

## 2. Intended Use

MusicFinder is designed to recommend songs from a small song catalog.

It is for classroom exploration, not for real users.

It assumes the user can describe their taste with genre, mood, energy, tempo, valence, danceability, and acousticness.

It generates a ranked list of songs that seem closest to those preferences.

---

## 3. How the Model Works

The system gives each song a score.

It checks whether the song genre matches the user's favorite genre.

It checks whether the song mood matches the user's favorite mood.

It also checks how close the song is to the user's target energy, tempo, valence, danceability, and acousticness.

Songs with higher scores are recommended first.

I changed the starter logic by testing several user profiles instead of only one.

---

## 4. Data

The dataset has 17 songs.

Each song has a title, artist, genre, mood, energy, tempo, valence, danceability, and acousticness.

The dataset includes genres like pop, lofi, rock, ambient, jazz, synthwave, hip-hop, folk, R&B, latin, metal, classical, and reggae.

The dataset is small, so many genres only have one song.

It is missing many real music styles, artists, listener histories, and user feedback.

---

## 5. Strengths

The system works best when a user profile is clear and realistic.

For example, High-Energy Pop gives upbeat songs.

Chill Lofi gives softer and lower-energy songs.

Deep Intense Rock gives stronger and more intense songs.

The scoring captures simple patterns like fast vs. slow, acoustic vs. electronic, and happy vs. intense.

---

## 6. Limitations and Bias

One weakness I discovered is that the scoring logic can create filter bubbles around the limited genres in the dataset.

Because the catalog only has 17 songs and some genres have just one example, users who prefer underrepresented genres may keep seeing songs that are only numerically similar instead of truly matching their taste.

The energy gap calculation also treats high-energy and low-energy preferences as a simple distance.

A user with conflicting preferences, such as sad mood but very high energy, may get recommendations that match energy while missing the emotional intent.

This means the system may work better for users with common or consistent profiles than for users with unusual combinations of mood, genre, and audio features.

---

## 7. Evaluation

I tested High-Energy Pop, Chill Lofi, Deep Intense Rock, Sad High-Energy Dance, Acoustic Metal Ballad, Happy Slow Ambient, and Impossible Maximalist.

I looked at the top recommendations for each profile.

I checked whether the results matched the requested genre, mood, and audio features.

I compared pairs of profiles to see what changed when the preferences changed.

High-Energy Pop picked brighter and faster songs than Chill Lofi.

Chill Lofi shifted toward softer, slower, more acoustic songs.

Deep Intense Rock picked louder and more intense songs than Happy Slow Ambient.

Sad High-Energy Dance surprised me because it picked energetic songs before the clearly sad song.

This showed that energy and danceability can outweigh mood.

Acoustic Metal Ballad also surprised me because the dataset did not really contain a calm acoustic metal song.

That profile mostly found songs that matched the low energy and acoustic targets instead.

---

## 8. Future Work

I would add more songs for each genre.

I would let users say which genres or moods they dislike.

I would improve the explanations so users can see why each song was recommended.

I would add a diversity rule so the top results are not too similar.

I would make the scoring weights easier to adjust.

---

## 9. Personal Reflection

I learned that recommender systems can feel smart even when the algorithm is simple.

My biggest learning moment was seeing how one scoring rule can create unexpected results.

I expected mood to matter more, but energy and danceability sometimes changed the ranking more.

AI tools helped me think of edge-case profiles and describe the results clearly.

I still had to double-check the actual code output because my first guess was not always correct.

If I extended this project, I would add more data and test more unusual listener profiles.
