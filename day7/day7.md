# Scenario - 1

### Description
You need to write test cases for updating product details in an E-Commerce application.

### Prompt
Act as a Senior QA Testing Engineer with 5 years of experience in E-Commerce application testing. Generate test cases to update the  product details.

Cover positive, negative, and edge cases wherever applicable, such as updating product name, description, price, category, stock quantity, and product image.

Ensure that the test cases are simple, clear, understandable Include proper preconditions, numbered test steps, and specific expected results. Use unique test case IDs.

### Output Format

| Test Case ID | Title | Preconditions | Test Steps | Expected Result |
|---|---|---|---|---|

### Example

| TC-001 | Verify successful product update | Admin is logged in and the product page is open. | 1. Select a product. 2. Update the product details. 3. Click Save. | Product details are updated successfully and displayed correctly. |

**Output only the test cases in table format.**

---

# Weak Prompt → Strong Prompt

### 1. Give test data.

**Prompt:**

Generate the test data for the above information provided in the respective format given.

### 2. Find the bugs in the text.

**Prompt:**

Assume that you are an English Professor and identify the bugs in the given text, make sure everything is gramatically correct.

### 3. Summarize the bug

**Prompt:**

Summarize the bug such that it should be clear,simple and understandable by the testers in 5 bullet points.

### 4. Is this answer correct?

**Prompt:**

Verify whether the given answer is correct or not and if it is incorrect then provide the tips to rectify it.

---

# Practical Activity

## Task: re-writing weak prompt

## 01 - College Admission Chatbot

### Weak Prompt
Tell me about admission .

### Task
- Define the roles
- Provide college related information
- Define the suitable output format.

### Prompt

Now act as an college administrative officer who has an experience of 5 years involving in the whole admission process in the respective college

### Details of the College

1. Name of the college : Sri Vasavi Engineering College,Tadepalligudem
2. Courses Provided : CSE,AIML,DS,MECH,CIVIL,IT
3. Fee Structure : CSE - 79000, AIML - 60000, DS - 76000, MECH - 59000, CIVIL - 63000, IT - 790000
4. Facilities : Bus, WiFi, Hostel, Canteen

### Admission Process

1. Via Eamcet : Visit the college,provide your details ,submit the required documents and then get admission on the spot.
2. Via Management : Visit the college,provide your details ,submit the required documents,pay the fee according to the branch and then get admission on the spot.

### Output Format

Generate the results in simple and understandable english in bullet points.

---

## 02 - Customer Support Assistance

### WeakPrompt
Healp the customer with their problem

### Task
- Define Customer support role
- Specify the company's product or service context
- Define how to troubleshoot customer problems
- restrict unspported solutions
- define response structure and escalation rules

### Prompt

Now act as a Senior Customer Support Executive in a company who has 5 years of experience in handling customer problems.

### Details of the Company

1. Company Name: ABC Technologies.
2. Products/Services: Software applications, websites and technical support services.
3. Customer Issues: Login problems, account issues, payment problems and technical errors.

### Customer Support Process

1. Understand the customer's problem.
2. Ask for the required details.
3. Identify the reason for the problem.
4. Provide simple step-by-step solutions.
5. Suggest only verified solutions related to the company's services.
6. Do not provide false or unsupported information.
7. If the problem is not solved, forward it to the concerned technical team.

### Output Format

Generate the response in simple and understandable English using bullet points.

1. Problem
2. Reason
3. Solution
4. Suggestions
5. Escalation (if required).

---

# Activity on AcademyBugs.com website

## Generate test case for both login and checkout pages in the specified format and constraints

### PROMPT

Assume that you are a senior QA Engineer and now you should generate the test cases for the login page and checkout page seperately in academybug.com website,

output the results in the table format and generate 10 test cases each which should be simple,clear and undertandable.

### Response

# Test Cases for AcademyBugs.com Website

**Role:** Senior QA Engineer

**Application:** [AcademyBugs.com](https://academybugs.com/?utm_source=chatgpt.com)

**Testing Type:** Functional Testing

**Total Test Cases:** 20

The test cases are divided into two separate modules: Login Page (10 test cases) and Checkout Page (10 test cases). They include positive, negative, boundary, and validation scenarios.

## 1. Login Page – Test Cases

### Precondition
Open AcademyBugs.com, navigate to Find Bugs, and access the product login/sign-in section.

### Test Cases

| TC ID | Test Scenario | Test Steps | Expected Result |
|---|---|---|---|
| LOGIN_01 | Verify login page display | Open the login section. | Login form should be displayed properly. |
| LOGIN_02 | Login with valid credentials | Enter valid username and password. Click Sign In. | User should be logged in successfully. |
| LOGIN_03 | Login with invalid username | Enter an invalid username and valid password. Click Sign In. | Appropriate error message should be displayed. |
| LOGIN_04 | Login with invalid password | Enter a valid username and invalid password. Click Sign In. | Login should fail with an error message. |
| LOGIN_05 | Login with empty fields | Leave username and password empty. Click Sign In. | Required field validation should be displayed. |
| LOGIN_06 | Login with only username | Enter username and leave password empty. Click Sign In. | Password validation message should appear. |
| LOGIN_07 | Login with only password | Enter password and leave username empty. Click Sign In. | Username validation message should appear. |
| LOGIN_08 | Verify password masking | Enter a password in the password field. | Password characters should be hidden. |
| LOGIN_09 | Verify Forgot Password link | Click the Forgot Password link. | Password recovery page or form should open. |
| LOGIN_10 | Verify Create Account functionality | Click Create Account and enter valid registration details. | Registration should complete successfully with a confirmation message. |

## 2. Checkout Page – Test Cases

### Precondition
Open AcademyBugs.com, navigate to Find Bugs, select a product, add it to the cart, and click the Checkout button.

### Test Cases

| TC ID | Test Scenario | Test Steps | Expected Result |
|---|---|---|---|
| CHECKOUT_01 | Verify checkout page display | Add a product to the cart and click Checkout. | Checkout page should open successfully. |
| CHECKOUT_02 | Checkout with valid details | Enter valid billing and shipping details. Click Continue. | User should proceed to the next checkout step. |
| CHECKOUT_03 | Checkout with empty fields | Leave all mandatory fields empty and click Continue. | Required field validation messages should appear. |
| CHECKOUT_04 | Verify email validation | Enter an invalid email address in the billing form. | Appropriate email validation message should appear. |
| CHECKOUT_05 | Verify phone number validation | Enter an invalid phone number. | Invalid phone number should be rejected. |
| CHECKOUT_06 | Verify product details | Add a product to the cart and open Checkout. | Correct product name, quantity, and price should be displayed. |
| CHECKOUT_07 | Verify quantity update | Change the product quantity in the cart and proceed to Checkout. | Updated quantity and total price should be displayed. |
| CHECKOUT_08 | Verify total price calculation | Add multiple products to the cart and check the total. | Total amount should equal the sum of product prices and applicable charges. |
| CHECKOUT_09 | Checkout without products | Open the cart without adding any products and click Checkout. | User should be prevented from proceeding with an empty cart. |
| CHECKOUT_10 | Verify Checkout button functionality | Add a product to the cart and click the Checkout button. | Checkout page should load without freezing or becoming unresponsive. |

## 3. Test Coverage Summary

| Module | Positive Tests | Negative / Validation Tests | Total |
|---|---:|---:|---:|
| Login Page | 4 | 6 | 10 |
| Checkout Page | 6 | 4 | 10 |
| **Total** | **10** | **10** | **20** |

## 4. Important Testing Notes

These are expected results, not claims that all test cases have passed.

- AcademyBugs is a practice website containing intentionally introduced bugs.
- Its practice scenarios specifically identify a checkout button freeze when proceeding from the cart. This makes CHECKOUT_10 particularly useful for actual bug identification.
- The login-related practice scenario includes account creation through the Login for Pricing option on a product page.
- Record the actual result as Pass or Fail only after executing each test case.
- Use test credentials and dummy billing information. Do not use real payment details.

### Recommended execution status

Initially mark all 20 test cases as Not Executed. Update them after manual testing.