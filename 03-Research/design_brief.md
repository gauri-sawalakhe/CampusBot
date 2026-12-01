# CampusBot design brief

## Name and tagline options

1. **CampusBot** — Your Campus. Your Answers. Anytime.
2. **UniGuide** — Find your way through college life.
3. **Campus Compass** — The right campus information, from the right source.

## Palette

| Mode | Role | HEX |
|---|---|---|
| Light | Background | `#F5F8FE` |
| Light | Surface | `#FFFFFF` |
| Light | Primary | `#2563EB` |
| Light | Text | `#172554` |
| Light | Muted | `#64748B` |
| Dark | Background | `#0B1220` |
| Dark | Surface | `#18263D` |
| Dark | Primary | `#60A5FA` |
| Dark | Text | `#F1F5F9` |
| Dark | Muted | `#A9B9CE` |

## Typography

- Headings: system sans-serif (Inter where installed).
- Body: system sans-serif for broad platform and language coverage.

## Tone

Warm, concise, practical, and honest about uncertainty. Never imply that an answer is official unless it came from an approved source. Avoid guessing fees, dates, eligibility, or campus policy.

## Welcome message

“Welcome to CampusBot 👋 Ask about campus life. I’ll search the available college FAQ sources and show where an answer came from.”

## Example replies

1. “I found this in the **Library** FAQ: [source answer].”
2. “I couldn’t find a sufficiently relevant answer in the available FAQ sources. Please check with the college office.”
3. “Hello! I can help search the college FAQ sources available to this session.”
4. “I’m CampusBot, a college FAQ assistant. I can search verified FAQ entries for you.”
5. “This CSV needs `question` and `answer` columns before it can be loaded.”

## Mascot

A simple, friendly graduation-cap character with a subtle speech-bubble silhouette. Keep it decorative, high-contrast, and non-distracting; it must not suggest human expertise or official authority.

## Layout

- **Welcome screen:** compact brand header, brief grounding statement, topic shortcuts, then a clearly visible chat input. If no FAQ data is loaded, show a prominent upload instruction rather than sample answers.
- **Chat screen:** student and assistant bubbles with visible source/category, retrieval-match evidence, copy and feedback actions, and a regenerate control. Keep the sidebar for language, theme, navigation, and new-chat controls. On narrow screens, stack controls and cards vertically.
