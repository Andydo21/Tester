# 3.8 UC08: Edit Candidate Information

## 3.8.1 Overview

| Attribute | Details |
| :--- | :--- |
| **ID and Name** | Edit Candidate Information |
| **Description** | This use case allows users to edit a candidate profile in the system. |
| **Actor** | Recruiter, Manager, Admin |
| **Trigger** | User clicks "Edit" icon in each action row of the Candidate list |
| **Pre-condition** | User has logged into the system as Recruiter, Manager, or Admin |
| **Post-condition** | System displays the Edit Candidate Information screen |

---

## 3.8.2 Flow of Events

### 3.8.2.1 Basic Flow

| Step | Description |
| :---: | :--- |
| **1** | User logs into the system successfully. |
| **2** | User clicks "Candidate" on the horizontal left menu bar; system displays the candidate list. |
| **3** | User clicks the "Edit" icon in the action column of the Candidate list. |
| **4** | System displays the Edit Candidate Profile Information screen. |

### 3.8.2.2 Alternative Flow

| Step | Description |
| :---: | :--- |
| **1** | User logs into the system successfully. |
| **2** | User clicks "Candidate" on the horizontal left menu bar; system displays the candidate list. |
| **3** | User clicks the "View" icon in the action column of the Candidate list. |
| **4** | System displays Candidate Information Details. |
| **5** | User clicks on the "Edit" button in the Candidate Information screen. |
| **6** | System displays the Edit Candidate Profile Information screen. |

---

## 3.8.3 Mock-up Screen

**URL:** `https://system.example.com/edit-candidate`  
**User:** `user_hr` (HR Department)

### Screen Representation:

```text
====================================================================================================
Candidate > Candidate Information > Edit Candidate Information
====================================================================================================

I. Personal Information
----------------------------------------------------------------------------------------------------
Full name *    : [ Candidate Name                     ]    Email *   : [ candidate.email@example.com ]
D.O.B          : [ 01/01/1990                       📅 ]    Address   : [ Type an address...          ]
Phone number   : [ Type a number...                   ]    Gender *  : [ Select Gender             v ]

II. Professional Information
----------------------------------------------------------------------------------------------------
CV attachment  : [ CV-Candidate-File.pdf            📎 ]    Status *  : [ Open                      v ]
Position *     : [ Solution Architect               v ]    Years of  : [ 5                       ▲▼ ]
Skills *       : [ Java x ] [ Nodejs x ] [ System Design x ] Experience
Recruiter *    : [ recruiter_user_01                v ]    Highest   : [ Master Degree             v ]
                 [Assign me]                               Level *
                                                           Note      : [ N/A                         ]

====================================================================================================
                                        [ Submit ]   [ Cancel ]
====================================================================================================
```

*Figure 3.8.3: Edit Candidate Profile Information Screen*

---

## 3.8.4 Screen Description

### 3.8.4.1 Edit Candidate Profile Information Screen

| REF | Field Name | Control Type | Data Type | Description |
| :---: | :--- | :--- | :--- | :--- |
| **1** | Name of module | Label | N/A | Display "Candidate" |
| **2** | Name of sub-module | Breadcrumb | N/A | - Display "Candidate list" if user navigated from candidate list screen<br>- Display "View Candidate information" if user navigated from candidate information screen |
| **3** | Name of function | Label | N/A | Display "Edit candidate information" |
| **4** | Section title | Label | N/A | Display "Personal information" |
| **5** | Full name | Textbox | Text | Display data entered by user, allow to edit |
| **6** | Email | Textbox | Text | Display data entered by user, allow to edit |
| **7** | Gender | Combo-box | Text | Display data entered by user, allow to edit |
| **8** | D.O.B | Icon with textbox | Date time | Display data entered by user, allow to edit |
| **9** | Address | Textbox | Text | Display data entered by user, allow to edit |
| **10** | Phone number | Textbox | Number | Display data entered by user, allow to edit |
| **11** | Section title | Label | N/A | Display "Professional information" |
| **12** | CV Attachment | Textbox with file attachment | N/A | Display data entered by user, allow to edit |
| **13** | Status | Label | Text | Display status and do not allow to edit |
| **14** | Current position | Combo-box | Text | Display data entered by user, allow to edit |
| **15** | Skills | Combo-box | Text | Display data entered by user, allow to edit |
| **16** | Years of experience | Text box | Number | Display data entered by user, allow to edit |
| **17** | Highest level | Combo-box | Text | Display data entered by user, allow to edit |
| **18** | Recruiter | Combo-box | Text | Display data entered by user, allow to edit |
| **19** | Assign me | Button link | Icon | Display data entered by user, allow to edit |
| **20** | Note | Textbox | Text | Display data entered by user, allow to edit |
| **21** | Submit | Button | N/A | When user clicks on "Submit", system updates candidate information and returns to Candidate list screen with updated information.<br>- **If failed:** Show error message `ME013`: *"Failed to update change"*<br>- **If succeeded:** Show success message `ME014`: *"Change has been successfully updated"* |
| **22** | Cancel | Button | N/A | When clicked, return to previous screen. |

---

## 3.8.5 Business Rules

| Business Rule ID | Business Rule Description |
| :--- | :--- |
| **BRL-8-01** | User has to fill in all required fields. If not, show error message `ME002`: *"Required field"*. |
| **BRL-8-02** | Status will not be editable by the user. System will automatically change the status once the interview schedule or the offer is updated. Refer to `BRL-5-05` in `UC05`. |
