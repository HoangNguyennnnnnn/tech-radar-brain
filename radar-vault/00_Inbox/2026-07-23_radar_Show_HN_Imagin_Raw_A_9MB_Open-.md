---
confidence: low
created: 2026-07-23
published: Tue, 21 Jul 2026 17:30:01 +0000
source: https://github.com/cristibaluta/Imagin-Raw
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# Show HN: Imagin Raw – A 9MB Open-Source Alternative to Adobe Bridge for Mac

> Nguồn: https://github.com/cristibaluta/Imagin-Raw · 📅 Tue, 21 Jul 2026 17:30:01 +0000

cristibaluta / Imagin-Raw Public 
 
 Notifications You must be signed in to change notification settings 
 Fork 2 
 Star 122 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Branches Tags 
 
 
 
 
 
 
 Open more actions menu 
 
 
 
 Folders and files 
 Name Name Last commit message 
 Last commit date 
 
 Latest commit 
 
 
 History 
 627 Commits 
 627 Commits 
 
 
 
 
 Imagin Raw.xcodeproj 
 
 
 
 Imagin Raw.xcodeproj 
 
 
 
 
 
 
 
 Imagin Raw 
 
 
 
 Imagin Raw 
 
 
 
 
 
 
 
 screenshots 
 
 
 
 screenshots 
 
 
 
 
 
 
 
 .gitignore 
 
 
 
 .gitignore 
 
 
 
 
 
 
 
 Imagin-Raw-Info.plist 
 
 
 
 Imagin-Raw-Info.plist 
 
 
 
 
 
 
 
 LICENSE 
 
 
 
 LICENSE 
 
 
 
 
 
 
 
 PRIVACY_POLICY.md 
 
 
 
 PRIVACY_POLICY.md 
 
 
 
 
 
 
 
 README.md 
 
 
 
 README.md 
 
 
 
 
 
 
 
 
 
 
 Repository files navigation 
 
 
 
 
 
 
 
 Imagin RAW 
 
 A lightweight, native macOS application for browsing, culling, and organizing RAW photos - built as a more efficient alternative to Adobe Bridge. 
 An iOS version as an alternative to the cluttered Photos app is in development. This one wants to be also a scouting app. 
 
 Architecture 
 
 UI : SwiftUI (macOS 14.6+, I might try to support even lower if people need it). AppKit/UIKit for the thumbnails list where SwiftUI performance was poor 
 RAW decoding : LibRaw (C++), wrapped via Objective-C++ bridge. CoreImage also used for other formats and as a fallback 
 Metadata : EXIF parsed directly from RAW/JPEG binary structures; XMP sidecars read/written for Lightroom/Bridge compatibility 
 File system monitoring : FSEvents for real-time folder change detection 
 Search : NSMetadataQuery (Spotlight) for indexed file/folder search 
 Concurrency : A mix of Tasks and OperationQueue 
 Features 
 
 Multi-root folder browsing - add any number of folders from local disks, external drives, or SD cards; no import step, no managed library 
 Real-time file system monitoring - new photos, deletions, and folder structure changes are detected and reflected immediately 
 RAW format support - via LibRaw, covering a broad range of camera manufacturers and formats 
 Rating and color labeling - written to XMP sidecars (RAW) or embedded directly without re-encoding (JPEG/HEIC), compatible with Adobe Bridge and Lightroom 
 Rejection workflow - a session-scoped label (not persisted across folder changes) for marking photos to delete; batch-delete via right-click 
 JPG/RAW pair deduplication - when a RAW+JPEG pair exists, only the RAW is shown in the browser 
 Two grid layouts - compact grid (more room for preview) and large grid (more room for thumbnails) 
 Spotlight-backed search - search across files and folder names using the macOS indexing engine 
 SD card ingest - copy photos into date-based folder structures, with optional simultaneous backup to a second destination 
 Duplicate/similar photo detection - Review mode for quickly resolving near-duplicate burst shots 
 Instagram frame export - fits 2:3 RAW images into a 3:4 canvas, exported as TIFF to avoid re-encoding loss (useful for Camera Raw edits because it doesn't support framing) 
 Export video - select photos from the same sequence and export a cool video 
 Offline client proofing - export PDF -> client ticks some annotation checkboxes to mark his favourites -> import the PDF back to filter for the selected photos 
 Comparison with Adobe Bridge (2022 version) 
 
 Where Imagin RAW is better 
 
 Imagin RAW Bridge 
 App size ~9 MB ~2 GB 
 Idle CPU 0% non-zero 
 Memory As low as 100 MB depending on the album Easily gets to GBs 
 Launch time Near-instant Many seconds 
 Scrolling Native, smooth Row-by-row 
 External drive eject No app restart needed Requires quitting Bridge 
 Where Bridge is ahead 
 
 Camera Raw–processed previews - Bridge renders thumbnails with ACR adjustments applied. Imagin RAW currently shows embeded jpegs; replicating the ACR pipeline isn't feasible, though basic exposure/crop preview adjustments may be explored. 
 Roadmap 
 
 See the open Issues 
 Screenshots 
 
 
 Keyboard Shortcuts 
 
 Arrow Keys - Navigate between photos 
 CMD A - Select all photos 
 CMD Click / Shift+Click - Multi-select photos 
 CMD Del - Move photos to trash 
 CMD Z - Undo photos moved to trash 
 1-5 - Set Star Rating 
 6-0 - Apply Labels 
 - - Remove label 
 A - Approve photos (same as the 8 key) 
 X / Del - Reject photos 
 OPT 1-5 - Filter by Star Rating 
 OPT 6-0 - Filter by Labels 
 OPT X - Filter by Rejected 
 C - Toggle Sidebar 
 G - Toggle Grid Type 
 Z - Toggle Zoom 
 Return - Open selected photo(s) in external editor 
 System Requirements 
 
 macOS 14.6 or later 
 Apple Silicon or Intel processor 
 Installation 
 
 Buy from the AppStore if you want to support the project and receive updates automatically 
 Download the latest release from Releases . Updates might not be on par with the AppStore and there's no update notification in the app 
 Compile from source code, there should be no surprises 
 Contributions 
 
 Small straightforward fixes and issue/ideas reportings are welcome. 
 
 
 
 
 
 
 
 
 About 
 A lightweight but powerful alternative to Adobe Bridge for Mac 
 Topics 
 photoshop photography photo-gallery canon raw sony nikon olympus lumix 
 
 Resources 
 Readme 
 License 
 MIT license 
 Uh oh! 
 There was an error while loading. Please reload this page . 
 
 
 
 
 
 Activity 
 Stars 
 122 stars 
 Watchers 
 2 watching 
 Forks 
 2 forks 
 Report repository 
 
 
 
 Releases 4 
 v1.1.0 Latest 
 Jul 20, 2026 
 
 + 3 releases 
 
 
 Contributors 
 
 
 
 
 
 
 Uh oh! 
 There was an error while loading. Please reload this page . 
 
 
 
 
 
 
 
 Languages 
 
 C++ 73.0% 
 Swift 25.4% 
 Other 1.6%