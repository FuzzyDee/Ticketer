# Ticketer Website Automated Test

## Setup Instructions

### 1. Install Python Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Install Playwright Browsers
```powershell
playwright install chromium
```

## Running the Test

Execute the test script:
```powershell
python test_ticketer_website.py
```

## Test Coverage

This automated test script performs the following actions:

a) Loads ticketer.com/en
b) Accepts the cookies prompt
c) Asserts that the Ticketer logo is visible in the top left corner
d) Scrolls to the "Customer Success" section
e) Clicks the Right Arrow until the "Whippet" Tap On/Tap Off story is displayed
f) Clicks "Find out more" on the Whippet story
g) Asserts navigation to ticketer.com/customer-success-stories/whippet-bus-and-ticketer/
h) Asserts that "Increasing Whippet's passenger numbers" text appears
i) Clicks the login button in the top right corner
j) Asserts navigation to identity.ticketer.ork.uk domain
k) Enters 'Test' into the Username field
l) Clicks the "Log in" button
m) Asserts that the error "The Password field is required." appears

## Features

- Runs with visible browser (headless=False) so you can see the automation
- Includes proper waits and timeouts for stability
- Takes screenshots on test failure for debugging
- Detailed console output for each test step
- Proper error handling and assertions

## Notes

- The test runs with `slow_mo=500` to make actions visible
- Browser stays open for 3 seconds after completion to view final state
- If any assertion fails, a screenshot is saved as `test_failure_screenshot.png`
