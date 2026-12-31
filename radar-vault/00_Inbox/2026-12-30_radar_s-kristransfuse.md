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
88 Commits 
88 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| assets | assets | assets | | |
| docs | docs | docs | | |
| src | src | src | | |
| tests | tests | tests | | |
| tools | tools | tools | | |
| updates | updates | updates | | |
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

A 1.9 MB API client for Mac, Windows and Linux. It imports your Postman and Bruno collections and OpenAPI files, and needs no account. Written in Blood . 
Transfuse is new. Version 0.1.0 came out in December 2026, and it's built with Blood, a language that is still in early development. Expect some bugs, and keep a backup of requests you can't lose. Your requests are sent by your system's own curl , and WebSockets and encrypted gRPC calls use other parts of your system for the connection. Blood's own encryption isn't used. 

Watch the 21-second film 
Download 

Get it from Releases . 
Mac: Apple silicon, macOS 15 or later. Apple hasn't checked this app, so your Mac blocks it the first time. Try to open it once, then go to System Settings, Privacy & Security, and choose Open Anyway. 
Windows (beta): Windows 10 or 11, x64. transfuse-windows-x86_64-setup.exe installs the app for you, without an administrator, and adds it to the Start menu. The .zip has only the app, which runs from any folder. The .msi installs the app for everyone on a computer and needs an administrator. It is for people who manage many computers. None of them is signed. If Windows stops it, choose More info, then Run anyway. 
Linux (beta): x64, on Ubuntu 24.04, Debian 13 or newer, or another system with glibc 2.38 or newer. Ubuntu and Debian: download the .deb , then run sudo apt install ./transfuse-linux-x86_64.deb . This also installs what it needs. 
Fedora: download the .rpm , then run sudo dnf install ./transfuse-linux-x86_64.rpm . 
Others: download the .AppImage , run chmod +x transfuse-linux-x86_64.AppImage , and open it. Or unpack the .tar.gz . See what they need . 

To remove the app on Windows, use Installed apps in Settings. On Ubuntu and Debian, run sudo apt remove transfuse , and on Fedora sudo dnf remove transfuse . Your requests in the Transfuse folder stay. 
Transfuse is free and open source, for personal and commercial use. 

What it does 

Sends a request with a method, an address, headers and a body. The methods include QUERY , which asks for something with a body. 
Edits the query and forms as tables, and uploads files . 
Makes a request from a pasted curl command , and copies one as curl. 
Runs a whole folder of requests, also from the command line and once for each row of a file , and uses a value from one reply in the next request. 
Shows the reply with its status, time and size. JSON is laid out and coloured. Save keeps it as a file. 
Keeps every request you send as a .http file in ~/Transfuse . There is no account. 
Sorts requests into folders , and searches them. 
Switches between environments , such as local and production. 
Signs in with a token, a password, Digest, NTLM, an AWS signature or OAuth 2.0. 
Sends GraphQL queries. 
Imports Postman collections, in the v2.0 and v2.1 formats, and Bruno collections, in the YAML and .bru formats. Also makes requests from OpenAPI and Swagger files . 
Opens WebSockets , and shows event streams live. Makes gRPC calls. 
Checks that a reply is what you expect. 
Keeps a history of what you sent. 
Keeps cookies between requests. 
Sends requests through a proxy . 
Shows a client certificate to servers that ask for one. 
Is light or dark , or follows your system, with a colour and a font of your choice. 
Lets AI tools send your saved requests, through MCP . 
On Windows and Linux, press Ctrl instead of Command. 

| Keys | Does |
|---|---|
| Return in the address, or Command-Return anywhere | Sends |
| Command-N | Starts a new request |
| Command-S | Saves now. Changes to a saved request are also saved by themselves. |
| Command-comma | Opens Settings |
| Command-plus, Command-minus | Zooms in and out |
| Command-0 | Zooms back to 100% |
| Escape | Cancels the request. It leaves an open WebSocket alone. | 
To change the ones with Command: 
Open Settings. 
Under Shortcuts, click Change beside the action. 
Press the new keys together with Command, or with Ctrl on Windows and Linux. Escape cancels. 
Which keys work: a letter, a number, a sign or Return. You can add Shift to a letter or Return. 
Which don't: keys that another action has, keys for editing text such as Command-C, and keys that the system uses for the window. The app says why. 
Going back: click Put all back. 
Return in the address always sends. 
Folders 

To put a request in a folder, type the folder in its name: Shop/Users/List . The folder is made for you. 
To start a new request in a folder, click + beside the folder. 
To find a request, type part of its name, folder or address in Search. 
Folders are real folders in ~/Transfuse . To rename, move or delete a whole folder, do it in Finder or your file manager, then open Transfuse again. 
History 

Click History at the bottom of the list. It shows the last 200 requests you sent from the window, the newest first, with their status. 
Click one to open it as it was when you sent it. If the saved request has changed since, it opens as a new request. 
To clear the history or turn it off, open Settings. 
The history is one file on your computer, ~/Transfuse/.history , in plain text. It holds requests as you typed them, so {{names}} stay names, but a token typed into a header is in it. Deleting a saved request doesn't remove it from the history. Replies and requests from AI tools aren't kept there, and neither is a body over 100 KB. 
Cookies 

When a server sets a cookie, Transfuse keeps it and sends it back to that server with your next requests. This also works in a run of a folder, so a request that signs in can come first. 
To remove all cookies, open Settings and click Clear beside Cookies. 
To stop keeping cookies, click Turn off. This also removes them. 
To send a cookie of your own, add a Cookie header to the request. Then only that one is sent, and cookies from the reply aren't kept. 
The cookies are in one file, ~/Transfuse/.cookies , in plain text. They can sign someone in as you, so don't share that file. Only your user account can read it on Mac and Linux. AI tools , WebSockets and gRPC don't use these cookies. 
Proxy 

Open Settings and type the address of the proxy, such as http://proxy.example.com:8080 . It can start with http:// , https:// or socks5:// , and needs a port. 
If the proxy wants a name and password, put them in front: http://name:password@proxy.example.com:8080 . Write %25 for a % , and %3A for a : in the name. 
To stop using it, empty the field. 
Requests, folder runs, requests from AI tools, OAuth 2.0 tokens and the update check go through the proxy. The page where you sign in opens in your browser, which has its own settings. 
WebSockets and gRPC don't use the proxy. They connect directly. 
localhost , 127.0.0.1 and [::1] are always reached directly. 
With socks5:// , your computer looks up the names of servers. Write socks5h:// to let the proxy do that. 
If the address isn't right, nothing is sent. The app doesn't go around the proxy. 
The address is kept in ~/Transfuse/.proxy , in plain text, with its password. Only your user account can read it on Mac and Linux. 
If the field is empty, curl still follows variables such as HTTPS_PROXY , if your system sets them for the app. 
Client certificates 

Some servers only talk to someone who has a certificate. To use yours: 
Open Settings and click Add beside Client certificates. 
Type the host, such as api.example.com . Add a port, such as api.example.com:8443 , to use the certificate only there. 
Choose the certificate file. If the key is in a file of its own, choose that too. 
If the file has a passphrase, type it. 

| | Certificate files that work |
|---|---|
| Mac and Linux | .p12 or .pfx , or a PEM file with its key in the same file or in another one |
| Windows | .p12 or .pfx only | 
To make a .p12 file from PEM files, run openssl pkcs12 -export -in cert.pem -inkey key.pem -out cert.p12 . 
The certificate is used only for the host you typed, also when that host gives out OAuth 2.0 tokens. Subdomains need their own. 
Redirects from that host aren't followed, because curl would show the certificate to the next server too. You see the redirect as the reply. 
WebSockets and gRPC don't use it, and Copy as curl leaves it out. 
An AI tool uses it when it sends a saved request to that host, but not for a request that isn't saved. It can't add a certificate, and neither can an import. 
The files stay where they are. Their paths and the passphrases are in ~/Transfuse/.certificates , in plain text. Only your user account can read it on Mac and Linux. 
On Windows, the first request puts a copy in the certificate store of your user account, under the name Transfuse, because curl can only use it from there. Windows protects its key. Removing the certificate in Settings removes the copy. 
Light and dark 

Open Settings. 
Beside Appearance, choose System, Light or Dark. 
System is chosen at first. The app then follows your computer, also while it is open. On Linux, the app asks the desktop when its window opens and each time you come back to it. If the desktop doesn't answer, the app is dark. 
Zoom and text size 

Zoom makes everything in the window larger or smaller, from 80% to 140%. Press Command and + or - , and Command-0 to go back to 100%. On Windows and Linux it is Ctrl. 
Text size changes only the text of requests and replies. 
Both are in Settings too, and the app remembers them. 
Colour and font 

Open Settings. 
Beside Colour, click a colour. It is for the button that sends, the caret and selected text. The colours of methods, statuses and errors stay the same. 
Beside Font, type the name of a fixed-width font on your computer, such as Menlo , Consolas or DejaVu Sans Mono . It is for the text of requests and replies. Empty the field to go back to the built-in font. 
If there is no font with that name, or its letters aren't equally wide, the app says so and uses the built-in one. 
Back up and restore 

Open Settings. 
Beside Backup, click Save a backup and choose where to keep it. 
The backup is one .zip file with your requests, variables, history and settings. It is good for moving to another computer too. 
To restore one, click Restore, pick the file and click Restore again. 
What changes: requests and settings that are in the backup replace the ones you have. Requests that aren't in it stay. 
Going back: before anything changes, the app saves a backup of what you have now in ~/Transfuse . Its name starts with Before restoring . 
Keep it private. A backup can hold passwords and tokens that you typed into requests, variables or the proxy. 
Only restore a backup you made yourself. Its requests can name files of your computer to send, and its settings can name a proxy. 
What isn't in it: cookies, the tokens of OAuth 2.0, and files that your requests send. Sign in again, and copy those files yourself. 
Resize the parts of the window 

To make the list wider or narrower, drag the line to its right. 
To give the request or the reply more room, drag the line between them. 
Each part has a smallest size. The app remembers the sizes in ~/Transfuse/.layout . To go back to the first ones, close the app and delete that file. 
Run a folder 

Click the play button beside a folder. Transfuse shows what it will send. 
Click Run. Every request in the folder and its subfolders is sent, one after another, with the environment in use. 
Look at the list. A request failed if it got no reply, a status of 400 or higher, or a failed check . Click one to open it. 
Requests are sent in the order of their names, folder by folder. To change the order, put numbers in front, such as 1 Sign in and 2 List . A run really sends everything, so a DELETE in the folder deletes. To use a token from the first reply in the others, see Use a value from a reply . 
To also check what is in the replies, add checks , or let an AI tool run the folder and judge them. 
Run a folder with a data file 

Transfuse can run a folder once for each row of a CSV or JSON file, for example to try 50 users. 
Click the play button beside a folder. 
Click "Choose a CSV or JSON file" and pick the file. 
Write the names of its columns in your requests, such as {{email}} . 
Check how many requests will be sent, and click Run. 
The list shows each row when it is done, with the requests that failed in it. Click Stop to end the run early. 
CSV: the first line has the names, and values are separated by commas. Put a value in quotes if it has a comma, a quote or a line break in it, and write a quote inside as two. Save the file as UTF-8. An empty value is filled in as nothing. 
JSON: the file is a list of objects, such as [{"email": "ada@example.com", "age": 36}] , and its name ends in .json . Numbers, true , false and null are filled in as they are written, and lists and objects as JSON. 
A file can have 10,000 rows and 10 MB. It is read when you choose it, so choose it again after you change it. 
A column wins over an environment and the values of folders. A value that a reply saves while a row runs wins over a column. It is gone when the row ends, so the next row can't use it by mistake. 
The requests of these runs aren't kept in the history, because they would push everything else out. 
A column can be part of the path of a file that is uploaded, such as @/Users/ada/{{photo}} . Use only data files that you trust for that. 
Use a value from a reply 

For example, sign in with one request and send its token with the others. 
Open the request whose reply has the value, and click Variables. 
At the bottom, under "Save from the reply of this request", type a name such as token . 
Beside it, type where the value is. In a JSON reply, that is a path such as data.token or users[0].id . The first item of a list is [0] . For a header of the reply, type header and its name, such as header ETag . 
Send the request. 
Write {{token}} in the address, a header or the body of other requests. It works when you send one, and in a run of a folder. 
If the value isn't there, the app says so above the reply. In a run, the request counts as failed. The old value is dropped, also if the request itself fails, so it isn't sent by mistake. 
Where values are kept: only in memory. They are gone when you close the app, and no file has them. They belong to the environment that was in use, so switching to another one and sending a request drops them. 
Which value is used: a value from a reply wins over an environment and the values of folders with the same name. 
A value from a reply is filled in as it is. If it has {{names}} or line breaks in it, it can't bring in your other values or add headers. It also can't choose which file is uploaded. 
The rule is kept with the request, as a line such as # @set token = data.token among its headers. You can also write it there yourself. Such lines aren't sent. An import, a pasted curl command and an AI tool can't bring rules with them. A name with a dot or a bracket in it can't be used in a path. 
Check a reply 

A check says what the reply of a request has to be like. You need no scripts. 
Open the request and click Checks. 
Write one check in each field, such as status is 200 . 
Send the request. The app says above the reply what failed, or that all checks passed. 

| Write first | To look at |
|---|---|
| status | The status, such as 200 |
| time | How long the reply took, in milliseconds |
| body | The whole body, as text |
| header ETag | A header of the reply |
| data.id or users[0].name | A value in a JSON reply | 

| Then | It passes if the value |
|---|---|
| is 200 | is the same |
| is not draft | is something else |
| contains @example.com | has this text in it |
| above 5 , below 500 | is a larger or a smaller number |
| exists , is missing | is in the reply, or isn't | 
In a run: a request with a failed check counts as failed. This also works with a data file and on the command line . 
When an error is right: a status of 400 or higher usually counts as failed. With a check such as status is 404 , that status counts as good. 
Variables: you can use {{names}} , such as data.email is {{email}} . 
Exact text: capital letters matter. Put the value in quotes if it starts or ends with a space, or is empty, such as name is "" . 
Checks are kept with the request, as lines such as # @check status is 200 among its headers. They aren't sent. 
Run from the command line 

The app is also a command, for a terminal, a CI job or cron. It opens no window and needs no display. 
transfuse run Shop # a folder
transfuse run "Shop/List users" # one request
transfuse run Shop --env Production # with an environment
transfuse run Shop --data users.csv # once for each row of a file
transfuse run Shop --dir ./api # requests from another folder than ~/Transfuse
transfuse --help 
On a Mac, the program is inside the app. To give it a short name, run this once. If there is no /usr/local/bin , make it first. 
sudo ln -s /Applications/Transfuse.app/Contents/MacOS/transfuse /usr/local/bin/transfuse 
It prints a line for each request, and a summary: 
ok 200 GET Shop/1 Sign in 132 ms
FAIL 404 GET Shop/2 List 41 ms
2 requests, 1 failed. Environment: Local 
Exit code: 0 if everything went well, 1 if a request failed, and 2 if the command itself was wrong, such as a folder that isn't there. A request failed if it got no reply within a minute, a status of 400 or higher, a failed check , or a reply without a value that it should save . 
Environment: without --env , it is the one you chose in the window. 
Folder or request: if both have the same name, Shop is the request and Shop/ is the folder. 
Secrets: it never prints headers, bodies or addresses. A failed check prints the one value that it looked at, up to 80 characters. It leaves that out if it is the whole body, or if the name looks like a token or a password. In an error message, it hides values from replies and values whose name looks like a token or a password. 
OAuth 2.0: it can get and renew tokens, but it never opens a browser. A request that needs one fails and says so. Tokens are kept in .tokens in the folder with the requests. 
Proxy and client certificates: it uses the ones from Settings. They are read from the folder with the requests, so --dir uses that folder's. 
Cookies: it doesn't use or keep any. If an API signs in with a cookie, run the folder in the window. 
In Git: if the folder with the requests is in a repository, add .tokens , .cookies , .proxy , .certificates , .history and any .env file with secrets to .gitignore . 
It never looks for updates and doesn't add to the history. 
In GitHub Actions 

Keep your requests in the repository, for example in api/ . Get secrets from GitHub, and write them to an environment just for the job. 
name : API on : push jobs : api : runs-on : ubuntu-24.04 steps :
- uses : actions/checkout@v4 - name : Get Transfuse run : | sudo apt-get update sudo apt-get install -y libwayland-client0 libxkbcommon0 libxcb1 libxcb-randr0 libharfbuzz0b libfontconfig1 libfreetype6 curl -fsSL https://github.com/s-kris/transfuse/releases/latest/download/transfuse-linux-x86_64.tar.gz | tar xz -C "$RUNNER_TEMP" - name : Run the Shop folder env : TOKEN : ${{ secrets.API_TOKEN }} run : | printf 'host=https://staging.example.com\ntoken=%s\n' "$TOKEN" > api/CI.env "$RUNNER_TEMP/transfuse/transfuse" run Shop --dir api --env CI 
On Linux, the program needs these libraries to start, although it shows no window. 
With cron 

This runs a folder every morning at 7 and keeps the results in a file. 
0 7 * * * /usr/local/bin/transfuse run Shop --env Production >> "$HOME/transfuse.log" 2>&1 
On Windows 

Transfuse.exe is an app with a window, so terminals treat it differently: they don't wait for it to end. Start it like this, so the terminal waits and gets the exit code. 
PowerShell: .\Transfuse.exe run Shop | Out-Host , and then read $LASTEXITCODE . 
Command Prompt: start /b /wait "" Transfuse.exe run Shop , and then read %ERRORLEVEL% . In a .bat file, Transfuse.exe run Shop is enough. 
Without that, the results still show, but after the next prompt. Sending them to a file or another program works as usual. 
Queries, forms and files 

The Query tab shows the part of the address after ? as a table. Type in the empty row to add one. Clear a row's box to switch it off without losing it, or click × to remove it. 
The menu in the Body tab chooses the kind of body: 
Text: JSON or any other text. 
Form: rows of names and values, sent as application/x-www-form-urlencoded . 
Form with files: rows sent as multipart/form-data . Click File in a row to choose a file. 
File: the whole body is one file. 
GraphQL: a query, and its variables as JSON. See GraphQL . 
Only the path of a file is saved, so the file has to stay where it is. In the .http file, a form with files has one row a line, such as name=Ada or photo=@/Users/ada/cat.png . A body from a file is < /Users/ada/cat.png . 
GraphQL 

In the menu in the Body tab, choose GraphQL. The method becomes POST. 
Write the query in the upper half, and its variables in the lower half as JSON, such as {"id": 1} . 
If the query has more than one operation, choose the one to send in the second menu. 
Send the request. 
{{names}} work in both halves. If the variables aren't a JSON object, the request isn't sent and the app says so. 
In the .http file, the body is the JSON that is sent, and the line # @graphql in the headers marks it. Without that line, the app shows the body as text. 
curl commands 

To make a request from a command, paste it into the address. It starts a new request, and the one that was open stays as it is. The app lists anything it left out. Files are always left out, so choose them again under Body. 
To copy a request as a command, click Copy as curl at the top. The command has the values of your environment and your sign-in in it, so check it for passwords and tokens before you share it. If an OAuth 2.0 sign-in has no token yet, the command says TOKEN in its place. The command is for Bash and similar shells. On Windows, use it in Git Bash or WSL. 
WebSockets 

Type an address that starts with wss:// or ws:// , and click Connect. 
Write a message in the Message tab. Command-Return sends it. 
Read the messages on the right. > marks one that you sent, and < one that came. 
Click Disconnect when you are done. Opening another request also closes the connection. 
Headers, variables and sign-ins with a token, a password or OAuth 2.0 work as they do for other requests. Digest, NTLM and AWS sign-ins don't, and neither do cookies, the proxy and client certificates from Settings. If the server wants a protocol, add it under Headers, such as Sec-WebSocket-Protocol: graphql-transport-ws . 
The address, the headers and the last message are saved with the request. The messages that came are not, so copy them if you want to keep them. Data that isn't text is shown as its first 32 bytes, and a message can be up to 64 MB. 
A folder run leaves WebSockets out, and AI tools can't open them. 
wss:// is encrypted, and the server's certificate is checked. Your system's own programs do this: Perl on a Mac, PowerShell on Windows and OpenSSL on Linux. 
gRPC 

Type the address of the server, with grpcs:// if it uses encryption and grpc:// if it doesn't. For example, grpc://localhost:50051 . 
Click Find methods in the Message tab, and choose one. The app writes a message with all its fields for you to fill in. 
Click Send. The reply is shown as JSON, with the gRPC status, such as 0 OK or 5 NOT_FOUND . 
Find methods asks the server, which has to list its own methods. This is called server reflection, and many servers have it off. If yours has, use its .proto file: 
Click Use a .proto file in the Message tab, and choose the file that has the service in it. 
Choose a method and send, as before. 
The app reads the file again each time you send, so changes to it count right away. It looks for the files that yours imports in the same folder, and then in each folder above it. Google's own files, such as google/protobuf/timestamp.proto , are built in. The place of the file is kept with the request, as a line in Headers that isn't sent: # @proto /code/shop.proto . To go back, open the list of methods and choose Ask the server instead. 
All four kinds of calls work. If a method takes or gives many messages, they are listed on the right as they come, like those of a WebSocket . Send message sends one more, and Finish says that it was the last. Stop ends a call that is still going. 
Headers are sent as metadata. Variables, checks, saved values and sign-ins with a token, a password or OAuth 2.0 work as they do for other requests. Digest, NTLM and AWS sign-ins don't, and neither do cookies, the proxy and client certificates from Settings. 
64-bit numbers are text in the JSON, such as "42" , and bytes are Base64. That is how gRPC's own JSON does it. 
gRPC doesn't send a field that is 0 , false or empty, so the reply leaves it out. 
Times and durations show as seconds and nanos . 
A message that you send can be up to 4 MB, and one that comes up to 64 MB. Compressed messages aren't read. 
A folder run leaves gRPC out, and AI tools can't make these calls. 
Your system does the encryption and checks the server's certificate: Perl on a Mac, Schannel on Windows and OpenSSL on Linux. 
Event streams 

Some servers send a reply bit by bit, as events. Many AI services do this while they write an answer. It is also called server-sent events, or SSE. 
Send the request as usual. If the reply is an event stream, the app shows each event when it comes. 
Click Stop, or press Escape, to end it. What came stays, and you can save it. 
Each line has the time, the name of the event if it has one, and its data. Save keeps exactly what the server sent. 
In a run of a folder, on the command line and from an AI tool, a stream that doesn't end is stopped after the time that a request can take. What came until then counts as the reply. The app doesn't connect again when a stream ends. 
Environments and variables 

Click the menu at the top right and choose New environment. 
Give it a name and write one value a line, such as host=api.example.com . 
Use the value in an address, header or body as {{host}} . 
To switch, choose another environment from the same menu. 
Values are filled in when you send. The saved request keeps {{host}} . If an address or a header uses a name without a value, the request isn't sent and the app says which name it is. 
A folder can have values of its own, and so can all requests together. Choose which ones to edit in the Variables tab. If a name has more than one value, the closest one is used, in this order: 
A value from a reply . 
A column of a data file . 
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

Postman 12.42.3 and Transfuse, on the same machine for each system. The sizes are from Transfuse 0.17.0 and the memory is from 0.1.0, on 29 and 30 December 2026. 

| | Transfuse | Postman |
|---|---|---|
| Mac , installed | 1.9 MB | 479 MB |
| Mac , memory when idle | 59 MB | about 400 MB |
| Windows , installed | 2.5 MB | 583 MB |
| Windows , memory when idle | 82 MB | 361 MB |
| Linux , installed | 5.2 MB | 580 MB |
| Linux , memory when idle | 162 MB | 556 MB | 
Postman was on its first screen, before any request. It also does far more than Transfuse, and that is part of the difference. 
Most of Transfuse's memory is the window's own pixels, so a larger window uses more. 
The Mac is a real one with a Retina screen. Windows and Linux ran on GitHub's machines, which have no graphics card and draw in software. Both apps use more memory that way. 
On Linux, 2.9 MB of the app is wgpu-native , the graphics library that Blood's windows need there. 
Memory is the "Footprint" on the Mac, the private working set on Windows and the proportional set size on Linux. 
Windows and Linux 

Windows needs Windows 10 or 11 on x64, which come with curl. The app isn't signed, so Windows warns about it. 
Linux needs x64, curl , a Vulkan driver, FreeType, HarfBuzz and Fontconfig. Import, Save and choosing files also need zenity , and WebSockets and gRPC need openssl and bash . Chinese, Japanese and Korean text needs the Noto Sans Mono CJK font, and still shows as boxes in request names and addresses. 
The Platforms workflow on GitHub uses the app on both like a person would. It sends requests, opens a WebSocket, makes gRPC calls, pastes a body, copies a reply, imports a collection through the system's file dialog and checks that closing the window saves. We have not tried it on other Windows or Linux computers. 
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
Import from OpenAPI 

Click Import. 
Pick the .yaml or .json file that describes the API. OpenAPI 3.0, 3.1 and Swagger 2.0 work. 
Open Variables for the new folder. Check baseUrl , and fill in the values that the app lists, such as bearerToken . 
The API becomes a folder, with a folder in it for each tag and a request for each operation. 
Parameters in the path become {{names}} . The query parameters and headers that the API needs are on. The others are there too, but switched off. 
The body is the example in the file. Without one, the app makes one from the schema. 
Bearer, Basic, Digest, API key and OAuth 2.0 sign-ins are set up without their secrets. For other kinds, get a token yourself and put it in bearerToken . 
If the API has more than one server, the first is used. The others are in the folder's variables as lines that start with # . 
The app reads only the file you pick. If a part is in another file or on the web, the app leaves it out and lists it. Put everything in one file first, with a tool such as redocly bundle . 
If the API changes, import the file again. It gets a new folder, and your requests stay as they are. 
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
Cookies: requests from the AI tool never use the cookies that Transfuse keeps, and don't add any. The values of Cookie and Set-Cookie headers are hidden. 
Values from replies: a rule that you added, such as saving a token, also works when the AI tool sends that request. The value stays until the AI tool closes Transfuse. Your checks work too, and the AI tool sees how they went. The AI tool can't add rules, or save a request that uses such a value. 
Requests can change data. A saved DELETE really deletes, also in a run of a folder. Let your AI tool ask you before it sends. 
Uploads: the AI tool can send a saved request that has a file you chose. It can't add a file itself. 
Files: the AI tool could still open ~/Transfuse itself if you let it read your files. 
OAuth 2.0: the AI tool can send a saved request that you have signed in to. If it needs your browser, it is told to ask you. It can't add an OAuth 2.0 sign-in itself. 
Requests that an AI tool saves show up in the window the next time you open the app. It never replaces a saved request. 
Updates 

Once a day, the app asks transfuseapp.com if there is a new version. If there is, a button at the bottom of the list opens its download page. Nothing is installed by itself. 
What it sends: the version of the app, the system ( mac , windows or linux ), whether this is its first check of the day, the week or the last four weeks, and how many requests were sent since the last check. It never says what the requests were or where they went. There is no number or name that stands for you or your computer. 
What we keep: how many checks came in each day, and the total of the requests. That tells us how much Transfuse is used. We don't store your internet address. 
Turning it off: open Settings and click Turn off beside "Look for updates". The app explains the check the first time it opens, and doesn't check before you have had a chance to turn it off. 
Checking yourself: open Settings and click Check now. This works with the daily check off too. It only asks for the newest version, says nothing about your app, and isn't counted. 
AI tools: the MCP server never checks. 
The code of both sides is in src/update.blood and updates/worker.js . 
Good to know 

No tracking. The app goes online only for requests that you or your AI tools send, for the sign-ins you set up, and for a daily update check that you can turn off. The daily check reports how many requests were sent, and nothing about them. 
Files in ~/Transfuse are plain text. A token in a header or an environment is stored as you typed it, and so are cookies , the password of a proxy and the passphrase of a client certificate . 
An address without http:// or https:// uses https , or http for this Mac. 
A body without a Content-Type header is sent as JSON if it starts with { or [ , and as plain text otherwise. 
Redirects are followed for GET, HEAD and POST. Other methods show the redirect, and so do hosts with a client certificate. 
Copy as curl leaves out the cookies and the proxy. 
A reply can be up to 256 MB. Replies that aren't text aren't shown. To open one in another app, click Save beside Copy and choose where to keep it. Save writes exactly what the server sent, also for JSON that the window lays out. 
A request body that you type can be up to 9 MB. Files can be larger. 
It has no sharing, sync or test scripts. 
How it is made 

The app's own code is Blood. It relies on three things that are not: 
The system's curl program sends the requests. Blood's own TLS is early and unaudited, so it isn't used. The address, headers and body go to curl through a pipe, so they don't show in the list of running programs. 
For WebSockets, Blood packs and unpacks the messages. A short script in src/pipe.blood carries them over the encrypted connection, in Perl on a Mac and PowerShell on Windows. On Linux, openssl and bash do it. 
gRPC works the same way, with Blood's HTTP/2 code. On Windows, PowerShell can't set up encryption for HTTP/2, so the app starts itself once more for it, with src/pipe_win.c . 
Blood's ui package draws the window. Its lowest layer is Objective-C on the Mac and C on Windows and Linux. src/window_mac.m adds the Settings menu and the double-click on a Mac, and sees when the system goes light or dark. 
Build and test 

You need Blood 0.0.25 and a Clang newer than Apple's version 16 ( anomalyco/blood#1926 ). Put it in .toolchain/ or set BLOOD_CC . 
For an app as small as the released one, also put LLVM's linker in .toolchain/bin/ , as ld64.lld . The build then also needs python3 , for tools/pack-shaders.py . Without the linker the app works the same and is about 0.4 MB larger. 
tools/bundle.sh # makes build/Transfuse.app blood test 
The live tests send real requests to a small server: 
python3 tests/server.py & TRANSFUSE_LIVE=1 blood test python3 tests/cli.py build/Transfuse.app/Contents/MacOS/transfuse # the command line python3 tests/mcp.py build/Transfuse.app/Contents/MacOS/transfuse # AI tools 
The gRPC tests need Go for their servers: 
sh tests/grpc/run.sh & TRANSFUSE_GRPC= " $PWD /tests/grpc " blood test 
The app is built without the source lines that a crash would name, because they take 0.2 MB. For a build that names them, take --strip-blame out of tools/bundle.sh . 
To build for Windows and Linux, run the Platforms workflow on GitHub and download its files. It also makes the installers, with tools/setup.nsi , tools/setup.wxs and tools/pack-linux.sh . For Linux, tools/wgpu.sh builds the graphics library with only what the app uses. 
License 

Transfuse is open source under the MIT License . Anyone can use, change, share and sell it, including companies of any size. Keep the copyright and license text with any copy. 
If you want to send a change, please open an issue first. 
Notices 

The downloads contain other people's work, listed in THIRD-PARTY-NOTICES.md . Transfuse isn't connected to Postman or to the makers of Blood. Postman is a trademark of Postman, Inc. 

About 
A 1.9 MB API client for Mac, Windows and Linux. Imports Postman and Bruno collections. No account. Written in Blood. 
Topics 
api-client blood-lang http-client postman-alternative 
Resources 
Readme 
MIT license 
Activity 

Stars 
555 stars 
Watchers 
0 watching 
Forks 
35 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages