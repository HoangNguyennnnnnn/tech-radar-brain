---
type: rss-capture
created: 2026-12-17
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/
published: "Wed, 16 Dec 2026 19:19:40 +0000"
---

# Tapping Don't Allow did not stop an app from accessing camera in iOS

> Nguồn: https://dbg.re/posts/cve-2026-86990-cmcapture-camera-permission-bypass/ · 📅 Wed, 16 Dec 2026 19:19:40 +0000

Contents 

Tapping Don't Allow did not stop an app from receiving live camera frames. The PoC app sent the source Token of a camera source made for Apple's Measure app, and the camera daemon used Measure's permission instead. The PoC app is sandboxed, has no special entitlements, and its own permission read denied the whole time. 1 
or step through it yourself 
The PoC app has not asked for the camera yet. The user taps Don't Allow at the camera prompt. The PoC app's camera permission is now denied. The PoC app opens Measure, then returns a moment later. The PoC app shows live camera frames. Its permission still reads denied. 
Illustration of the PoC app. Photo by Kelly Sikkema on Unsplash. 
Each source ( Fig Capture Source ) stores its owner's audit token and the owner's camera permission. The daemon resolved the source Token against every app's sources and never checked that the sending app was the owner. 
The PoC app 
Camera daemon One source list for all apps 
1 Asks for a new ProprietaryDefaults source (type 4) This needs no camera permission. The new source gets sourceToken A. 

278791028 A 
2 Opens Measure Measure gets its camera sources. Every sourceToken taken while Measure is open lies between A and B. 

4 Tries each sourceToken between A and B 
278791029 
trying… no frames 
278791030 
trying… live frames A camera source made for Measure. The answer stored on it is allowed. 
278791031 
not tried 
278791032 
not tried 
3 Comes back and asks for another The new source gets sourceToken B. 

278791033 B 

The sourceTokens are from the recorded run below. 
Apple fixed CVE-2026-86990 on 26 October 2026 in iOS and iPadOS 27.2, 26.7.2 and 18.7.11, macOS 27.2 and 26.7.2, and visionOS 27.2. 
The lookup takes only the source Token 
Fig Capture Source Server Copy Source For Token , in Apple's private CMCapture framework, finds the source for a given source Token . Its only caller, -[Fig Capture Source Configuration init With XPCEncoding:] , decodes the source Token field and passes it straight in. Here is the lookup in iPadOS 27.2 beta 3 ( 24B5099f ). 2 

| 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 | // FigCaptureSourceServerCopySourceForToken, 24B5099f __int64 __fastcall FigCaptureSourceServerCopySourceForToken ( int a1 ) { ... // lock the list while ( 1 ) { v8 = MEMORY [ 0x1B8120510 ]( sSourceList , v6 ); // next source in the list ... // read its sourceToken if ( * ( _QWORD * ) v31 ) { v15 = MEMORY [ 0x1B8010FB0 ](); // the source's sourceToken MEMORY [ 0x1B8124FA0 ](); if ( v15 == HIDWORD ( v23 ) ) // same as the sourceToken asked for? break ; } ... } v16 = MEMORY [ 0x1B8120950 ]( v8 ); // retain and return that source ... } |
|---|---| 

The source Token is the only input. The global list sSource List holds the sources of every app, Apple's included, and the function returns the first match. 
Permission is stored on the source 
The daemon checks the owner's camera permission with the owner's 32-byte audit token 3 and stores the answer on each source it hands out. 

| 1 2 3 4 5 6 7 8 9 10 11 12 13 | ; __captureSourceServer_handleCopySourcesMessage_block_invoke, 24B5099f 0 x 1 b04 85350 LDUR Q0 , [X19 ,# 0x28 ] ; the asking app's audit token, the owner of these sources 0 x 1 b04 85354 LDUR Q1 , [X19 ,# 0x38 ] ... 0 x 1 b04 85360 BL _FigCaptureClientHasAccessToCamera 0 x 1 b04 85364 MOV X21 , X0 ; the answer ... 0 x 1 b04 85378 LDR X0 , [X19 ,# 0x20 ] ; the sources handed to the app ... 0 x 1 b04 85380 BL 0 x1 B80155D0 ; next source ... 0 x 1 b04 85394 MOV X1 , X21 0 x 1 b04 85398 BL _FigVideoCaptureSourceSetClientProcessHasAccessToCamera ; store the answer on the source |
|---|---| 

Activating a source hands its stored answer to the camera. 
; FigCaptureSourceActivate, 24B5099f 0 x 1 b04 34344 LDR X0 , [X21 ,# 0xA0 ] ; the source's camera device 0 x 1 b04 34348 LDRB W1 , [X21 ,# 0x100 ] ; the answer stored on the source 0 x 1 b04 3434c BL _BWFigVideoCaptureDeviceSetClientProcessHasAccessToCamera 
The video stream turns frames black when the stored answer is no ( fig Video Capture Stream_blacken Frame If Necessary , 0x1b054cd1c ). The sending app is not checked, so the PoC app gets live frames from one of Measure's sources. 

Green is the sending app, which gets the frames. Red is the app whose permission is used. Nothing compares the two. 
Finding Measure's source Token 
New camera, microphone and ProprietaryDefaults sources all take their source Token s from one counter that goes up by one per source. 
To read the counter, an app asks for a new ProprietaryDefaults source (type 4) with Fig Capture Source Remote Copy Capture Sources(4) and reads that source's source Token . This needs no camera permission. 
The PoC app reads the counter, opens Measure, and reads the counter again. Measure's camera sources got source Token s in between. The PoC app tries each source Token in between until one gives live frames. 
The PoC app writes the source Token it wants into the session configuration AVFoundation builds. 
AVFoundation also checks the permission inside the app. -[AVCapture Device Input init With Device: error:] fails a denied app with AVError Application Is Not Authorized To Use Device (-11852). 4 The PoC app gets past this check in its own process. 
This recorded run, on iPadOS 27.0 beta 5 ( 24A5408d ), starts with Measure closed. … marks omitted lines. 

| 1 2 3 4 5 6 7 8 9 10 11 | CAMTOKEN COUNTER A=278791028 B=278791033 age=4.0s foreignBatch=4 … CAMTOKEN DISCOVERY testing candidate index=0 token=278791029 once … CAMTOKEN DISCOVERY candidate index=0 token=278791029 result=no frames CAMTOKEN DISCOVERY testing candidate index=1 token=278791030 once CAMTOKEN --- EXACT CONTINUOUS controlled token 278791030 — camera TCC = DENIED CAMTOKEN rewrite sourceToken 278791035 -> 278791030 (was int64) … CAMTOKEN EXACT CONTINUOUS token=278791030 frames=20 mean=81.87 max=161 lit=84.18% rewrites=1 observed=278791030 < < < NON-BLACK >>> |
|---|---| 

With its own source Token , the PoC app gets black frames ( mean=0.00, max=0, lit=0.00% ), so getting past the in-app check alone gives it nothing. 
No camera indicator 
On the test iPad, the green camera indicator showed while Measure was on screen and went off when the PoC app returned, though frames kept coming. 5 In the recording below, from a later run on the same build ( 24A5408d ), Control Center shows no camera indicator while the PoC app keeps receiving the live camera frames. 
Screen recording from the test iPad. 
The fix 
In the 27.2 release ( 24B119 ), the lookup at 0x1b076760c also takes the sending app's audit token and returns only a source that app owns. 

| 1 2 3 4 5 6 7 8 9 10 11 12 13 14 | // FigCaptureSourceServerCopySourceForToken, 24B115 RC (same logic in 24B119) if ( v17 == a1 ) // sourceToken matches { memset ( v35 , 0 , sizeof ( v35 )); FigCaptureSourceGetClientAuditToken ( v35 , v10 , 0 ); // owner v36 [ 0 ] = v35 [ 0 ]; v36 [ 1 ] = v35 [ 1 ]; * ( _OWORD * ) v34 = * a2 ; // sending app * ( _OWORD * ) & v34 [ 16 ] = a2 [ 1 ]; if ( ( FigCaptureAuditTokensAreEqual ( v36 , v34 ) & 1 ) != 0 ) ... // same app: return the source ... // " < < < < FigCaptureSourceServer >>>> %s: Found matching FigCaptureSource %p for // token %d but audit token does not match!" } |
|---|---| 

Another app's source Token now fails like one that does not exist. Betas 3 and 4 lack this check. The RC and the release have it. 
Disclosure 
2026-08-15 reported 
PoC app and report 
The report included the PoC app's Xcode project. 
iPadOS 27.0 beta 5 24A5408d 

2026-10-26 fixed 
Fixed and credited 
Apple listed the bug under CoreMedia, with the impact “A malicious app may be able to access the camera without user permission,” in the advisories for iOS 27.2 , iOS 26.7.2 , iOS 18.7.11 , macOS 27.2 , macOS 26.7.2 and visionOS 27.2 . 
iOS 27.2 
iOS 26.7.2 
iOS 18.7.11 
macOS 27.2 
macOS 26.7.2 
visionOS 27.2 

2026-12-10 bounty 
Bounty awarded 
The report qualified for the Apple Security Bounty. 
$20,000 

2026-12-15 published 
Disclosure 

Apple's Requesting authorization to capture and save media covers this permission. An app asks with request Access For Media Type: completion Handler: . After Don't Allow , authorization Status For Media Type: returns AVAuthorization Status Denied . ↩︎ 

Every address in this post comes from one of these four arm64e CMCapture images, split out of the dyld shared cache with Xcode's dsc_extractor . 

| Build | Release | IPSW |
|---|---|---|
| 24B5099f | 27.2 beta 3 | iPad14,8 |
| 24B5110a | 27.2 beta 4 | iPad14,8 |
| 24B115 | 27.2 RC | iPad14,8 |
| 24B119 | 27.2 | iPhone16,2 | 

↩︎ 
audit_token_t is defined in XNU's osfmk/ mach/ message. h as eight unsigned int values. ↩︎ 

Apple documents authorization Status For Media Type: , init With Device: error: and AVError Application Is Not Authorized To Use Device , which is -11852 in the iOS 27.2 SDK's AVError. h . In AVFCapture ( 24B5099f ), init With Device: error: calls -[AVCapture Device Input _authorized To Use Device And Request If Necessary:] , which accepts authorized, asks when undetermined, and refuses the rest. ↩︎ 

Apple's iPad User Guide says a green indicator appears whenever an app uses the camera, and the top of Control Center shows when an app has recently used it. ↩︎
