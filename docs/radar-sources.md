# Radar — nguồn tin (lượt crawl 2027-01-02)

| Nguồn | Trạng thái | Mục trong feed | Tin mới lưu | Không lưu vì chạm trần | Ứng viên tốt | Bỏ vì ngoài kỹ thuật | Trần |
|---|:--:|--:|--:|--:|--:|--:|--:|
| huggingface.co/api/daily_papers?limit=100 | ✅ | 61 | 23 | 9 | 30 | 0 | 23 |
| huggingface.co/api/models?sort=trendingScore&direction=-1&limit=40 | ✅ | 30 | 3 | 0 | 3 | 0 | 4 |
| api.github.com/search/repositories?q=created:%3E{since7}+stars:%3E300&sort=stars&order=desc&per_page=30 | ✅ | 25 | 2 | 0 | 2 | 0 | 7 |
| api.github.com/search/repositories?q=created:%3E{since2}+stars:%3E100&sort=stars&order=desc&per_page=30 | ✅ | 25 | 18 | 1 | 19 | 0 | 18 |
| openai.com/news/rss.xml | ✅ | 1492 | 0 | 0 | 0 | 0 | 50 |
| deepmind.google/blog/rss.xml | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| research.google/blog/rss/ | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| microsoft.com/en-us/research/feed/ | ✅ | 10 | 0 | 0 | 0 | 0 | 50 |
| simonwillison.net/atom/entries/ | ✅ | 15 | 0 | 0 | 0 | 0 | 50 |
| interconnects.ai/feed | ✅ | 20 | 0 | 0 | 0 | 0 | 50 |
| latent.space/feed | ✅ | 20 | 1 | 0 | 1 | 1 | 50 |
| importai.substack.com/feed | ⚠️ lỗi | 0 | 0 | 0 | 0 | 0 | – |
| quantamagazine.org/feed/ | ✅ | 5 | 0 | 0 | 0 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/all.xml | ✅ | 11 | 2 | 0 | 2 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/python.xml | ✅ | 16 | 1 | 0 | 1 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/rust.xml | ✅ | 9 | 1 | 0 | 1 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/typescript.xml | ✅ | 15 | 2 | 0 | 2 | 0 | 50 |
| hnrss.org/show?points=50&count=50 | ✅ | 50 | 4 | 0 | 4 | 0 | 50 |
| hnrss.org/frontpage?points=100&count=50 | ✅ | 11 | 5 | 0 | 2 | 0 | 50 |
| rss.arxiv.org/rss/cs.AI | ✅ | 334 | 3 | 302 | 0 | 0 | 3 |
| rss.arxiv.org/rss/cs.LG | ✅ | 415 | 3 | 365 | 0 | 0 | 3 |
| rss.arxiv.org/rss/cs.CL | ✅ | 210 | 3 | 183 | 0 | 0 | 3 |
| rss.arxiv.org/rss/cs.CV | ✅ | 237 | 3 | 221 | 0 | 0 | 3 |
| rss.arxiv.org/rss/cs.SE | ✅ | 54 | 3 | 47 | 0 | 0 | 3 |
| rss.arxiv.org/rss/cs.RO | ✅ | 134 | 3 | 124 | 0 | 0 | 3 |
| huggingface.co/blog/feed.xml | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| developer.nvidia.com/blog/feed/ | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| spectrum.ieee.org/feeds/topic/robotics.rss | ✅ | 30 | 0 | 0 | 0 | 0 | 50 |
| therobotreport.com/feed/ | ✅ | 15 | 0 | 0 | 0 | 1 | 50 |
| blogs.nvidia.com/blog/category/robotics/feed/ | ✅ | 18 | 0 | 0 | 0 | 0 | 50 |
| aiaffairs.com/feed/ | ✅ | 20 | 3 | 13 | 0 | 4 | 3 |
| digestai.news/rss.xml | ✅ | 60 | 14 | 21 | 9 | 20 | 12 |
| ai.info/rss/daily.xml | ✅ | 30 | 0 | 0 | 0 | 2 | 50 |
| theneuron.ai/feed/ | ✅ | 10 | 1 | 0 | 0 | 0 | 50 |
| blog.google/rss | ✅ | 20 | 0 | 0 | 0 | 0 | 3 |

> Trong mỗi nguồn, tin được xếp theo điểm chất lượng rồi mới cắt trần (`radar/score.py`). 'Ứng viên tốt' = tin chưa thấy đạt điểm ≥ 4.

## Bot tự chỉnh (14 ngày gần nhất)

| Nguồn có trần riêng | Tin tốt/ngày | Trần gốc | Trần đang dùng |
|---|--:|--:|--:|
| huggingface.co/api/daily_papers?limit=100 | 19.4 | 40 | 23 |
| huggingface.co/api/models?sort=trendingScore&direction=-1&limit=40 | 2.6 | 10 | 4 |
| api.github.com/search/repositories?q=created:%3E{since7}+stars:%3E300&sort=stars&order=desc&per_page=30 | 5.1 | 15 | 7 |
| api.github.com/search/repositories?q=created:%3E{since2}+stars:%3E100&sort=stars&order=desc&per_page=30 | 14.9 | 15 | 18 |
| rss.arxiv.org/rss/cs.AI | 0.0 | 10 | 3 |
| rss.arxiv.org/rss/cs.LG | 0.0 | 10 | 3 |
| rss.arxiv.org/rss/cs.CL | 0.0 | 10 | 3 |
| rss.arxiv.org/rss/cs.CV | 0.0 | 10 | 3 |
| rss.arxiv.org/rss/cs.SE | 0.0 | 10 | 3 |
| rss.arxiv.org/rss/cs.RO | 0.0 | 15 | 3 |
| aiaffairs.com/feed/ | 1.0 | 10 | 3 |
| digestai.news/rss.xml | 9.3 | 15 | 12 |
| blog.google/rss | 0.2 | 5 | 3 |

**Nguồn lỗi/rỗng ≥ 3 ngày liền** (kiểm tra hoặc thay):

- importai.substack.com/feed — 9 ngày, lần cuối đọc được: chưa lần nào

**Nguồn bot tự thêm** (`_meta/radar_feeds.txt`):

- blog.google/rss
