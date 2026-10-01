---
type: rss-capture
created: 2026-10-01
tags: [type/rss-capture, radar]
status: draft
confidence: low
source: https://github.com/ccfddl/ccf-deadlines
---

# ccfddl/ccf-deadlines

> Nguồn: https://github.com/ccfddl/ccf-deadlines

⏰ Agenticly track ccf-ranked & worldwide conference deadlines (Website, Python Cli, Wechat Applet) 
 https://ccfddl.com 
 CCF-Deadlines 
 Helping researchers track worldwide conference ddls through (agentic) collaboration. 
 
 English | 简体中文 
 🌐 Website Portal 
 Main Site 📱 Wechat Applet 
 Available Now 🌐 Tabular Portal 
 No Ladder Required 
 
 Extensions 
 PyCli Tool 
 Raycast Extension 
 SwiftBar Plugin 
 
 
 iCal Subscription 
 Chrome Extension 
 TUI App 
 
 
 Community Activity 
 
 Add/Update a conference 
 Contributions are welcomed and greatly appreciated! 
 To add or update information: 
 Fork the repo 
 Add/Update the yml file of conference/conf_type/conf_name.yml 
 Send a pull request 
 Tips: check conferences recommended or review pdf 
 Conference Entry File 
 Example file: conference/DB/sigmod.yml 
 - title: SIGMOD
 description: ACM Conference on Management of Data
 sub: DB
 rank:
 ccf: A
 core: A*
 thcpl: A
 dblp: sigmod
 confs:
 - year: 2022
 id: sigmod22
 link: http://2022.sigmod.org/
 timeline:
 - deadline: '2021-07-02 17:00:00'
 comment: 'first round'
 - deadline: '2021-09-15 17:00:00'
 comment: 'second round'
 timezone: UTC-8
 date: June 12-17, 2022
 place: Philadelphia, PA, USA Description of the fields: 
 Field name Description 
 title * Short conference name, without year, uppercase 
 description * Description, or long name, with no session 
 sub * The category that the conference is labeled by CCF. See the matching table below 
 rank * ccf * The level that the conference is ranked by CCF, e.g., A , B , C , N 
 core The level that the conference is ranked by CORE, e.g., A* , A , B , C , N 
 thcpl The level that the conference is ranked by TH-CPL, e.g., A , B , N 
 dblp * The suffix in dblp url, e.g., iccv in https://dblp.org/db/conf/iccv 
 confs year * Year the conference is happening 
 id * conference name & year, lowercase 
 link * URL to the conference home page 
 timeline * abstract_deadline Abstract deadline if applicable, optional 
 deadline * Deadline, in the format of yyyy-mm-dd hh:mm:ss or TBD 
 rebuttal_deadline Rebuttal or author-response deadline for this round, optional 
 decision_deadline Final decision deadline for this round, optional 
 comment Some comments on the conference, optional 
 timezone * Timezone of deadline, currently support UTC-12 ~ UTC+12 , AoE & PT (US Pacific Time, auto-adjusts for daylight saving) 
 date * When the main conference is happening, e.g., Mar 12-16, 2021 
 place * Where the main conference is happening, e.g., city, country 
 Fields marked with asterisk (*) are required. 
 Deadline defaults are repository conventions: when an official source gives a calendar date but no clock time, use 23:59:00 on that date. When the source does not specify a timezone, use AoE . Document these defaults in comments where appropriate; do not present them as times or zones stated by the source. A truly unpublished date remains TBD . Resolve explicit conflicting dates from reliable official evidence rather than choosing one arbitrarily. 
 The matching table: 
 sub Category name 
 DS Computer Architecture/Parallel Programming/Storage Technology 
 NW Network System 
 SC Network and System Security 
 SE Software Engineering/Operating System/Programming Language Design 
 DB Database/Data Mining/Information Retrieval 
 CT Computing Theory 
 CG Graphics 
 AI Artificial Intelligence 
 HI Computer-Human Interaction 
 MX Interdiscipline/Mixture/Emerging 
 Contribution 
 Maintained by @ccfddl collaboration. 
 License
