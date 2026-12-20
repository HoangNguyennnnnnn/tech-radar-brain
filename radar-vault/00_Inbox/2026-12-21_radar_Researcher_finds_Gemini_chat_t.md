---
type: rss-capture
created: 2026-12-21
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/researcher-finds-gemini-chat-titles-exposed-via-punctual-feed?utm_source=rss
published: "Sun, 20 Dec 2026 19:52:05 GMT"
---

# Researcher finds Gemini chat titles exposed via Punctual feed

> Nguồn: https://digestai.news/story/researcher-finds-gemini-chat-titles-exposed-via-punctual-feed?utm_source=rss · 📅 Sun, 20 Dec 2026 19:52:05 GMT

Researcher accessed other users' Gemini chat titles via a Punctual service vulnerability. 
The bug allowed signed-out users to subscribe to public chat update feeds. 
Google marked the issue fixed on November 19 after 70 days. 
Security researcher Paul discovered a vulnerability in Google's Gemini chat interface that allowed unauthorized access to user chat titles. By exploiting a flaw in Google's Punctual service, which handles real-time updates, Paul was able to subscribe to a feed of chat title changes without authentication. The bug stemmed from Gemini marking per-user notification objects as public, meaning the user ID in the event path did not restrict access. Paul demonstrated that he could receive title updates for other users' chats while signed out, using only four HTTP requests. Although the feed did not contain full prompts or responses, the auto-generated titles revealed sensitive details about users' queries, such as travel plans or salary inquiries. Google accepted the report and marked the issue as fixed on November 19. Paul confirmed the fix on November 28 by observing that no conversation events were sent to his signed-out browser, though he noted the fix lacked a clear regression test for owner-only visibility. Google's Vulnerability Reward Program confirmed the reward for the disclosure. 
Sources: paul.koeck.dev
