---
type: rss-capture
created: 2026-09-24
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://devblogs.microsoft.com/oldnewthing/20260922-00/?p=112719/
published: "Wed, 23 Sep 2026 18:02:08 +0000"
---

# A brief history of Windows scroll bar shortcuts

> Nguồn: https://devblogs.microsoft.com/oldnewthing/20260922-00/?p=112719/ · 📅 Wed, 23 Sep 2026 18:02:08 +0000

Raymond Chen 
 
 
 
 
 
 
 
 
 
 
 
 For the two decades of Windows, the scroll bar control had just a few basic operations. (For expository purposes, let’s assume that the scroll bar is vertical.) There are five mouse targets: The arrows at the ends of the scroll bar scroll by a line. The regions between the thumb and the arrows scroll by a page. And the thumb itself lets you drag the scroll bar to a specific position. 
 Windows 7 added a right-click menu to the scroll bar. This menu gave you four options that matched existing mouse operations, two operations that matched existing keyboard operations, and a new operation. 
 Menu option Mouse Keyboard 
 Scroll Here Drag thumb to position 
 Top Drag thumb to start Home 
 Bottom Drag thumb to end End 
 Page Up Click in upper gutter PgUp 
 Page Down Click in lower gutter PgDn 
 Scroll Up Click on up-arrow ↑ 
 Scroll Down Click on down-arrow ↓ 
 The interesting new one is “Scroll Here”: You can right-click directly on the spot you want to scroll to, and then pick “Scroll Here”. This is much more convenient if you want to scroll a long distance, since you don’t have to grab the scroll bar thumb and then drag it all the way to where you want to go. You can just focus on where you want to go and not where you are coming from. 
 I used this context menu a lot when I needed to jump long distances. 
 An even-more-hidden shortcut was added at the same time: Holding Shift while clicking on the scroll bar jumps the thumb directly to the spot where you clicked. 
 I didn’t know about this shortcut until recently. I had always used my trusty context menu. 
 Sadly, almost nobody uses Win32 scroll bars any more. Everybody uses frameworks that provide their own custom scroll bars. 
 Electron and other Web apps use the Chromium scroll bar, which doesn’t implement the context menu, but at least it does implement the Shift +click shortcut. 
 The WPF XAML framework appears to implement both the context menu Shift +click. 
 The WinUI XAML framework frustratingly has neither the context menu nor the Shift +click shortcut. ( Though at least one person has requested it .) 
 The Qt framework has multiple customization points, so it’s really up to each app’s developer. You can enable context menus with SH_ Scroll­Bar_ Context­Menu , you can enable “left-click to jump to a position” with SH_ Scroll­Bar_ Left­Click­Absolute­Position , and you can enable “middle-click to jump to a position” with SH_ Scroll­Bar_ Middle­Click­Absolute­Position . 
 Great, so by the time I learn about a shortcut for scroll bars ( Shift +click), the ecosystem has fragmented so much that I can’t even rely on it working. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Category 
 Old New Thing 
 
 Topics 
 Code 
 
 Share 
 
 
 
 
 
 Author 
 
 Raymond Chen 
 
 
 Raymond has been involved in the evolution of Windows for more than 30 years. In 2003, he began a Web site known as The Old New Thing which has grown in popularity far beyond his wildest imagination, a development which still gives him the heebie-jeebies. The Web site spawned a book, coincidentally also titled The Old New Thing (Addison Wesley 2007). He occasionally appears on the Windows Dev Docs Twitter account to tell stories which convey no useful information. 
 
 
 
 
 
 
 
 6 comments 
 Join the discussion. 
 Leave a comment Cancel reply 
 Sign in 
 
 
 
 
 
 
 
 
 Sort by : Newest 
 Newest Popular Oldest 
 
 
 
 
 
 
 
 "Sadly, almost nobody uses Win32 scroll bars any more. Everybody uses frameworks that provide their own custom scroll bars." 
 Yes, that's sad. Personally, I develop Win32 desktop applications in Delphi (specifically, the VCL framework, which is just a thin layer on top of the native Windows controls), so all applications I write professionally (for scientific, industrial, or enterprise use) as well as all applications I write at home (mathematical visualisation etc.) are 100% native Windows applications. Of course, with the scroll bar context menu. 
 In fact, a few years ago, an update to the VCL made this context menu disappear. Being an... 
 Read more “Sadly, almost nobody uses Win32 scroll bars any more. Everybody uses frameworks that provide their own custom scroll bars.” 
 Yes, that’s sad. Personally, I develop Win32 desktop applications in Delphi (specifically, the VCL framework, which is just a thin layer on top of the native Windows controls), so all applications I write professionally (for scientific, industrial, or enterprise use) as well as all applications I write at home (mathematical visualisation etc.) are 100% native Windows applications. Of course, with the scroll bar context menu. 
 In fact, a few years ago, an update to the VCL made this context menu disappear. Being an Embarcadero MVP, I reported it as a bug and now it is back again! 
 To me, the classic Win32 desktop and its native Win32 controls represent quality and stability. Everything just works, every time, in exactly the expected way. A Win32 app I wrote in the late 90s can still be used on Windows 11 today. Its Delphi project can be opened in the most recent Delphi version (13.2) just fine. And I feel confident that Win32 applications I write today will be usable in 20 years time without any issues at all. 
 I might sound like some kind of “Win32 fanatic”, but I truly believe that the classic Windows desktop is a major technological achievement in terms of quality and stability. Sometimes you get the feeling that “kids these days” don’t think that the classic Win32 desktop is very “hot” or “cool”, but the world runs on it: Everything from healthcare information systems to hotel reservation systems are based on the classic Win32 desktop. 
 And it just works. I love it! 
 And I think it is sad that it often isn’t considered “cool” or “hot” or “modern” these days. 
 
 Read less 
 
 
 
 
 
 I just discovered on macOS you can Option+click in the gutter to jump directly there, would have never known if I hadn’t seen this post. 
 
 
 
 
 
 
 I know shift-clicking to snap to a particular position was implemented in Windows XP, because I built the first Chromium scrollbar implementation in 2006 based on the XP scrollbar behavior, which had that already back then. At the time I also reverse-engineered the precise thresholds of how dragging the pointer too far away from the track resulted in snapping back to the scroll origin. 
 
 
 
 
 
 
 I thought the menu was added much earlier than that, but I suppose it was specific to the MSIE scroll bar at first? 
 
 
 
 
 
 I just checked with my VMs, and the right-click menu is present from Windows 2000 onwards (tested in Notepad and Explorer; interestingly enough, scrollbar in Explorer’s left [tree] pane doesn’t have the right-click menu in any Windows version, 11 included). 
 Edit: and Shift+click was also introduced with Windows 2000 (Shift+click does work in Explorer’s left pane) 
 
 
 
 
 
 
 
 
 Read next 
 September 21, 2026 
 What’s the highest legal FILETIME ? Is it safe to use? 
 
 Raymond Chen 
 
 
 September 18, 2026 
 Comparing exception behavior of magic statics, std:: call_ once , and std:: async 
 
 Raymond Chen 
 
 
 
 
 
 Stay informed 
 Get notified when new posts are published. 
 
 
 
 
 
 
 
 Follow this blog 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Are you sure you wish to delete this
 comment?
