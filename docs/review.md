# Saved AI review and design decisions

## 02 | Implementation
The first design built an immutable summary and an internal record. The simpler version uses two plain classes. Event stores one roster. Registry looks up events and applies the rules. The menu converts the public results into messages. add_event returns the ID, list_available returns (ID, title, free) rows, and register and cancel return a free-seat count. This keeps formatting out of the rules.

## 03 | Code review
Accepted. In revision 2da5f13, register and cancel both called _text(name, "Student name").casefold(). The same conversion in two places could change on just one path. Use student_key in both. Test “ Ali  Khan ”, “ali khan” and “ALI KHAN” together.

Rejected. Returning the actual Event objects would shorten list_available but let a caller change event.students or see names. Return only ID, title and free seats. Check that changing the returned list cannot alter a booking.

Scope. Each event owns its set. A name can book two events. Two people with the same normalised name cannot share one event, and a name cannot prove identity. This supervised exercise uses no real student information. A deployed system would need authenticated university IDs.

## 07 | Construction review
The initial menu loop repeated print and input, selected an action and handled errors. Radon rated it B (6). Extract handle_choice and keep one input site in run. The menu now has one place to handle a rejected action. The complexity log checks the result. Only a test can show whether the menu still works.
