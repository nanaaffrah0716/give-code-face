# CS111 Assignment: Give Your Code a Face

### 1. Student Information

- **Name:** Afia Affrah Frimpong
- **Cohort:** 2030A
- **Course:** CS111 – Introduction to Computing
- **Selected Brief:** Mobile Money Fee Calculator

---

### 2. Project Description

The Mobile Money Fee Calculator is a simple Python program that calculates transaction fees for mobile money transfers in Ghanaian Cedis (GH₵).

The program accepts a transfer amount from the user, applies a transaction fee based on the amount entered, and calculates the total amount payable.

It uses conditional statements and logical operators to determine the appropriate transaction fee. It also checks for invalid inputs, such as zero or negative amounts.

### 3. Fee Structure

The calculator uses the following fee structure:

| Transfer Amount | Transaction Fee |
|---|---|
| GH₵1 – GH₵1,000 | 1% |
| Above GH₵1,000 | 1.5% |

Amounts that are zero or negative are rejected with an error message.

### 4. How to Run the Python Program

1. Download or clone this GitHub repository.
2. Open the project folder in Thonny or another Python editor.
3. Open the file named `main.py`.
4. Run the program.
5. Enter a transfer amount when prompted.

The program displays the transfer amount, transaction fee and total amount payable.

### 5. Live Web Application

**Platform Used:** Lovable

**Website Link:** https://ghana-cedi-fee-compass.lovable.app/

The web application provides a graphical interface for the Mobile Money Fee Calculator. Users can enter a transfer amount, calculate the transaction fee and view the total amount payable.

The website was developed using Lovable to transform the original Python program into a user-friendly web interface.

### 6. Testing and Results

The Python program and Lovable web application were tested using five different inputs. These included normal inputs, boundary values and invalid inputs.

#### Comparison of Python and Web Application Results

| Test | Input | Python Result | Web App Result |
|---|---:|---|---|
| 1 | -50 | Invalid amount | Invalid |
| 2 | 0 | Invalid amount | Invalid |
| 3 | 500 | GH₵505.00 | GH₵505.00 |
| 4 | 1,000 | GH₵1,010.00 | GH₵1,010.00 |
| 5 | 1,001 | GH₵1,016.015 | GH₵1,016.02 |

#### Testing Observation

Both the Python program and the web application produced matching results for all five tests in terms of input validation and final payable amounts, except for a minor decimal formatting difference in Test 5.

For an input of GH₵1,001, the Python program displayed GH₵1,016.015, while the web application displayed GH₵1,016.02. This occurred because the web application rounded the result to two decimal places. The difference was in the presentation of the result rather than the underlying fee calculation.

### 7. Reflection

**1. Which parts of your Python code can you still recognise in the app, and which disappeared or changed?**

I could recognise the fee calculations, conditional statements and input validation in the web application. However, the Python input and print statements were replaced with input fields, buttons and displayed results.

**2. Did the app ever give a different answer from your Python? What caused it, and how did you find out?**

Yes. For GH₵1,001, the website displayed GH₵1,016.02 instead of GH₵1,016.015. I discovered this by testing the same amount in both programs. The difference was caused by rounding to two decimal places.

**3. What did the AI add that you didn't ask for? Was any of it wrong or unnecessary?**

Lovable added visual design elements to make the calculator more user-friendly. These included the styled interface and transaction summary. They improved the presentation without changing the main purpose of the calculator.

**4. Who could actually use this app, and what would you need to change before giving it to them?**

Mobile money users could use this application to estimate their transfer fees. Before wider use, I would need to verify the fee rates against actual provider charges and ensure the calculations are reliable.

---

### 8. Project Files

The GitHub repository contains the following files:

- `main.py` – Original Python program.
- `plan.md` – Program pseudocode or flowchart.
- `README.md` – Project description, testing results and reflection.
- `AI_USE.md` – Record of AI prompts used.
- `screenshots/` – Screenshots of the completed web application.

