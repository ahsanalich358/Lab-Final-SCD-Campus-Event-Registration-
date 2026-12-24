# Campus Event Registration

## 01 | Requirements extraction and verification

The actors are a student and an administrator. Their action verbs are view, register, cancel and add. The objects are events and bookings. Task 2 supplies four rejection rules. The two quality targets below make the scenario measurable.

| ID | Type | Rule | Basis | Check |
|---|---|---|---|---|
| F1 | Functional | An admin can add a titled event with positive capacity. | Scenario + input rule | Add Tech Talk with 1 seat. Read back ID 1 in a fresh registry. |
| F2 | Functional | List events with free seats and show ID, title and seats left. | Scenario + interpretation | Fill the event. It disappears from the available list. |
| F3 | Functional | A valid booking uses one seat. | Scenario | Book Ali in a two-seat event. One seat remains. |
| F4 | Functional | Cancel an existing booking and free one seat. | Scenario | Cancel Ali. The free count rises by one. |
| F5 | Functional | Reject an empty or all-space name. | Task 2.7 | Try spaces. The free count stays the same. |
| F6 | Functional | Reject a malformed or unknown ID. | Task 2.7 | Try abc at the menu and 999 in a fresh registry. |
| F7 | Functional | Reject a second booking by the same name for one event. | Task 2.7 + identity assumption | With space left, try Ali then ALI. The second attempt fails. |
| F8 | Functional | Reject a new student when the event is full. | Task 2.7 | Try Sara after Ali takes the only seat. |
| Q1 | Non-functional | Show a specific reason and return to the menu for each of four invalid attempts. | Clear feedback | Check all four messages and the next menu prompt in one run. |
| Q2 | Non-functional | Keep event rules independent of console input and output. | Task 2.8 | Exercise all four methods with no console reads or writes. |

## Measurable rewrites

- Validate input. Reject 4 out of 4 attempts (blank, unknown ID, duplicate and full). After each failure compare seats and check that the original student can still cancel.
- Give clear feedback. Each of the four attempts must produce its own reason once, then a new menu prompt without a traceback. Check the captured terminal text.

## Ambiguity and correction

Should full events remain visible for cancellation? List only events with space. Keep a full event in the registry and let the student cancel using the ID printed at registration. One seat follows 1 available -> 0 available -> 1 available.

AI candidate rejected: automatic email receipts. The brief asks for feedback and provides no email address. A confirmation with the event ID and seats left meets that need without collecting contact details.

## Prioritised backlog

| Priority | Story | Reason or scope |
|---|---|---|
| Must | As an admin, I want to add an event so students can book it. | The university needs to offer events. |
| Must | As a student, I want to see open events so I can choose an ID. | I need to know where seats remain. |
| Must | As a student, I want to book one seat so I can attend. | This is the main service. |
| Must | As a student, I want to cancel so someone else can attend. | Cancellation must release a seat. |
| Must | As a student, I want bad names and IDs rejected so I can correct them. | Invalid input must leave records intact. |
| Must | As an organiser, I want duplicate and excess bookings blocked so seats stay fair. | Both limits are explicit in Task 2. |
| Must | As a student, I want a specific result so I know what to do next. | The brief requires clear feedback. |
| Should | As a student, I want my event ID repeated so I can cancel later. | Included in the confirmation. |
| Could | As a student, I want to filter by title to find an event faster. | Optional for a larger list. |
| Won't | As a student, I want email receipts for my records. | Outside this prototype. |

## Plan

First define the event and seat rules. Next connect the menu and review how names are matched. Then run the normal cases and the supplied defect experiment. Finally check cancellation at capacity, review access and documentation, and replay both revisions through the push workflow.
