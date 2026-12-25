# Radar — nguồn tin (lượt crawl 2026-12-26)

| Nguồn | Trạng thái | Mục trong feed | Tin mới lưu | Không lưu vì chạm trần | Ứng viên tốt | Bỏ vì ngoài kỹ thuật | Trần |
|---|:--:|--:|--:|--:|--:|--:|--:|
| huggingface.co/api/daily_papers?limit=100 | ✅ | 61 | 23 | 0 | 22 | 0 | 40 |
| huggingface.co/api/models?sort=trendingScore&direction=-1&limit=40 | ✅ | 29 | 3 | 0 | 3 | 0 | 10 |
| api.github.com/search/repositories?q=created:%3E{since7}+stars:%3E300&sort=stars&order=desc&per_page=30 | ✅ | 23 | 6 | 0 | 6 | 0 | 15 |
| api.github.com/search/repositories?q=created:%3E{since2}+stars:%3E100&sort=stars&order=desc&per_page=30 | ✅ | 25 | 8 | 0 | 10 | 0 | 15 |
| openai.com/news/rss.xml | ✅ | 1492 | 0 | 0 | 0 | 0 | 50 |
| deepmind.google/blog/rss.xml | ⚠️ rỗng | 0 | 0 | 0 | 0 | 0 | 50 |
| research.google/blog/rss/ | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| microsoft.com/en-us/research/feed/ | ✅ | 10 | 0 | 0 | 0 | 0 | 50 |
| simonwillison.net/atom/entries/ | ✅ | 15 | 0 | 0 | 0 | 0 | 50 |
| interconnects.ai/feed | ✅ | 20 | 0 | 0 | 0 | 0 | 50 |
| latent.space/feed | ✅ | 20 | 0 | 0 | 0 | 0 | 50 |
| importai.substack.com/feed | ⚠️ lỗi | 0 | 0 | 0 | 0 | 0 | – |
| quantamagazine.org/feed/ | ✅ | 5 | 0 | 0 | 0 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/all.xml | ✅ | 18 | 3 | 0 | 1 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/python.xml | ✅ | 18 | 2 | 0 | 2 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/rust.xml | ✅ | 15 | 5 | 0 | 5 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/typescript.xml | ✅ | 19 | 4 | 0 | 4 | 0 | 50 |
| hnrss.org/show?points=50&count=50 | ⚠️ lỗi | 0 | 0 | 0 | 0 | 0 | – |
| hnrss.org/frontpage?points=100&count=50 | ⚠️ lỗi | 0 | 0 | 0 | 0 | 0 | – |
| rss.arxiv.org/rss/cs.AI | ✅ | 401 | 10 | 352 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.LG | ✅ | 365 | 10 | 304 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.CL | ✅ | 208 | 10 | 169 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.CV | ✅ | 301 | 10 | 263 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.SE | ✅ | 31 | 10 | 16 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.RO | ✅ | 134 | 15 | 109 | 0 | 0 | 15 |
| huggingface.co/blog/feed.xml | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| developer.nvidia.com/blog/feed/ | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| spectrum.ieee.org/feeds/topic/robotics.rss | ✅ | 30 | 1 | 0 | 0 | 0 | 50 |
| therobotreport.com/feed/ | ⚠️ lỗi | 0 | 0 | 0 | 0 | 0 | – |
| blogs.nvidia.com/blog/category/robotics/feed/ | ✅ | 18 | 0 | 0 | 0 | 0 | 50 |
| aiaffairs.com/feed/ | ✅ | 20 | 3 | 0 | 1 | 5 | 10 |
| digestai.news/rss.xml | ✅ | 60 | 16 | 24 | 7 | 12 | 15 |
| ai.info/rss/daily.xml | ✅ | 30 | 0 | 0 | 0 | 0 | 50 |
| theneuron.ai/feed/ | ✅ | 10 | 0 | 0 | 0 | 0 | 50 |
| blog.google/rss | ✅ | 20 | 4 | 0 | 1 | 0 | 5 |

> Trong mỗi nguồn, tin được xếp theo điểm chất lượng rồi mới cắt trần (`radar/score.py`). 'Ứng viên tốt' = tin chưa thấy đạt điểm ≥ 4.

## Bot tự chỉnh (14 ngày gần nhất)

| Nguồn có trần riêng | Tin tốt/ngày | Trần gốc | Trần đang dùng |
|---|--:|--:|--:|
| huggingface.co/api/daily_papers?limit=100 | 21.0 | 40 | 40 |
| huggingface.co/api/models?sort=trendingScore&direction=-1&limit=40 | 4.0 | 10 | 10 |
| api.github.com/search/repositories?q=created:%3E{since7}+stars:%3E300&sort=stars&order=desc&per_page=30 | 12.5 | 15 | 15 |
| api.github.com/search/repositories?q=created:%3E{since2}+stars:%3E100&sort=stars&order=desc&per_page=30 | 10.5 | 15 | 15 |
| rss.arxiv.org/rss/cs.AI | 0.0 | 10 | 10 |
| rss.arxiv.org/rss/cs.LG | 0.0 | 10 | 10 |
| rss.arxiv.org/rss/cs.CL | 0.0 | 10 | 10 |
| rss.arxiv.org/rss/cs.CV | 0.0 | 10 | 10 |
| rss.arxiv.org/rss/cs.SE | 0.0 | 10 | 10 |
| rss.arxiv.org/rss/cs.RO | 0.0 | 15 | 15 |
| aiaffairs.com/feed/ | 1.5 | 10 | 10 |
| digestai.news/rss.xml | 8.0 | 15 | 15 |
| blog.google/rss | 1.0 | 5 | 5 |

**Nguồn bot tự thêm** (`_meta/radar_feeds.txt`):

- blog.google/rss

**Trang hay cho tin tốt mà chưa theo dõi trực tiếp:**

- anthropic.com — 3 tin tốt / 3 ngày
