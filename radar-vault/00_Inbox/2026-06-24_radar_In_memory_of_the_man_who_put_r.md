---
type: rss-capture
created: 2026-06-24
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://devblogs.microsoft.com/oldnewthing/20260622-00/?p=112451
published: "Tue, 23 Jun 2026 18:10:47 +0000"
---

# In memory of the man who put red and green squiggles under words

> Nguồn: https://devblogs.microsoft.com/oldnewthing/20260622-00/?p=112451 · 📅 Tue, 23 Jun 2026 18:10:47 +0000

Raymond Chen 
 
 
 
 
 
 
 
 
 
 
 
 I recently learned of the passing of someone whose work nearly everybody knows, but nobody knows his name. 
 Tony Krueger is remembered in Wikipedia as the person who ported the game Chip’s Challenge to Windows for the Windows Entertainment Pack.¹ But that’s probably not the code he wrote that touched the most people. 
 Tony worked on Word 1.0, 1.1, 2.0, then on Word for OS/2 and Word for Mac, then returned to Word 6.0 and several versions beyond that. He probably holds the record for “most versions of Word shipped.” 
 In early versions of Word, the Spell Check feature was something that you explicitly invoked, and then you had to sit and wait while the program looked for all your potentially-misspelled words, and then showed them to you one at a time for a decision on what to do for each one. Word did introduce an Auto Spell Check feature to run spell check when the user was idle, so that when you hit the Spell Check button, the results were ready to go. However, the Auto Spell Check was still a blocking operation. As a result, a lot of users turned it off because it always seemed to decide “Now would be a good time to spell-check the document” just as you wanted to do something, forcing you to wait for the spell check pass to complete before you could, say, save and exit. 
 Tony made the spell checker much more unobtrusive so that it didn’t interfere with your foreground work. And when it found a problem, instead of waiting for you to trigger a spell check, it immediately drew red squiggles under potentially-misspelled words (and later green squiggles under potential grammatical errors). 
 Tony was an early fan of the magic/comedy team Penn and Teller. A friend and colleague attended a show and hung out afterward to ask the duo to sign a photo for his friend Tony. “He was on the team that did the red and green squiggles in Word.” 
 Upon hearing this, Penn Jillette announced in his stentorian voice which filled the entire theater: “The red and green squiggles!? I love the red and green squiggles!” Teller silently concurred. 
 Tony received that autographed photo for his birthday, and it wasn’t clear which he was more happy about, the autographed photo or the fact that Penn and Teller loved his feature. 
 Many years later, “Weird Al” Yankovic recorded a parody video titled Word Crimes , in which the Word red squiggles make a brief appearance. That same friend got “Weird Al” to autograph the screen shot. 
 Today, there are red (and even green and blue) squiggles in nearly every word processor, and often outside word processors. Tony did it first. The next time a red squiggle catches one of your mistakes, say thanks to Tony. I think he’d appreciate it. 
 ¹ Probably not as widely documented is that he accomplished this without the source code: He reverse-engineered the MS-DOS version and then reimplemented it for Windows. 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Category 
 Old New Thing 
 
 Topics 
 History 
 
 Share 
 
 
 
 
 
 Author 
 
 Raymond Chen 
 
 
 Raymond has been involved in the evolution of Windows for more than 30 years. In 2003, he began a Web site known as The Old New Thing which has grown in popularity far beyond his wildest imagination, a development which still gives him the heebie-jeebies. The Web site spawned a book, coincidentally also titled The Old New Thing (Addison Wesley 2007). He occasionally appears on the Windows Dev Docs Twitter account to tell stories which convey no useful information. 
 
 
 
 
 
 
 
 9 comments 
 Join the discussion. 
 Leave a comment Cancel reply 
 Sign in 
 
 
 
 
 
 
 
 
 Sort by : Newest 
 Newest Popular Oldest 
 
 
 
 
 
 
 
 Thanks for sharing Raymond. 
 
 
 
 
 
 
 I guess I am the one of the "weird" ones who hates those squiggles with passion. 
 They trigger my OCD and first thing I do is turn all sorts of such NAGGING off everywhere. 
 1. Poor dictionaries, you enter the name of game character or a place in game BAM red squiggle even if you spelled it right. 
 2. Green squiggles in VS warning you about missing things you didn't write yet. 
 3. Anyone using more than one language or using informal writing (like for example Serbian Latin with only ANSI charset) 
 Oh and I am also one of those who can't see... 
 Read more I guess I am the one of the “weird” ones who hates those squiggles with passion. 
 They trigger my OCD and first thing I do is turn all sorts of such NAGGING off everywhere. 
 1. Poor dictionaries, you enter the name of game character or a place in game BAM red squiggle even if you spelled it right. 
 2. Green squiggles in VS warning you about missing things you didn’t write yet. 
 3. Anyone using more than one language or using informal writing (like for example Serbian Latin with only ANSI charset) 
 Oh and I am also one of those who can’t see thin red lines on white background as red (looks almost black to me). 
 So thanks for nothing I guess? 
 
 Read less 
 
 
 
 
 More than just a pet peeve, an enormous segment of the population are red-green colourblind and can’t tell the difference between the two. Sorry the guy is dead and may he rest in peace but red and green should never be used to mean different things. My father has to remember the ‘go’ light is at the bottom and the ‘stop’ light is at the top on a set of traffic lights, how is he supposed to tell the difference when a single item could be either colour? 
 
 
 
 
 
 
 Very rude comment. The dude just passed away and you decide to insult him due to what amounts to basically a pet peeve. Rude, selfish, and myopic. Thanks for less than nothing. 
 
 
 
 
 
 
 The first time it shows up, you can right-click and say “Ignore” or even “Add to dictionary”. And you can tell Word that a block of text is in a specific language, so it will spell check using that language’s dictionary. (Though I can see how this can get tedious if single document changes languages frequently.) 
 
 
 
 
 
 
 
 Krueger, red, green… I wonder if there’s a connection there? 
 
 
 
 
 
 
 It must have been quite challenging to come up with a method of indicating a possible misspelling that was 1, just obtrusive enough for you to notice it without getting overly distracting when you wanted to ignore it, and 2, didn’t look like any formatting one would ever want to actually apply to one’s document. It definitely hit that sweet spot right on, and like much good design hides how much work and testing it must have taken to come up with it and just seems obvious in retrospect. 
 Thank you, Tony! 
 
 
 
 
 
 A few months ago, reading “Hardcore Software”, Steven Sinofsky’s autobiography, I learnt about the introduction of the squiggles in Word 95. Back then, Sinofsky was in the Office division (but he wasn’t head of it yet). IIRC, when they first implemented the feature, the first thing they tried was a single red underline. But it soon was found too easy to mistake for a common underline, specially with red text. Someone (maybe Tony Krueger himself) came with the idea of a zigzag line, and the rest, as they say, is history. 
 
 
 
 
 
 Red text would definitely be one challenge to a straight underline – red-green deficient color vision would pose an even bigger one for those affected (probably somewhere around 3% of the world’s population)! I personally can’t distinguish between the red and green squiggles, but that difference is less critical than the shape difference, and that’s of course still clearly visible. 
 
 
 
 
 
 
 
 
 Read next 
 June 17, 2026 
 Windows stack limit checking retrospective, follow-up 
 
 Raymond Chen 
 
 
 June 15, 2026 
 The time the x86 emulator team found code so bad that they fixed it during emulation 
 
 Raymond Chen 
 
 
 
 
 
 Stay informed 
 Get notified when new posts are published. 
 
 
 
 
 
 
 
 Follow this blog 
 
 
 
 
 
 
 
 
 
 
 
 
 
 Are you sure you wish to delete this
 comment?
