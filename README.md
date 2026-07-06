# SauceDemo Automated Testing with Selenium

This project is an automated web testing script developed using **Python**, **Selenium WebDriver**, and **ChromeDriver Manager**. It performs functional and performance testing on the SauceDemo website.

## Features

- Automated browser launching with Google Chrome
- Login validation
- Product management
- Shopping cart testing
- Checkout process testing
- Logout testing
- Basic performance testing (response time)

## Test Coverage

### Functional Test Cases

| Test ID | Description |
|---------|-------------|
| TC01 | Login with valid credentials |
| TC02 | Login with incorrect password |
| TC03 | Login with incorrect username |
| TC04 | Login with empty username |
| TC05 | Login with empty password |
| TC06 | Add Backpack to cart |
| TC07 | Remove Backpack from cart |
| TC08 | Add multiple products to cart |
| TC09 | Verify inventory page loads successfully |
| TC10 | Sort products |
| TC11 | Open shopping cart |
| TC12 | Verify cart badge updates |
| TC13 | Complete checkout process |
| TC14 | Verify product appears in cart |
| TC15 | Logout successfully |

### Performance Test Cases

| Test ID | Description |
|---------|-------------|
| TC16 | Measure login response time |
| TC17 | Measure inventory page loading time |
| TC18 | Measure add-to-cart response time |
| TC19 | Measure shopping cart loading time |
| TC20 | Measure checkout page loading time |

## Technologies Used

- Python 3
- Selenium WebDriver
- ChromeDriver Manager
- Google Chrome

## Project Structure

```
.
├── SW.py
└── README.md
```

## Installation

Clone the repository

```bash
git clone https://github.com/your-username/your-repository.git
cd your-repository
```

Install dependencies

```bash
pip install selenium webdriver-manager
```

## Run the Test

```bash
python SW.py
```

or

```bash
py SW.py
```

## Expected Output

```
TC01 PASS
TC02 PASS
...
TC20 PASS

===== TEST FINISHED =====
```

## Website Under Test

https://www.saucedemo.com

## Author

**Pattarawan Yotbandasak**