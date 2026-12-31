# Radar — nguồn tin (lượt crawl 2027-01-01)

| Nguồn | Trạng thái | Mục trong feed | Tin mới lưu | Không lưu vì chạm trần | Ứng viên tốt | Bỏ vì ngoài kỹ thuật | Trần |
|---|:--:|--:|--:|--:|--:|--:|--:|
| huggingface.co/api/daily_papers?limit=100 | ✅ | 61 | 19 | 24 | 41 | 0 | 19 |
| huggingface.co/api/models?sort=trendingScore&direction=-1&limit=40 | ✅ | 30 | 3 | 0 | 3 | 0 | 4 |
| api.github.com/search/repositories?q=created:%3E{since7}+stars:%3E300&sort=stars&order=desc&per_page=30 | ✅ | 26 | 1 | 0 | 1 | 0 | 8 |
| api.github.com/search/repositories?q=created:%3E{since2}+stars:%3E100&sort=stars&order=desc&per_page=30 | ✅ | 23 | 11 | 0 | 11 | 0 | 19 |
| openai.com/news/rss.xml | ✅ | 1492 | 0 | 0 | 0 | 0 | 50 |
| deepmind.google/blog/rss.xml | ⚠️ rỗng | 0 | 0 | 0 | 0 | 0 | 50 |
| research.google/blog/rss/ | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| microsoft.com/en-us/research/feed/ | ✅ | 10 | 0 | 0 | 0 | 0 | 50 |
| simonwillison.net/atom/entries/ | ✅ | 15 | 1 | 0 | 1 | 0 | 50 |
| interconnects.ai/feed | ✅ | 20 | 0 | 0 | 0 | 0 | 50 |
| latent.space/feed | ✅ | 20 | 2 | 0 | 2 | 1 | 50 |
| importai.substack.com/feed | ⚠️ lỗi | 0 | 0 | 0 | 0 | 0 | – |
| quantamagazine.org/feed/ | ✅ | 5 | 0 | 0 | 0 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/all.xml | ✅ | 16 | 0 | 0 | 0 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/python.xml | ✅ | 15 | 1 | 0 | 0 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/rust.xml | ✅ | 14 | 2 | 0 | 2 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/typescript.xml | ✅ | 17 | 2 | 0 | 1 | 0 | 50 |
| hnrss.org/show?points=50&count=50 | ✅ | 50 | 5 | 0 | 5 | 0 | 50 |
| hnrss.org/frontpage?points=100&count=50 | ✅ | 15 | 9 | 0 | 6 | 0 | 50 |
| rss.arxiv.org/rss/cs.AI | ✅ | 333 | 3 | 308 | 0 | 0 | 3 |
| rss.arxiv.org/rss/cs.LG | ✅ | 369 | 3 | 331 | 0 | 0 | 3 |
| rss.arxiv.org/rss/cs.CL | ✅ | 220 | 3 | 195 | 0 | 0 | 3 |
| rss.arxiv.org/rss/cs.CV | ✅ | 273 | 3 | 252 | 0 | 0 | 3 |
| rss.arxiv.org/rss/cs.SE | ✅ | 53 | 3 | 40 | 0 | 0 | 3 |
| rss.arxiv.org/rss/cs.RO | ✅ | 129 | 3 | 114 | 0 | 0 | 3 |
| huggingface.co/blog/feed.xml | ✅ | 100 | 1 | 0 | 1 | 0 | 50 |
| developer.nvidia.com/blog/feed/ | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| spectrum.ieee.org/feeds/topic/robotics.rss | ✅ | 30 | 0 | 0 | 0 | 0 | 50 |
| therobotreport.com/feed/ | ✅ | 15 | 1 | 0 | 0 | 1 | 50 |
| blogs.nvidia.com/blog/category/robotics/feed/ | ✅ | 18 | 0 | 0 | 0 | 0 | 50 |
| aiaffairs.com/feed/ | ✅ | 20 | 3 | 11 | 3 | 6 | 3 |
| digestai.news/rss.xml | ✅ | 60 | 12 | 31 | 12 | 13 | 12 |
| ai.info/rss/daily.xml | ✅ | 30 | 1 | 0 | 1 | 1 | 50 |
| theneuron.ai/feed/ | ✅ | 10 | 2 | 0 | 0 | 0 | 50 |
| blog.google/rss | ✅ | 20 | 0 | 0 | 0 | 0 | 3 |

> Trong mỗi nguồn, tin được xếp theo điểm chất lượng rồi mới cắt trần (`radar/score.py`). 'Ứng viên tốt' = tin chưa thấy đạt điểm ≥ 4.

## Bot tự chỉnh (14 ngày gần nhất)

| Nguồn có trần riêng | Tin tốt/ngày | Trần gốc | Trần đang dùng |
|---|--:|--:|--:|
| huggingface.co/api/daily_papers?limit=100 | 18.1 | 40 | 19 |
| huggingface.co/api/models?sort=trendingScore&direction=-1&limit=40 | 2.5 | 10 | 4 |
| api.github.com/search/repositories?q=created:%3E{since7}+stars:%3E300&sort=stars&order=desc&per_page=30 | 5.5 | 15 | 8 |
| api.github.com/search/repositories?q=created:%3E{since2}+stars:%3E100&sort=stars&order=desc&per_page=30 | 14.4 | 15 | 19 |
| rss.arxiv.org/rss/cs.AI | 0.0 | 10 | 3 |
| rss.arxiv.org/rss/cs.LG | 0.0 | 10 | 3 |
| rss.arxiv.org/rss/cs.CL | 0.0 | 10 | 3 |
| rss.arxiv.org/rss/cs.CV | 0.0 | 10 | 3 |
| rss.arxiv.org/rss/cs.SE | 0.0 | 10 | 3 |
| rss.arxiv.org/rss/cs.RO | 0.0 | 15 | 3 |
| aiaffairs.com/feed/ | 1.1 | 10 | 3 |
| digestai.news/rss.xml | 9.4 | 15 | 12 |
| blog.google/rss | 0.3 | 5 | 3 |

**Nguồn lỗi/rỗng ≥ 3 ngày liền** (kiểm tra hoặc thay):

- deepmind.google/blog/rss.xml — 4 ngày, lần cuối đọc được: 2026-12-28
- importai.substack.com/feed — 8 ngày, lần cuối đọc được: chưa lần nào

**Nguồn bot tự thêm** (`_meta/radar_feeds.txt`):

- blog.google/rss

**Trang hay cho tin tốt mà chưa theo dõi trực tiếp:**

- anthropic.com — 3 tin tốt / 3 ngày
