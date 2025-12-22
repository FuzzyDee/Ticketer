# Ticketer Website Test Suite - BDD Architecture

## Overview

This test suite follows **BDD (Behavior-Driven Development)** principles with clean code architecture using the **Page Object Model** pattern.

## Architecture

### Structure
```
Ticketer/
├── pages/                      # Page Object Models
│   ├── __init__.py
│   ├── base_page.py           # Base class with common methods
│   ├── home_page.py           # Home page interactions
│   ├── customer_success_page.py  # Carousel/stories
│   ├── whippet_story_page.py  # Whippet story page
│   └── login_page.py          # Login page
├── steps/                      # Step Definitions (BDD)
│   ├── __init__.py
│   └── ticketer_steps.py      # Given/When/Then steps
├── test_ticketer_bdd.py       # Main BDD test runner
└── requirements.txt
```

### Design Principles

#### 1. **Page Object Model (POM)**
- Each page is represented by a class
- Encapsulates page elements and actions
- Reusable and maintainable
- Separates test logic from page structure

#### 2. **BDD Step Definitions**
- Clear Given/When/Then structure
- Human-readable test steps
- Business-focused language
- Easy to understand by non-technical stakeholders

#### 3. **Clean Code**
- Single Responsibility Principle
- DRY (Don't Repeat Yourself)
- Meaningful names
- Proper error handling
- Comprehensive documentation

## Running Tests

### Setup
```powershell
pip install -r requirements.txt
playwright install chromium
```

### Run BDD Test
```powershell
python test_ticketer_bdd.py
```

### Run Original Test (legacy)
```powershell
python test_ticketer_website.py
```

## Test Scenario

**Feature:** Ticketer Website Navigation and Login

**Scenario:** User navigates through Ticketer website to Whippet story and attempts login

**Steps:**
1. **Given** user is on Ticketer homepage
2. **When** user accepts cookies
3. **Then** Ticketer logo should be visible
4. **When** user scrolls to Customer Success section
5. **When** user navigates to Whippet story
6. **When** user clicks 'Find out more' on Whippet
7. **Then** user should be on Whippet story page
8. **Then** Whippet heading should be visible
9. **When** user clicks login button
10. **Then** user should be on identity domain
11. **When** user enters username
12. **When** user clicks login submit button
13. **Then** password required error should appear

## Benefits of This Architecture

### Maintainability
- Changes to page structure only affect page objects
- Easy to update selectors in one place
- Clear separation of concerns

### Readability
- Tests read like natural language
- BDD steps are self-documenting
- Easy for QA and developers to collaborate

### Reusability
- Page objects can be used across multiple tests
- Step definitions can be composed in different scenarios
- Base page provides common functionality

### Scalability
- Easy to add new pages and steps
- Modular structure supports growth
- Can integrate with pytest-bdd or behave frameworks

## Future Enhancements

- Add pytest-bdd integration for Gherkin feature files
- Implement data-driven testing with fixtures
- Add parallel test execution
- Create custom assertions library
- Add test reporting with Allure or HTML reports
- Implement CI/CD integration

## Best Practices

1. **Keep page objects simple** - Only page-specific logic
2. **Use explicit waits** - Avoid hard-coded sleeps where possible
3. **Follow naming conventions** - Clear, descriptive names
4. **Handle errors gracefully** - Provide useful error messages
5. **Document complex logic** - Comments for non-obvious code
6. **Keep tests independent** - Each test should run standalone
