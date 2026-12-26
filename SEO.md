# Growth playbook

Target: **United States**, English. Chosen by the owner on 26 Dec 2026.
YouTube has no country switch, and its help page says location settings do not steer recommendations. We aim with language, examples, units and topics.
Nothing here guarantees a viral video. It raises the odds and learns from each result.

## What YouTube says (official help pages, read 26 Dec 2026)
- Ranking uses average view duration, average % viewed, and whether people watch or ignore a video. For short videos the percentage matters most. [1][2]
- Upload time is not known to affect long-term performance. Keep 00:00 WIB (noon in New York in winter). [2]
- Tags play a minimal role. Titles must match the content. Avoid clickbait, ALL CAPS and "!!!!!". [2][3]
- Three hashtags show by the title. Unrelated or excessive hashtags can get a video removed. [4]
- One weak video does not penalise a channel, but often sharing videos that do not resonate can. Quality beats quantity. [5][6]

[1] support.google.com/youtube/answer/11914225 [2] /141805 [3] /146402 [4] /6390658 [5] /16559651 [6] /16533387

## What works in our niche (YouTube data, 26 Dec 2026)
Channels a few months old, with few videos, that reached millions of views:

| Video | Views | Channel subscribers |
|---|---|---|
| Can The Smartest Man Alive Survive The Titanic? | 20.1M | 36,500 (4 videos) |
| What If You Dug a 60-Foot Pool in Your Backyard? | 17.9M | 152,000 |
| What If a Cow Ate Bullets? | 5.1M | 4,110 (5 videos) |
| What If Every Country Had to Delete Its Empty Land? | 4.6M | 22,500 |
| What If Your Phone Never Stopped Getting Thinner? | 2.6M | 2,150 |

Pattern: "you" in an ordinary place, one absurd change, then it escalates step by step. Learn the pattern; never copy a title, script or drawing.
These are winners picked from search, so they show what is possible, not what is typical.

## 1. Pick the topic
Take 3 candidates. For each, search YouTube through the raw API (`/youtube/v3/search`, regionCode US, relevanceLanguage en, videoDuration short, order viewCount, last 90 days), then `/videos` and `/channels` for statistics. At most 3 searches a run.
Score each 0-2 and take the highest total:
- **Demand**: similar Shorts passed 500K views on channels under 50K subscribers.
- **Room**: no near-identical video in the last 30 days.
- **Everyday**: starts in a place an American knows (backyard, kitchen, school, car, bathtub).
- **Escalation**: at least 4 steps, each worse than the last.
- **Provable**: every factual claim has two sources.
A topic with 0 for Provable is out.

Pillars: everyday, body, earth, space, animals, history. Never the same pillar twice in a row.

## 2. Hook and retention
- The first sentence says what is happening to "you", 12 words or fewer, spoken within 3 seconds. The picture alone must make sense without sound.
- Something new on screen every 3 seconds or less. Raise the stakes in every scene. Put the best surprise around 60-70%, not at the end.
- 22-38 seconds. Cut any sentence the picture already tells.
- The last words run into the first. Never "subscribe", "like" or "thanks for watching" in the narration.
- One small detail worth arguing about or replaying, so comments and replays come naturally.

## 3. American audience
- Miles, feet, pounds and Fahrenheit in narration and on screen. American spelling. Everyday US comparisons (football field, school bus, New York to Los Angeles).
- No jokes that need knowledge of another country. Tie into US seasons when it fits (summer heat, snow days, Halloween, Thanksgiving, back to school).

## 4. Title, description, hashtags
- Title: 50 characters or fewer when possible, 60 at most. Search words in the first 40. A question or clear stake that the video really answers. One emoji at most.
- Description: line 1 repeats the topic in natural words and adds one fact. Line 2 is a question viewers can answer. State any big assumption. Then exactly three hashtags: #shorts, #whatif and one topic tag.
- Write 5 titles, pick one, and save the runner-up as `alt` in `seo.json`.
- Save `episodes/NNN/seo.json`: {title, alt, keyword, description, pillar, hook, demand:[{title, views, subs}]}.
  hook is one of: consequence, question, number, contradiction.
- `python3 studio/seo.py episodes/NNN-name` must print OK before scheduling.

## 5. Learn from results
Raw GET to `https://youtubeanalytics.googleapis.com/v2/reports` with ids `channel==MINE`, startDate 2026-12-28, endDate today:
- by video: metrics `views,engagedViews,averageViewDuration,averageViewPercentage,likes,shares,comments,subscribersGained`, dimensions `video`
- by country: metrics `views,averageViewPercentage`, dimensions `country`, sort `-views`
- by source: metrics `views,engagedViews`, dimensions `insightTrafficSourceType`
Data is 1-3 days late. `stay` = engagedViews / views: a stand-in for "viewed vs swiped away", which only YouTube Studio shows.

Compare with this channel's own median, never with invented targets.
- Judge a video only after 3 days and 300 views. Below that, write "not enough data".
- First 10 episodes: rotate pillars and hooks, draw no big conclusions.
- After that: 7 of 10 from the pillars and hooks with the best stay and % viewed, 3 of 10 experiments. Change one thing at a time.
- Low stay: the first 2 seconds failed. High stay but low % viewed: the middle drags. Both high but few views: wait, then try a bigger topic.
- US share low after 10 episodes: check language, units and examples first.
- Never delete and re-upload a public video for low views.
Write each lesson as one dated line in "Lessons", with the numbers behind it.

## Lessons
- 2026-12-26: Before the machine, Shorts feed views were 138 with 12 engaged, and all measured views by country came from Indonesia. No Short made by the machine is live yet.
