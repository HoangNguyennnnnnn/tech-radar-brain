---
type: rss-capture
created: 2026-12-19
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/emilkowalski/sonner
---

# emilkowalski/sonner

> Nguồn: https://github.com/emilkowalski/sonner

Branches Tags 

Open more actions menu 

Latest commit 

History 
334 Commits 
334 Commits 

Folders and files 

| Name | Name | Name | Last commit message | Last commit date |
|---|---|---|---|---|
| .github/ workflows | .github/ workflows | .github/ workflows | | |
| src | src | src | | |
| test | test | test | | |
| .gitignore | .gitignore | .gitignore | | |
| .prettierrc.js | .prettierrc.js | .prettierrc.js | | |
| FUNDING.yml | FUNDING.yml | FUNDING.yml | | |
| LICENSE.md | LICENSE.md | LICENSE.md | | |
| README.md | README.md | README.md | | |
| package.json | package.json | package.json | | |
| playwright.config.ts | playwright.config.ts | playwright.config.ts | | |
| pnpm-lock.yaml | pnpm-lock.yaml | pnpm-lock.yaml | | |
| pnpm-workspace.yaml | pnpm-workspace.yaml | pnpm-workspace.yaml | | |
| tsconfig.json | tsconfig.json | tsconfig.json | | |
| turbo.json | turbo.json | turbo.json | | |
| View all files | View all files | View all files | | | 

Repository files navigation 

SolarFlow.mp4 Sonner is an opinionated toast component for React. You can read more about why and how it was built here . 
Usage 

To start using the library, install it in your project: 
npm install sonner 
Alternatively you can use the /ask-sonner skill to do it for you and help you with any other Sonner-related questions. 
npx skills add https://github.com/emilkowalski/skills --skill ask-sonner 
Add <Toaster /> to your app, it will be the place where all your toasts will be rendered.
After that you can use toast() from anywhere in your app. 
import { Toaster , toast } from 'sonner' ; // ... function App ( ) { return ( < div > < Toaster /> < button onClick = { ( ) => toast ( 'My first toast' ) } > Give me a toast </ button > </ div > ) ; } 
Documentation 

Find the full API reference in the documentation . 

About 
An opinionated toast component for React. 
sonner.emilkowal.ski 
Topics 
notifications react toast 
Resources 
Readme 
MIT license 
Activity 

Stars 
13.5k stars 
Watchers 
18 watching 
Forks 
519 forks 

Report repository 

Releases 

Sponsor this project 

Packages 

Used by 

Contributors 

Languages
