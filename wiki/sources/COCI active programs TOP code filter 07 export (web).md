---
title: COCI active programs TOP code filter 07 export (web)
type: source
created: 2026-12-07
updated: 2026-12-07
source_count: 1
tags: [A, E, community-colleges, cccco, curriculum, programs, information-technology, artificial-intelligence-programs, dataset]
elements: [A, E]
origin: web
tier: primary
citable: yes
url: https://coci2.ccctechcenter.org/programs/excel?status_filter=Active&program_goal_filter=&award_filter=&top_code_filter=07&sub_award_filter=&cip_code_filter=&title_filter=
rehost: no
---

# COCI active programs TOP code filter 07 export (web)

## Citation

California Community Colleges Chancellor's Office (CCCCO). Program export from COCI (coci2.ccctechcenter.org), status "Active", TOP code filter "07". CSV file, no date in the file. https://coci2.ccctechcenter.org/programs/excel?status_filter=Active&program_goal_filter=&award_filter=&top_code_filter=07&sub_award_filter=&cip_code_filter=&title_filter=. Cached copy: `.cache/web/2026-12-07 COCI active programs TOP code filter 07 export.md`. Fetched 2026-12-07. Read 2026-12-07.

## Bottom line

- The export lists 2,044 active community college programs at 118 colleges. It has one row for each program award, with college, title, Taxonomy of Programs (TOP) code, Classification of Instructional Programs (CIP) code, goal and award.
- The "07" filter matches any TOP code that contains "07", not only the 07 codes for information technology. 1,301 rows have a TOP code that starts with "07", at 116 colleges.
- 39 rows have "Artificial Intelligence" in the title, at 21 colleges.

## Background

COCI is the CCCCO program site at coci2.ccctechcenter.org. The file does not spell out the name. This file is its program list, downloaded with the filters in the address above. The counts on this page come from simple counts of the CSV rows (2,045 lines with the header). They describe the file as fetched on 2026-12-07.

## Key claims

- Header row, word for word: `COLLEGE,"CONTROL NUMBER",TITLE,"TOP CODE","CIP CODE",GOAL,AWARD,"SUB AWARD","APPROVED DATE","CERT UNITS","MAJOR UNITS",STATUS` (row 1)
- First data row: `ALAMEDA,01111,"CIS: Computer Information Systems","0702.00* Computer Information Systems",,"C - CTE","A.A. Degree",,,,,Active` (row 2)
- An artificial intelligence row: `"MIRA COSTA",43720,"Artificial Intelligence","0701.00* Information Technology, General","11.0102 Artificial Intelligence","C - CTE","Certificate of Achievement requiring 16S/24Q to fewer than 30S/45Q units",,,25.00-25.00/25.00-25.00,,Active`
- A row outside information technology: `"AMERICAN RIVER",14463,Acting,"1007.00 Dramatic Arts","50.0501 Drama and Dramatics/Theatre Arts, General","T - Transfer","Certificate of Achievement requiring 16S/24Q to fewer than 30S/45Q units",,2008-01-01,17.00-17.00/17.00-17.00,0.00-0.00/0.00-0.00,Active`
- Counts by TOP code, largest first: "0702.00* Computer Information Systems" 222; "1007.00 Dramatic Arts" 213; "0708.10* Computer Networking" 200; "0708.00* Computer Infrastructure and Support" 167; "0707.10* Computer Programming" 166. Next are "0706.00 Computer Science (Transfer)" 139 and "2207.00 Political Science" 135.
- Counts by GOAL: "C - CTE" 1,392; "T - Transfer" 347; "O - Local" 281; "CT - Career Technical Education (CTE) and Transfer" 15. Nine rows have a blank goal (" - ").
- Counts by AWARD, largest: "Certificate of Achievement requiring 16S/24Q to fewer than 30S/45Q units" 544; "A.S. Degree" 412; "Noncredit program" 202. Two rows are "Baccalaureate of Science (B.S.) Degree."
- The 39 artificial intelligence rows have TOP codes in the 07 group, most often "0799.00* Other Information Technology" (16 rows). Examples are "Applied Artificial Intelligence" at De Anza (four awards) and "Artificial Intelligence" at Coastline, Mira Costa, Chaffey and Foothill.

## Evidence and method

An official data export of program records. Every row has STATUS "Active". 221 rows have no CIP code, and 878 rows have no approved date. Approved dates in the file run from 1947-01-01 to 2026-11-18. The cached Markdown copy turns the CSV into one table.

## Limits

- The file gives no enrolment, completions or employment for any program.
- The "07" filter returns 743 rows with TOP codes outside the 07 group, for example drama, political science, cosmetology and hospitality. Only the 1,301 rows that start with "07" are in the information technology group.
- A title search for "Artificial Intelligence" misses programs that teach AI under another name, for example machine learning or data science titles without those words.
- The file gives no date. The counts are for the file as fetched.
