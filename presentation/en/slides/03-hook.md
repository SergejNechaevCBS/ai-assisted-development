<!-- sources: none — synthetic case for this session -->
<!-- header: "Act 2 · The Hero's Journey" -->

# The case: after delivery, the item disappears from the report

![w:1100 Before delivery, item 0010 has 10 open; 4 delivered; after delivery the row is gone, although 6 are still waiting. Where the row gets lost: in data selection, in the open-quantity calculation or in the ALV row filter](assets/03-hook-case.svg)

<!--
Now from the general to one specific report that we'll carry through the whole talk. Let me say up front: the screen and the numbers are made up for this talk. It's a mock-up, not a customer system. But you'll recognise the style.

[Left.] In the warehouse, someone opens the old ALV report "open for delivery". Item 0010 shows ten units. [Arrow.] Four get shipped. [Right, pause.] They open the report again, and the row is gone. Not a zero in the column: the row itself is missing. The business writes: "I expected to see the open quantity, and the item vanished altogether." The warehouse no longer sees that six units are waiting to go out.

[Bottom.] Where does it get lost? Maybe the item isn't selected from the database. Maybe the open quantity is calculated wrong. Or maybe the filter before output cuts it off. Where would you set your first breakpoint? [Pause for answers from the audience.] All three versions produce the same symptom; you can't tell them apart from the screen.

We'll walk the whole talk with this one row: find where it gets lost, confirm it in the debugger, pin it down with a test and bring it back through an API. And on this row we'll see where AI shortens the path and where it adds work.
-->
