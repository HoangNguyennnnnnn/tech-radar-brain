---
confidence: low
created: 2026-12-30
published: '2026-12-29T10:14:30Z'
signal: stars 250
source: https://github.com/s-kris/transfuse
status: draft
tags:
- type/rss-capture
- radar
type: rss-capture
---

# s-kris/transfuse

> Nguồn: https://github.com/s-kris/transfuse · 📅 2026-12-29T10:14:30Z

Branches Tags 

Open more actions menu 

Latest commit 

History 
20 Commits 
20 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| docs | docs | docs | | |
| src | src | src | | |
| tests | tests | tests | | |
| tools | tools | tools | | |
| .gitignore | .gitignore | .gitignore | | |
| CHANGELOG.md | CHANGELOG.md | CHANGELOG.md | | |
| LICENSE.md | LICENSE.md | LICENSE.md | | |
| README.md | README.md | README.md | | |
| THIRD-PARTY-NOTICES.md | THIRD-PARTY-NOTICES.md | THIRD-PARTY-NOTICES.md | | |
| package.blood | package.blood | package.blood | | |
| package.lock | package.lock | package.lock | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

Transfuse 

A 1.8 MB API client for Mac, Windows and Linux. It imports your Postman and Bruno collections and needs no account. Written in Blood . 

Watch the 21-second film 
Download 

Get it from Releases . 
Mac: Apple silicon, macOS 15 or later. Apple hasn't checked this app, so your Mac blocks it the first time. Try to open it once, then go to System Settings, Privacy & Security, and choose Open Anyway. 
Windows (beta): Windows 10 or 11, x64. The app isn't signed. If Windows stops it, choose More info, then Run anyway. 
Linux (beta): x64. See what it needs . 
Transfuse is free and open source, for personal and commercial use. 

What it does 

Sends a request with a method, an address, headers and a body. 
Edits the query and forms as tables, and uploads files . 
Makes a request from a pasted curl command , and copies one as curl. 
Runs a whole folder of requests. 
Shows the reply with its status, time and size. JSON is laid out and coloured. 
Keeps every request you send as a .http file in ~/Transfuse . There is no account. 
Sorts requests into folders , and searches them. 
Switches between environments , such as local and production. 
Signs in with a token, a password, Digest, NTLM, an AWS signature or OAuth 2.0. 
Imports Postman collections, in the v2.0 and v2.1 formats, and Bruno collections, in the YAML and .bru formats. 
Lets AI tools send your saved requests, through MCP . 
On Windows and Linux, press Ctrl instead of Command. 

| Keys | Does |
|---|---|
| Return in the address, or Command-Return anywhere | Sends |
| Command-N | Starts a new request |
| Command-S | Saves now. Changes to a saved request are also saved by themselves. |
| Escape | Cancels the request | 
Folders 

To put a request in a folder, type the folder in its name: Shop/Users/List . The folder is made for you. 
To start a new request in a folder, click + beside the folder. 
To find a request, type part of its name, folder or address in Search. 
Folders are real folders in ~/Transfuse . To rename, move or delete a whole folder, do it in Finder or your file manager, then open Transfuse again. 
Run a folder 

Click the play button beside a folder. Transfuse shows what it will send. 
Click Run. Every request in the folder and its subfolders is sent, one after another, with the environment in use. 
Look at the list. A request failed if it got no reply, or a status of 400 or higher. Click one to open it. 
Requests are sent in the order of their names, folder by folder. To change the order, put numbers in front, such as 1 Sign in and 2 List . A run really sends everything, so a DELETE in the folder deletes. Values from one reply can't be used in the next request. 
To also check what is in the replies, let an AI tool run the folder. 
Queries, forms and files 

The Query tab shows the part of the address after ? as a table. Type in the empty row to add one. Clear a row's box to switch it off without losing it, or click × to remove it. 
The menu in the Body tab chooses the kind of body: 
Text: JSON or any other text. 
Form: rows of names and values, sent as application/x-www-form-urlencoded . 
Form with files: rows sent as multipart/form-data . Click File in a row to choose a file. 
File: the whole body is one file. 
Only the path of a file is saved, so the file has to stay where it is. In the .http file, a form with files has one row a line, such as name=Ada or photo=@/Users/ada/cat.png . A body from a file is < /Users/ada/cat.png . 
curl commands 

To make a request from a command, paste it into the address. It starts a new request, and the one that was open stays as it is. The app lists anything it left out. Files are always left out, so choose them again under Body. 
To copy a request as a command, click Copy as curl at the top. The command has the values of your environment and your sign-in in it, so check it for passwords and tokens before you share it. If an OAuth 2.0 sign-in has no token yet, the command says TOKEN in its place. The command is for Bash and similar shells. On Windows, use it in Git Bash or WSL. 
Environments and variables 

Click the menu at the top right and choose New environment. 
Give it a name and write one value a line, such as host=api.example.com . 
Use the value in an address, header or body as {{host}} . 
To switch, choose another environment from the same menu. 
Values are filled in when you send. The saved request keeps {{host}} . If an address or a header uses a name without a value, the request isn't sent and the app says which name it is. 
A folder can have values of its own, and so can all requests together. Choose which ones to edit in the Variables tab. If a name has more than one value, the closest one is used, in this order: 
A folder inside another folder. 
The environment. 
The top folder, which is the collection in an import. 
All requests. 
In a header, Authorization: Basic name:password is encoded for you, so Basic {{name}}:{{password}} works too. 
Environments are .env files in ~/Transfuse , and the values of a folder are in its variables.env . A line that starts with # is off. 
Sign-ins 

Open the Auth tab of a request and choose the kind: Bearer token, Basic, Digest, NTLM, AWS signature or OAuth 2.0. 
Fill in the fields. Each one can use a value such as {{password}} . 
Send the request. 
The sign-in is kept as an Authorization line in the headers. You can also write it there yourself. 
OAuth 2.0 gets its token in one of three ways: with the app's own ID and secret, with a name and password, or in your browser. For the browser: 
In your app's settings at the sign-in service, allow the callback http://localhost:8425/callback . To use another port, change Callback in the Auth tab. It has to be an address on this computer. 
Send the request. Your browser opens the sign-in page. 
Sign in. The request is then sent by itself. 
The token is used until it runs out, and is then renewed. To get a new one sooner, click Sign out in the Auth tab. Tokens are kept in ~/Transfuse/.tokens , as plain text that only your user account can read on Mac and Linux. 
On Windows, NTLM is sent as Negotiate, because the curl of newer Windows has no NTLM of its own. A server that accepts only NTLM, and not Negotiate, refuses it. 
If a service needs more settings, add them to the line in Headers, such as audience=https://api.example.com . 
Size and memory 

Transfuse 0.1.0 and Postman 12.42.3, on the same machine for each system, on 29 December 2026. 

| | Transfuse | Postman |
|---|---|---|
| Mac , installed | 1.7 MB | 479 MB |
| Mac , memory when idle | 59 MB | about 400 MB |
| Windows , installed | 1.8 MB | 583 MB |
| Windows , memory when idle | 82 MB | 361 MB |
| Linux , installed | 9.3 MB | 580 MB |
| Linux , memory when idle | 162 MB | 556 MB | 
Postman was on its first screen, before any request. It also does far more than Transfuse, and that is part of the difference. 
Most of Transfuse's memory is the window's own pixels, so a larger window uses more. 
The Mac is a real one with a Retina screen. Windows and Linux ran on GitHub's machines, which have no graphics card and draw in software. Both apps use more memory that way. 
On Linux, 7.7 MB of the app is wgpu-native , the graphics library that Blood's windows need there. 
Memory is the "Footprint" on the Mac, the private working set on Windows and the proportional set size on Linux. 
Windows and Linux 

Windows needs Windows 10 or 11 on x64, which come with curl. The app isn't signed, so Windows warns about it. 
Linux needs x64, curl , a Vulkan driver, FreeType, HarfBuzz and Fontconfig. Import also needs zenity . Chinese, Japanese and Korean text needs the Noto Sans Mono CJK font, and still shows as boxes in request names and addresses. 
The Platforms workflow on GitHub uses the app on both like a person would. It sends requests, pastes a body, copies a reply, imports a collection through the system's file dialog and checks that closing the window saves. We have not tried it on other Windows or Linux computers. 
Import from Postman 

In Postman, open the menu beside a collection, choose Export and save the JSON file. 
In Transfuse, click Import and pick that file. 
To bring all your collections at once: 
In Postman, open Settings, Account settings, Account, Export Data. Choose collections and environments, then Request Data Export. In a team, only admins can do this. 
Postman emails you a link to a zip file. The link works for two days. 
In Transfuse, click Import and pick the zip. You don't need to unpack it. 
Each collection becomes a folder, and its own folders stay as they are. Its variables are kept with the folder, and global variables apply to all requests. Environments come across from a backup, or from an environment you export by itself. Bearer, Basic, API key, Digest, NTLM, AWS and OAuth 2.0 sign-ins come across. Tokens don't always, so OAuth 2.0 may ask you to sign in again. Headers that were switched off are kept as lines that start with # , which aren't sent. 
Forms with files come across without the files. Choose each one again under Body, so that a collection from someone else can't send your files. 
Scripts, other kinds of sign-in and Postman's history don't come across. The app lists the requests that need a look. 
Import from Bruno 

In Transfuse, click Import and open your collection's folder. 
Pick opencollection.yml . In an older collection, pick bruno.json . A single YAML file exported from Bruno works too. 
Folders, inherited headers and sign-ins, variables and environments come across. That includes Digest, NTLM, AWS and OAuth 2.0. Secrets don't, because Bruno keeps them outside the collection. 
Forms with files come across, and you choose each file again under Body. 
Scripts, tests, gRPC, WebSocket and other kinds of sign-in are left out. The app lists what it skipped. It doesn't change your Bruno files. 
Use it from AI tools 

Transfuse is also an MCP server. Claude Code, Cursor and other AI tools can list, read, send and save requests with it, and run whole folders. Open the app once first, so your system lets it run. 
For Claude Code on a Mac, with the app in Applications: 
claude mcp add transfuse -- /Applications/Transfuse.app/Contents/MacOS/transfuse mcp 
For other tools, add this to their MCP settings. On Windows and Linux, use the path of Transfuse.exe or transfuse . 
{ "mcpServers" : { "transfuse" : { "command" : " /Applications/Transfuse.app/Contents/MacOS/transfuse " , "args" : [ " mcp " ]
}
}
} 
Checking an API: ask for it in your own words, such as "I changed the users API. Run the Shop folder in Transfuse and tell me what broke." The AI tool sends the whole folder, reads the start of each reply and judges it. A long run is split into parts. 
Environments: requests are sent with the environment you chose in the window. The AI tool sees its name and can't switch it. 
Your sign-ins: the AI tool can send a saved request with its sign-in, but Transfuse hides the values of headers and address parts that look like tokens or passwords. It doesn't hide secrets in a body, or ones the server repeats in its reply. The AI tool can't save a request that uses a variable whose name looks like a token or password. 
Requests can change data. A saved DELETE really deletes, also in a run of a folder. Let your AI tool ask you before it sends. 
Uploads: the AI tool can send a saved request that has a file you chose. It can't add a file itself. 
Files: the AI tool could still open ~/Transfuse itself if you let it read your files. 
OAuth 2.0: the AI tool can send a saved request that you have signed in to. If it needs your browser, it is told to ask you. It can't add an OAuth 2.0 sign-in itself. 
Requests that an AI tool saves show up in the window the next time you open the app. It never replaces a saved request. 
Good to know 

Files in ~/Transfuse are plain text. A token in a header or an environment is stored as you typed it. 
An address without http:// or https:// uses https , or http for this Mac. 
A body without a Content-Type header is sent as JSON if it starts with { or [ , and as plain text otherwise. 
Redirects are followed for GET, HEAD and POST. Other methods show the redirect. 
A reply can be up to 256 MB. Replies that aren't text aren't shown. 
A request body that you type can be up to 9 MB. Files can be larger. 
It has no sharing, sync or test scripts. 
How it is made 

All of the app's own code is Blood. It relies on two things that are not: 
The system's curl program sends the requests. Blood's own TLS is early and unaudited, so it isn't used. The address, headers and body go to curl through a pipe, so they don't show in the list of running programs. 
Blood's ui package draws the window. Its lowest layer is Objective-C on the Mac and C on Windows and Linux. 
Build and test 

You need Blood 0.0.25 and a Clang newer than Apple's version 16 ( anomalyco/blood#1926 ). Put it in .toolchain/ or set BLOOD_CC . 
tools/bundle.sh # makes build/Transfuse.app blood test 
The live tests send real requests to a small server: 
python3 tests/server.py & TRANSFUSE_LIVE=1 blood test 
The app is built without the source lines that a crash would name, because they take 0.2 MB. For a build that names them, take --strip-blame out of tools/bundle.sh . 
To build for Windows and Linux, run the Platforms workflow on GitHub and download its files. 
License 

Transfuse is open source under the MIT License . Anyone can use, change, share and sell it, including companies of any size. Keep the copyright and license text with any copy. 
If you want to send a change, please open an issue first. 
Notices 

The downloads contain other people's work, listed in THIRD-PARTY-NOTICES.md . Transfuse isn't connected to Postman or to the makers of Blood. Postman is a trademark of Postman, Inc. 

About 
A 1.8 MB API client for Mac, Windows and Linux. Imports Postman and Bruno collections. No account. Written in Blood. 
Topics 
api-client blood-lang http-client postman-alternative 
Resources 
Readme 
MIT license 
Activity 

Stars 
250 stars 
Watchers 
0 watching 
Forks 
18 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages