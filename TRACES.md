# Study Session Tracker — Program Traces

## Trace 1: Three Logged Sessions Across Two Subjects

Assume the following three sessions are logged:

| Session | Subject | Duration |
|---|---|---:|
| 1 | Mathematics | 60 minutes |
| 2 | English | 30 minutes |
| 3 | Mathematics | 45 minutes |

### Step-by-step calculation

1. The first Mathematics session adds 60 minutes to the Mathematics total.
2. The English session adds 30 minutes to the English total.
3. The second Mathematics session adds another 45 minutes to Mathematics.

### Final summary

| Subject | Total minutes |
|---|---:|
| Mathematics | 105 |
| English | 30 |

**Total study time: 135 minutes.**

The summary is sorted from most-studied to least-studied subject.

## Trace 2: Fresh File With Zero Sessions

Assume the CSV file has been created with its header row, but no study sessions have been recorded.

1. The summary function opens the CSV file.
2. The CSV reader finds no data rows.
3. The totals dictionary remains empty.
4. The program checks whether the dictionary contains any subjects.
5. Since there are no records, the program displays:

`No study sessions recorded yet.`

The program returns without crashing or displaying incorrect totals.