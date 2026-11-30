# LeetCode 551 - Student Attendance Record I

## Problem
Given a student's attendance record, determine if the student is eligible for an attendance award.

The student must have fewer than 2 absences and must not have 3 or more consecutive late days.

## Approach
Count the number of `A` characters.
If there are 2 or more absences, return False.

Check for three consecutive `L` characters.
If found, return False.

Otherwise, return True.

## Complexity
Time: O(n)
Space: O(1)
