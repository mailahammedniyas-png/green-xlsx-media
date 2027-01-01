# green.xlsx — Excel zero → pro (from the roadmap post)

1. Foundations — the screen · typing data · formatting · printing  ✅ (1.1.1–1.6.4)
2. Formulas basics — SUM · AVERAGE · cell references  ✅ (2.1.1–2.6.4)
3. Everyday functions — IF · SUMIFS · XLOOKUP · text & dates
4. Data analysis — charts · cleaning data · pivot tables
5. Advanced — dynamic arrays · Power Query · data model
6. Pro — dashboards · LET & LAMBDA · macros · AI

## Level 3 — Everyday functions (next)
- [ ] 3.1.1 The IF function (pass/fail, =IF(test, yes, no))
- [ ] 3.1.2 IF with AND / OR
- [ ] 3.1.3 Nested IF & IFS (grades, commission bands)
- [ ] 3.2.1 COUNTIF / COUNTIFS
- [ ] 3.2.2 SUMIF / SUMIFS (sales by item, by month)
- [ ] 3.2.3 AVERAGEIF(S)
- [ ] 3.3.1 XLOOKUP basics (find a price by code)
- [ ] 3.3.2 XLOOKUP: not found, exact vs approximate
- [ ] 3.3.3 VLOOKUP (for old files) & why XLOOKUP is better
- [ ] 3.3.4 INDEX & MATCH (two-way lookup)
- [ ] 3.3.5 Lookups + IFERROR, and lookup from another sheet
- [ ] 3.4.1 Text: LEFT, RIGHT, MID, LEN
- [ ] 3.4.2 Joining text: & and TEXTJOIN; TRIM, UPPER, PROPER
- [ ] 3.4.3 TEXT function (formatting numbers & dates in text)
- [ ] 3.5.1 Dates: TODAY, date maths, DATEDIF
- [ ] 3.5.2 EOMONTH, WEEKDAY, NETWORKDAYS
- [ ] 3.5.3 Time: hours worked, overtime, time formats
- [ ] 3.6.1 Level 3 project: shop stock & sales report (IF, SUMIFS, XLOOKUP) + skill check

Rule: before each new lesson, check this list and the roadmap so no topic is skipped; tick [x] when a lesson is made.

## Cover rule (approved Jan 1 2027) — every new reel
After the full render: `python3 builder/addcover.py in.mp4 out.mp4 "LESSON X.Y.Z" "Title<br>line2" "short italic line." <sec_from_end> 560 1240`
(pick sec_from_end so the frame shows the lesson's final result, not the comment/follow scenes; check the .cover.png, move it to covers/).
It prints the ms to use as the IG video thumbnailOffset in Buffer. Threads: same video, no offset needed.
