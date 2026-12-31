---
type: rss-capture
created: 2027-01-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://f-droid.org/packages/org.chromium.chrome.fdroid/
published: "Thu, 31 Dec 2026 07:49:12 +0000"
signal: hn 259
---

# Chromium, The open-source web browser Google Chrome is built from, is in F-Droid

> Nguồn: https://f-droid.org/packages/org.chromium.chrome.fdroid/ · 📅 Thu, 31 Dec 2026 07:49:12 +0000

Article URL: https://f-droid.org/packages/org.chromium.chrome.fdroid/ 
Comments URL: https://news.ycombinator.com/item?id=51129807 
Points: 259 
# Comments: 80

Chromium is the open-source web browser project that Google Chrome is built from. This is an unofficial build of Chromium for Android. It is not made, endorsed or supported by Google or the Chromium project: F-Droid builds it from Chromium's source code with the scripts at https://github.com/AcideFluorhydrique/chromium-fdroid. Please report problems there, not to Chromium's bug tracker. It changes only what F-Droid needs to build it from free software: * microG in place of Google Play services; features that need Google Play services may be missing or work only partly * Google Play Core, ML Kit and Impress removed * the Google libraries the build still links against replaced by empty stubs * the first-run screens (terms of service, and the usage statistics option that is on there by default) are skipped, so usage and crash reports stay off Everything else is unchanged: the same rendering engine and the same settings. Each stable release is built automatically, usually a day or two after Google releases it. Note that, like Chromium itself, it connects to Google services by default: component updates, the autofill server, and Google as the default search engine. You can change the search engine in Settings. 
Anti-Features 
This app has features you may not like. Learn more! 
This app promotes or depends entirely on a non-free network service 
Connects to Google services by default: component updates (update.googleapis.com, clients2.google.com, edgedl.me.gvt1.com, right after the first start), the list of languages Translate supports (translate.googleapis.com, at startup, also with "Offer to translate" off), the autofill server (content-autofill.googleapis.com, when filling in forms, also with autofill off), the new tab page suggestions (www.gstatic.com, and icons from the sites in the built-in list), and Google as the default search engine and new tab page (www.google.com, fonts.gstatic.com). 

Author: The Chromium Authors 
License: BSD 3-Clause "New" or "Revised" License 
Website 
Issue Tracker 
Source Code 
Changelog 
Build Metadata 
Reproducibility Status 
Versions 
Although APK downloads are available below to give you the choice, you should be aware that by installing that way you will not receive update notifications and it's a less secure way to download. We recommend that you install the F-Droid client and use that. 
Download F-Droid Version 160.0.8195.60 (819506004) suggested Added on Dec 23, 2026 
arm64-v8a 
This version requires Android 10 or newer. 
It is built and signed by F-Droid, and guaranteed to correspond to this source tarball . 
Permissions android.permission.ACCESS_ADSERVICES_ATTRIBUTION 

access approximate location only in the foreground 
This app can get your approximate location from location services while the app is in use. Location services for your device must be turned on for the app to get location. 

access precise location only in the foreground 
This app can get your precise location from location services while the app is in use. Location services for your device must be turned on for the app to get location. This may increase battery usage. 

android.permission.ACCESS_HID 

android.permission.ACCESS_LOCAL_NETWORK 

view network connections 
Allows the app to view information about network connections such as which networks exist and are connected. 

view Wi-Fi connections 
Allows the app to view information about Wi-Fi networking, such as whether Wi-Fi is enabled and name of connected Wi-Fi devices. 

pair with Bluetooth devices 
Allows the app to view the configuration of the Bluetooth on the phone, and to make and accept connections with paired devices. 

access Bluetooth settings 
Allows the app to configure the local Bluetooth phone, and to discover and pair with remote devices. 

advertise to nearby Bluetooth devices 
Allows the app to advertise to nearby Bluetooth devices 

connect to paired Bluetooth devices 
Allows the app to connect to paired Bluetooth devices 

discover and pair nearby Bluetooth devices 
Allows the app to discover and pair nearby Bluetooth devices 

take pictures and videos 
This app can take pictures and record videos using the camera while the app is in use. 

android.permission.CAPTURE_KEYBOARD 

android.permission.CREDENTIAL_MANAGER_QUERY_CANDIDATE_CREDENTIALS 

android.permission.CREDENTIAL_MANAGER_SET_ALLOWED_PROVIDERS 

android.permission.CREDENTIAL_MANAGER_SET_ORIGIN 

android.permission.DOWNLOAD_WITHOUT_NOTIFICATION 

run foreground service 
Allows the app to make use of foreground services. 

run foreground service with the type "camera" 
Allows the app to make use of foreground services with the type "camera" 

run foreground service with the type "dataSync" 
Allows the app to make use of foreground services with the type "dataSync" 

run foreground service with the type "mediaPlayback" 
Allows the app to make use of foreground services with the type "mediaPlayback" 

run foreground service with the type "mediaProjection" 
Allows the app to make use of foreground services with the type "mediaProjection" 

run foreground service with the type "microphone" 
Allows the app to make use of foreground services with the type "microphone" 

android.permission.FOREGROUND_SERVICE_SHORT_SERVICE 

find accounts on the device 
Allows the app to get the list of accounts known by the phone. This may include any accounts created by applications you have installed. 

android.permission.HAND_TRACKING 

have full network access 
Allows the app to create network sockets and use custom network protocols. The browser and other applications provide means to send data to the internet, so this permission is not required to send data to the internet. 

android.permission.MANAGE_ACCOUNTS 

change your audio settings 
Allows the app to modify global audio settings such as volume and which speaker is used for output. 

control Near Field Communication 
Allows the app to communicate with Near Field Communication (NFC) tags, cards, and readers. 

show notifications 
Allows the app to show notifications 

android.permission.POST_PROMOTED_NOTIFICATIONS 

android.permission.QUERY_ADVANCED_PROTECTION_MODE 

query all packages 
Allows an app to see all installed packages. 

read your contacts 
Allows the app to read data about your contacts stored on your phone. Apps will also have access to the accounts on your phone that have created contacts. This may include accounts created by apps you have installed. This permission allows apps to save your contact data, and malicious apps may share contact data without your knowledge. 

read the contents of your shared storage 
Allows the app to read the contents of your shared storage. 

run at startup 
Allows the app to have itself started as soon as the system has finished booting. This can make it take longer to start the phone and allow the app to slow down the overall phone by always running. 

record audio 
This app can record audio using the microphone while the app is in use. 

reorder running apps 
Allows the app to move tasks to the foreground and background. The app may do this without your input. 

android.permission.REPOSITION_SELF_WINDOWS 

request install packages 
Allows an application to request installation of packages. 

android.permission.RUN_USER_INITIATED_JOBS 

android.permission.SCENE_UNDERSTANDING_FINE 

use biometric hardware 
Allows the app to use biometric hardware for authentication 

android.permission.USE_CREDENTIALS 

use fingerprint hardware 
Allows the app to use fingerprint hardware for authentication 

android.permission.USE_LOOPBACK_INTERFACE 

android.permission.USE_PINNED_WINDOWING_LAYER 

control vibration 
Allows the app to control the vibrator. 

prevent phone from sleeping 
Allows the app to prevent the phone from going to sleep. 

modify or delete the contents of your shared storage 
Allows the app to write the contents of your shared storage. 

install shortcuts 
Allows an application to add Homescreen shortcuts without user intervention. 

com.chrome.permission.DEVICE_EXTRAS 

com.google.android.apps.now.CURRENT_ACCOUNT_ACCESS 

com.google.android.c2dm.permission.RECEIVE 

org.chromium.chrome.fdroid.TOS_ACKED 

org.chromium.chrome.fdroid.permission.C2D_MESSAGE 

org.chromium.chrome.fdroid.permission.READ_WRITE_BOOKMARK_FOLDERS 

Download APK 353 MiB PGP Signature | Build Log
