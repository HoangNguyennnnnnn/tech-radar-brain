---
type: rss-capture
created: 2026-09-11
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://devblogs.microsoft.com/oldnewthing/20260909-00/?p=112683
published: "Thu, 10 Sep 2026 09:04:14 +0000"
---

# What algorithm did Windows XP use to choose your initial user picture?

> Nguồn: https://devblogs.microsoft.com/oldnewthing/20260909-00/?p=112683 · 📅 Thu, 10 Sep 2026 09:04:14 +0000

Raymond Chen 
 
 
 
 
 
 
 
 
 
 
 
 I noted some time ago that Windows XP chose your initial picture at random from among the pictures in the %ALLUSERSPROFILE%\ Application Data\ Microsoft\ User Account Pictures\ Default Pictures directory. But it seems people want to know more. 
 Has anyone attempted to figure out the RNG for how Windows XP determines what profile picture is used on first account creation? 
 — Xeno (@XenoPanther) December 11, 2025 
 
 The random number generator is our friend RtlRandomEx , using the current value of GetTickCount() as the initial seed. 
 The function uses a one-pass random selection algorithm. I can immediately think of two benefits of this decision. First, compared to the naïve two-pass algorithm of counting up all the items, then randomly picking a number from 1 to n , and then iterating a second time to find the item at that index, it’s more efficient because it reduces the amount of calls into the file system, which is where the bottleneck is. Furthermore, the one-pass algorithm avoids complications if the number of files in the directory changes while the code is running. 
 The one-pass algorithm is a special case of reservoir sampling , where k is 1. This special case permits a tailored algorithm that is much simpler. 
 selectRandomFromIterator(iterator)
{
 var count = 0;
 var winner = null;

 while (iterator.moveNext()) {
 ++count;
 if (uniform_random(min: 1, max: count) == count) {
 winner = iterator.current();
 }
 }

 return winner;
} The way this algorithm works is by observing that in a collection of n items, the last item has a 1/ n chance of being randomly selected. If it isn’t selected, then you need to select randomly from the first n − 1 items, which you can solve recursively. 
 Playing the recursion forward, you start with the base case which is that if you have a list of 1 item, then your only choice is to chose that item. Otherwise, if you have a list of n items, first choose an item randomly from the first n − 1, and then switch to the n th item with a 1/ n probability. 
 As a final safety check, the code stops after sampling 100 pictures. This avoids pathological behavior if somebody puts a million files in the Default Pictures directory. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Category 
 Old New Thing 
 
 Topics 
 History 
 
 Share 
 
 
 
 
 
 Author 
 
 Raymond Chen 
 
 
 Raymond has been involved in the evolution of Windows for more than 30 years. In 2003, he began a Web site known as The Old New Thing which has grown in popularity far beyond his wildest imagination, a development which still gives him the heebie-jeebies. The Web site spawned a book, coincidentally also titled The Old New Thing (Addison Wesley 2007). He occasionally appears on the Windows Dev Docs Twitter account to tell stories which convey no useful information. 
 
 
 
 
 
 
 
 1 comment 
 Join the discussion. 
 Leave a comment Cancel reply 
 Sign in 
 
 
 
 
 
 
 
 
 Sort by : Newest 
 Newest Popular Oldest 
 
 
 
 
 
 
 
 Thank you Raymond! 
 
 
 
 
 
 Read next 
 September 8, 2026 
 A sample use of the winstart.bat file in Windows 95 
 
 Raymond Chen 
 
 
 August 25, 2026 
 Why didn’t the Windows Entertainment Pack just run the MS-DOS version inside an emulator? 
 
 Raymond Chen 
 
 
 
 
 
 Stay informed 
 Get notified when new posts are published. 
 
 
 
 
 
 
 
 Follow this blog 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Are you sure you wish to delete this
 comment?
