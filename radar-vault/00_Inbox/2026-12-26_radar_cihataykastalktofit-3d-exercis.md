---
type: rss-capture
created: 2026-12-26
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/cihataykas/talktofit-3d-exercises
published: "2026-12-23T12:08:43Z"
signal: stars 654
---

# cihataykas/talktofit-3d-exercises

> Nguồn: https://github.com/cihataykas/talktofit-3d-exercises · 📅 2026-12-23T12:08:43Z

⭐ 654 (repo tạo 2026-12-23) · Python — 680 exercises in 3D on a male and a female body, with players for the web, iPhone and Android.

Branches Tags 

Open more actions menu 

Latest commit 

History 
1 Commit 
1 Commit 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| android | android | android | | |
| data | data | data | | |
| docs | docs | docs | | |
| motions | motions | motions | | |
| swift | swift | swift | | |
| tools | tools | tools | | |
| web | web | web | | |
| .gitignore | .gitignore | .gitignore | | |
| CONTRIBUTING.md | CONTRIBUTING.md | CONTRIBUTING.md | | |
| LICENSE | LICENSE | LICENSE | | |
| PROVENANCE.md | PROVENANCE.md | PROVENANCE.md | | |
| Package.swift | Package.swift | Package.swift | | |
| README.md | README.md | README.md | | |
| eslint.config.js | eslint.config.js | eslint.config.js | | |
| package-lock.json | package-lock.json | package-lock.json | | |
| package.json | package.json | package.json | | |
| tsconfig.json | tsconfig.json | tsconfig.json | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

TalktoFit 3D Exercises 

680 exercises in 3D, on a male and a female body, with players for the web, iPhone and Android. 
Try it in your browser 

Turn the body, slow it down, look at one muscle, or switch between the correct form and two or three common mistakes while it moves. There are no videos: every exercise is a small motion file, about 160 KB, drawn live. 
Every movement is written as code , without videos or motion capture. PROVENANCE.md says where each part comes from. Made for TalktoFit , a workout app for iPhone. 
Türkçe: Erkek ve kadın modelde 680 egzersiz, web, iPhone ve Android oynatıcılarıyla. Modeli döndürebilir, yavaşlatabilir, tek bir kası gösterebilir, doğru form ile sık yapılan hata arasında geçebilirsin. Video yoktur, her hareket canlı çizilir. 
Run it 

You need Node.js 22 or newer. 
npm install
npm run dev 
The files take about 300 MB. 
Use it on the web 

Copy web/src/player into your project, install three , and put the data folder on your server. 
import { ExercisePlayer } from './player' const player = new ExercisePlayer ( canvas , { data : '/data' } ) await player . load ( 'barbell-bench-press' , 'female' , [ 1 , 0.4 , 0.4 ] ) player . speed = 0.5 player . select ( 1 ) // only the first muscle player . compare ( { id : 'flare' , region : 'elbows' } ) // show a mistake player . compare ( { id : 'flare' , region : 'elbows' } , false ) // the same view with good form player . compare ( null ) // back to the whole body 
The numbers in load are the share of each muscle in catalog.json . 
Use it in an iPhone app 

Add https://github.com/cihataykas/talktofit-3d-exercises as a Swift package, from version 2.0.0. It needs iOS 18. Then add the data folder to your app as a folder, so that its structure is kept. 
import ExercisePlayer let library = ExerciseLibrary ( folder : Bundle . main . resourceURL ! . appending ( path : " data " ) ) let exercises = try library . exercises ( ) ExercisePlayer ( exercises [ 0 ] , sex : . female , library : library , theme : . dark ) 
Pass mistake: exercise.mistakes[0] to show a mistake, and wrong: false for the good form at the same place. ExercisePlayerView is the same player for UIKit. swift/Example is a small app with all exercises: open Example.xcodeproj and press Run. 
You do not have to ship everything. A clip needs its own file, its rig, its skin and its equipment. docs/FORMAT.md explains the files. 
Use it in an Android app 

It needs Android 12 and OpenGL ES 3, and no 3D library. Download exercise-player.aar from the latest release into libs and add it to your app, which has to use Jetpack Compose. Then copy the data folder into src/main/assets . 
// build.gradle.kts dependencies { implementation(files( " libs/exercise-player.aar " )) } 
val library = ExerciseLibrary (context.assets, " data " ) val exercises = library.exercises() // reads a file, so not on the main thread ExercisePlayer (exercises[ 0 ], library, Modifier .fillMaxSize(), sex = ExerciseSex . FEMALE , theme = ExerciseTheme . DARK ) 
ExercisePlayerView is the same player without Compose. android/example is a small app with all exercises: open the android folder in Android Studio and press Run. 
The graphics card moves the body, so the processor has little to do. The speed has only been measured in the emulator so far, not on a real phone. 
How it works 

data/ the exercises
motions/ the code that makes the movements
tools/gym3d/ brings the gym machines into data/equipment
web/src/player/ the web player, only needs three.js
web/src/main.ts the page with the list
swift/Sources/ExercisePlayer the Swift player, only needs RealityKit
swift/Example/ an example app for iPhone
android/player/ the Android player, only needs OpenGL ES
android/example/ an example app for Android 
npm run check runs the linter, the tests and a production build. The tests play every exercise and every mistake on both bodies. The Swift tests do the same on a Mac, without a simulator: 
xcodebuild test -scheme talktofit-3d-exercises -destination ' platform=macOS,variant=Mac Catalyst ' -configuration Release ENABLE_TESTABILITY=YES 
And the Android tests, also without a device. connectedDebugAndroidTest checks the graphics card of a phone or an emulator: 
cd android && ./gradlew :player:testDebugUnitTest 
On GitHub the Swift and Android tests only try every 20th exercise, so run them on your computer before you open a pull request. 
Versions 

Version 2 starts with a new history. All exercises were made again from scratch, and the versions before it were taken down. 
Every pull request that is merged into main becomes a version by itself: the Release workflow works out the number and makes a tag and a GitHub release . The Swift package and the Android player use the same number. The same workflow puts the web player on GitHub Pages . 
The number comes from the title of the pull request: feat: … raises the middle number, feat!: … the first one, and everything else the last one. 
Known limits 

The movements are calculated from key poses, not recorded from a person. Fast lifts look a little soft, and the changes between the steps of a burpee or a get-up a little mechanical. 
In some exercises the body sinks into a pad, the floor or itself by a few centimetres. 
The feet have no toe joint. 
The muscle colours show which muscles work and roughly how hard. They are not measurements. 
This is not medical advice. 
Contribute 

Read CONTRIBUTING.md . 
License 

MIT , for the players, the exercises and the body models. Use it for anything, also in a commercial product. 
The gym machines and benches ( data/equipment/gym-* ) come from gym3d , also MIT, by devteamdrew. If you ship them, their license text has to come along, for example on the licenses page of your app. 
The TalktoFit name and logo are not part of the license. 
Made by Cihat, @cihataykas on X . 

About 
680 exercises in 3D on a male and a female body, with players for the web, iPhone and Android. 
cihataykas.github.io/talktofit-3d-exercises/ 
Resources 
Readme 
MIT license 
Contributing 
Contributing 
Activity 

Stars 
654 stars 
Watchers 
2 watching 
Forks 
90 forks 

Report repository 

Releases 

Packages 

Contributors 

Languages
