# Radar — nguồn tin (lượt crawl 2026-12-25)

| Nguồn | Trạng thái | Mục trong feed | Tin mới lưu | Không lưu vì chạm trần | Ứng viên tốt | Bỏ vì ngoài kỹ thuật | Trần |
|---|:--:|--:|--:|--:|--:|--:|--:|
| huggingface.co/api/daily_papers?limit=100 | ✅ | 57 | 20 | 0 | 20 | 0 | 40 |
| huggingface.co/api/models?sort=trendingScore&direction=-1&limit=40 | ✅ | 29 | 5 | 0 | 5 | 0 | 10 |
| api.github.com/search/repositories?q=created:%3E{since7}+stars:%3E300&sort=stars&order=desc&per_page=30 | ✅ | 24 | 15 | 4 | 19 | 0 | 15 |
| api.github.com/search/repositories?q=created:%3E{since2}+stars:%3E100&sort=stars&order=desc&per_page=30 | ✅ | 13 | 9 | 0 | 11 | 0 | 15 |
| openai.com/news/rss.xml | ✅ | 1492 | 0 | 0 | 0 | 0 | 50 |
| deepmind.google/blog/rss.xml | ⚠️ rỗng | 0 | 0 | 0 | 0 | 0 | 50 |
| research.google/blog/rss/ | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| microsoft.com/en-us/research/feed/ | ✅ | 10 | 0 | 0 | 0 | 0 | 50 |
| simonwillison.net/atom/entries/ | ✅ | 15 | 0 | 0 | 0 | 0 | 50 |
| interconnects.ai/feed | ✅ | 20 | 0 | 0 | 0 | 0 | 50 |
| latent.space/feed | ✅ | 20 | 0 | 0 | 0 | 0 | 50 |
| importai.substack.com/feed | ⚠️ lỗi | 0 | 0 | 0 | 0 | 0 | – |
| quantamagazine.org/feed/ | ✅ | 5 | 0 | 0 | 0 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/all.xml | ✅ | 20 | 0 | 0 | 0 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/python.xml | ✅ | 19 | 0 | 0 | 0 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/rust.xml | ✅ | 17 | 0 | 0 | 0 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/typescript.xml | ✅ | 21 | 0 | 0 | 0 | 0 | 50 |
| hnrss.org/show?points=50&count=50 | ✅ | 50 | 6 | 0 | 7 | 0 | 50 |
| hnrss.org/frontpage?points=100&count=50 | ✅ | 23 | 1 | 0 | 0 | 1 | 50 |
| rss.arxiv.org/rss/cs.AI | ✅ (qua export.arxiv.org) | 453 | 10 | 398 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.LG | ✅ | 429 | 10 | 359 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.CL | ⚠️ rỗng | 0 | 0 | 0 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.CV | ⚠️ rỗng | 0 | 0 | 0 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.SE | ⚠️ rỗng | 0 | 0 | 0 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.RO | ⚠️ rỗng | 0 | 0 | 0 | 0 | 0 | 15 |
| huggingface.co/blog/feed.xml | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| developer.nvidia.com/blog/feed/ | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| spectrum.ieee.org/feeds/topic/robotics.rss | ✅ | 30 | 0 | 0 | 0 | 0 | 50 |
| therobotreport.com/feed/ | ⚠️ lỗi | 0 | 0 | 0 | 0 | 0 | – |
| blogs.nvidia.com/blog/category/robotics/feed/ | ✅ | 18 | 0 | 0 | 0 | 0 | 50 |
| aiaffairs.com/feed/ | ✅ | 20 | 6 | 0 | 2 | 4 | 10 |
| digestai.news/rss.xml | ✅ | 60 | 20 | 9 | 9 | 9 | 15 |
| ai.info/rss/daily.xml | ✅ | 30 | 0 | 0 | 0 | 0 | 50 |
| theneuron.ai/feed/ | ✅ | 10 | 0 | 0 | 0 | 0 | 50 |

> Trong mỗi nguồn, tin được xếp theo điểm chất lượng rồi mới cắt trần (`radar/score.py`). 'Ứng viên tốt' = tin chưa thấy đạt điểm ≥ 4.

## Bot tự chỉnh (14 ngày gần nhất)

| Nguồn có trần riêng | Tin tốt/ngày | Trần gốc | Trần đang dùng |
|---|--:|--:|--:|
| huggingface.co/api/daily_papers?limit=100 | 20.0 | 40 | 40 |
| huggingface.co/api/models?sort=trendingScore&direction=-1&limit=40 | 5.0 | 10 | 10 |
| api.github.com/search/repositories?q=created:%3E{since7}+stars:%3E300&sort=stars&order=desc&per_page=30 | 19.0 | 15 | 15 |
| api.github.com/search/repositories?q=created:%3E{since2}+stars:%3E100&sort=stars&order=desc&per_page=30 | 11.0 | 15 | 15 |
| rss.arxiv.org/rss/cs.AI | 0.0 | 10 | 10 |
| rss.arxiv.org/rss/cs.LG | 0.0 | 10 | 10 |
| rss.arxiv.org/rss/cs.CL | chưa đủ dữ liệu | 10 | 10 |
| rss.arxiv.org/rss/cs.CV | chưa đủ dữ liệu | 10 | 10 |
| rss.arxiv.org/rss/cs.SE | chưa đủ dữ liệu | 10 | 10 |
| rss.arxiv.org/rss/cs.RO | chưa đủ dữ liệu | 15 | 15 |
| aiaffairs.com/feed/ | 2.0 | 10 | 10 |
| digestai.news/rss.xml | 9.0 | 15 | 15 |

**Nguồn bot tự thêm** (`_meta/radar_feeds.txt`):

- blog.google/rss

**Vừa thêm:** blog.google/rss

**Trang hay cho tin tốt mà chưa theo dõi trực tiếp:**

- anthropic.com — 3 tin tốt / 3 ngày
- blog.google — 3 tin tốt / 3 ngày
