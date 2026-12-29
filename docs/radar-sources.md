# Radar — nguồn tin (lượt crawl 2026-12-30)

| Nguồn | Trạng thái | Mục trong feed | Tin mới lưu | Không lưu vì chạm trần | Ứng viên tốt | Bỏ vì ngoài kỹ thuật | Trần |
|---|:--:|--:|--:|--:|--:|--:|--:|
| huggingface.co/api/daily_papers?limit=100 | ✅ | 68 | 13 | 8 | 21 | 0 | 13 |
| huggingface.co/api/models?sort=trendingScore&direction=-1&limit=40 | ✅ | 29 | 2 | 0 | 2 | 0 | 3 |
| api.github.com/search/repositories?q=created:%3E{since7}+stars:%3E300&sort=stars&order=desc&per_page=30 | ✅ | 25 | 3 | 0 | 3 | 0 | 9 |
| api.github.com/search/repositories?q=created:%3E{since2}+stars:%3E100&sort=stars&order=desc&per_page=30 | ✅ | 26 | 14 | 0 | 15 | 0 | 18 |
| openai.com/news/rss.xml | ✅ | 1492 | 0 | 0 | 0 | 0 | 50 |
| deepmind.google/blog/rss.xml | ⚠️ rỗng | 0 | 0 | 0 | 0 | 0 | 50 |
| research.google/blog/rss/ | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| microsoft.com/en-us/research/feed/ | ✅ | 10 | 0 | 0 | 0 | 0 | 50 |
| simonwillison.net/atom/entries/ | ✅ | 15 | 1 | 0 | 0 | 0 | 50 |
| interconnects.ai/feed | ✅ | 20 | 1 | 0 | 0 | 0 | 50 |
| latent.space/feed | ✅ | 20 | 1 | 0 | 1 | 1 | 50 |
| importai.substack.com/feed | ⚠️ lỗi | 0 | 0 | 0 | 0 | 0 | – |
| quantamagazine.org/feed/ | ✅ | 5 | 0 | 0 | 0 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/all.xml | ✅ | 11 | 0 | 0 | 0 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/python.xml | ✅ | 15 | 0 | 0 | 0 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/rust.xml | ✅ | 9 | 5 | 0 | 4 | 0 | 50 |
| mshibanami.github.io/GitHubTrendingRSS/daily/typescript.xml | ✅ | 20 | 5 | 0 | 4 | 0 | 50 |
| hnrss.org/show?points=50&count=50 | ⚠️ lỗi | 0 | 0 | 0 | 0 | 0 | – |
| hnrss.org/frontpage?points=100&count=50 | ⚠️ lỗi | 0 | 0 | 0 | 0 | 0 | – |
| rss.arxiv.org/rss/cs.AI | ✅ | 904 | 3 | 821 | 0 | 0 | 3 |
| rss.arxiv.org/rss/cs.LG | ✅ | 941 | 3 | 838 | 0 | 0 | 3 |
| rss.arxiv.org/rss/cs.CL | ✅ | 419 | 10 | 379 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.CV | ✅ | 718 | 10 | 658 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.SE | ✅ | 94 | 10 | 69 | 0 | 0 | 10 |
| rss.arxiv.org/rss/cs.RO | ✅ | 307 | 15 | 271 | 0 | 0 | 15 |
| huggingface.co/blog/feed.xml | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| developer.nvidia.com/blog/feed/ | ✅ | 100 | 0 | 0 | 0 | 0 | 50 |
| spectrum.ieee.org/feeds/topic/robotics.rss | ✅ | 30 | 0 | 0 | 0 | 0 | 50 |
| therobotreport.com/feed/ | ✅ | 15 | 0 | 0 | 0 | 1 | 50 |
| blogs.nvidia.com/blog/category/robotics/feed/ | ✅ | 18 | 0 | 0 | 0 | 0 | 50 |
| aiaffairs.com/feed/ | ✅ | 20 | 3 | 12 | 0 | 3 | 3 |
| digestai.news/rss.xml | ✅ | 60 | 15 | 26 | 8 | 14 | 12 |
| ai.info/rss/daily.xml | ✅ | 30 | 0 | 0 | 0 | 1 | 50 |
| theneuron.ai/feed/ | ✅ | 10 | 6 | 0 | 0 | 0 | 50 |
| blog.google/rss | ✅ | 20 | 3 | 0 | 1 | 0 | 3 |

> Trong mỗi nguồn, tin được xếp theo điểm chất lượng rồi mới cắt trần (`radar/score.py`). 'Ứng viên tốt' = tin chưa thấy đạt điểm ≥ 4.

## Bot tự chỉnh (14 ngày gần nhất)

| Nguồn có trần riêng | Tin tốt/ngày | Trần gốc | Trần đang dùng |
|---|--:|--:|--:|
| huggingface.co/api/daily_papers?limit=100 | 12.2 | 40 | 13 |
| huggingface.co/api/models?sort=trendingScore&direction=-1&limit=40 | 2.3 | 10 | 3 |
| api.github.com/search/repositories?q=created:%3E{since7}+stars:%3E300&sort=stars&order=desc&per_page=30 | 6.5 | 15 | 9 |
| api.github.com/search/repositories?q=created:%3E{since2}+stars:%3E100&sort=stars&order=desc&per_page=30 | 14.3 | 15 | 18 |
| rss.arxiv.org/rss/cs.AI | 0.0 | 10 | 3 |
| rss.arxiv.org/rss/cs.LG | 0.0 | 10 | 3 |
| rss.arxiv.org/rss/cs.CL | 0.0 | 10 | 10 |
| rss.arxiv.org/rss/cs.CV | 0.0 | 10 | 10 |
| rss.arxiv.org/rss/cs.SE | 0.0 | 10 | 10 |
| rss.arxiv.org/rss/cs.RO | 0.0 | 15 | 15 |
| aiaffairs.com/feed/ | 0.7 | 10 | 3 |
| digestai.news/rss.xml | 8.8 | 15 | 12 |
| blog.google/rss | 0.4 | 5 | 3 |

**Nguồn lỗi/rỗng ≥ 3 ngày liền** (kiểm tra hoặc thay):

- importai.substack.com/feed — 6 ngày, lần cuối đọc được: chưa lần nào

**Nguồn bot tự thêm** (`_meta/radar_feeds.txt`):

- blog.google/rss

**Trang hay cho tin tốt mà chưa theo dõi trực tiếp:**

- anthropic.com — 3 tin tốt / 3 ngày
