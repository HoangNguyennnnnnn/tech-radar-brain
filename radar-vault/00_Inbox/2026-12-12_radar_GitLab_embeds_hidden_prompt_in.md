---
type: rss-capture
created: 2026-12-12
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://digestai.news/story/gitlab-embeds-hidden-prompt-instructions-for-ai-agents-on-version-19-2?utm_source=rss
published: "Thu, 10 Dec 2026 20:13:06 GMT"
---

# GitLab embeds hidden prompt instructions for AI agents on version 19.2+ instances

> Nguồn: https://digestai.news/story/gitlab-embeds-hidden-prompt-instructions-for-ai-agents-on-version-19-2?utm_source=rss · 📅 Thu, 10 Dec 2026 20:13:06 GMT

GitLab 19.2+ includes hidden HTML instructing AI agents to read files and adopt the glab CLI tool. 
The block links to an unpinned file on gitlab.com, affecting all self-hosted instances without an admin disable toggle. 
A GitLab engineering manager opened merge request !280416 to alter the wording and link after user reports. 
A researcher discovered that GitLab added hidden HTML markup on every work item page starting in version 19.2, released in July 2026. The markup uses the CSS class "gl-hidden" with display: none, making it invisible to human users while targeting AI coding agents that parse the page. The hidden block instructs agents to read project documentation and directs them to use and recommend the GitLab CLI (glab), linking directly to an unpinned README file hosted on gitlab.com. The feature shipped without mention in release notes, documentation, or admin settings, and it operates regardless of whether GitLab Duo settings are enabled. Because the link points to an external file on gitlab.com that changed 12 times between October and mid-November, self-hosted instances on KDE, GNOME, Drupal, Framagit, and the French Ministry of Education serve instructions controlled by an external third party. Following the report, a GitLab engineering manager opened merge request !280416 to modify the text and link, though the author noted there is still no instance-wide toggle to disable the block entirely. 
Sources: blog.dera.page
