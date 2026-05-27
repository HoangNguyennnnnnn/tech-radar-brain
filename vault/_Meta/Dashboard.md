# 📊 Dashboard

> Cần bật plugin **Dataview** để các khối dưới render. Xem `docs/plugin-setup.md`.

## 📥 Inbox cần xử lý
```dataview
LIST
FROM "00_Inbox"
SORT file.ctime DESC
```

## 🗂️ Note theo trạng thái
```dataview
TABLE status, confidence, join(tags, ", ") AS tags
FROM "00_Inbox" OR "01_Projects" OR "02_Areas" OR "03_Resources" OR "_Atomic"
SORT status ASC
```

## ⏰ Cần review (chưa xem > 7 ngày)
```dataview
TABLE last_reviewed
FROM "_Atomic" OR "01_Projects" OR "02_Areas" OR "03_Resources"
WHERE last_reviewed AND (date(today) - date(last_reviewed)).day > 7
SORT last_reviewed ASC
```

## 🌱 Atomic notes (evergreen)
```dataview
LIST
FROM "_Atomic"
WHERE status = "evergreen"
SORT file.name ASC
```
