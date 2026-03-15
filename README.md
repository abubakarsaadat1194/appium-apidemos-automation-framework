# Appium ApiDemos Automation Framework (Python)

This project is a mobile automation framework built using Appium + Python + Pytest following Page Object Model (POM) architecture.

The framework automates the Android ApiDemos.apk application and demonstrates real-world mobile automation scenarios used in SDET / QA Automation projects.


## Features

- Appium + Python automation framework
- Page Object Model design
- Driver factory pattern
- Config-based setup
- Real device testing
- UiScrollable scrolling
- Swipe gestures
- Checkbox state validation
- Alert / dialog handling
- Permission handling
- Dynamic text validation
- Explicit waits
- Clean project structure


## Project Structure

    appium-apidemos-automation-framework/

    app/
        ApiDemos.apk

    config/
        config.py

    utils/
        driver_factory.py

    pages/
        base_page.py
        home_page.py
        views_page.py
        controls_page.py
        gallery_page.py
        text_page.py
        log_text_page.py
        app_page.py
        alert_page.py

    tests/
        test_views.py
        test_checkbox.py
        test_checkbox_state.py
        test_swipe.py
        test_scroll.py
        test_textbox.py
        test_alert.py

    conftest.py
    requirements.txt
    README.md
    .gitignore


## Requirements

- Python 3.10+
- Appium 1.22+
- Android SDK
- Java
- Node.js
- Real device or emulator


Install dependencies

    pip install -r requirements.txt


## Appium Setup

Start Appium server

    appium

Default URL

    http://127.0.0.1:4723/wd/hub

Check device

    adb devices


## Configuration

Edit file

    config/config.py

Example configuration

    APP_PATH = "/full/path/ApiDemos.apk"

    APPIUM_URL = "http://127.0.0.1:4723/wd/hub"

    PLATFORM_NAME = "Android"

    DEVICE_NAME = "Android"

    AUTOMATION_NAME = "UiAutomator2"

    UDID = "your_device_id"


## Run Tests

Run all tests

    pytest -v

Run single test

    pytest tests/test_swipe.py -v


## Implemented Scenarios

Navigation

- Open Views
- Open Controls
- Open Gallery
- Open Text
- Open Alert Dialogs

Checkbox validation

- Click checkbox
- Verify checked state
- Verify enabled
- Verify visible

Gestures

- Swipe images
- Swipe from element
- UiScrollable scroll

Text validation

- LogTextBox add text
- Verify dynamic text

Alerts

- OK / Cancel dialog
- Popup handling

Permissions

- autoGrantPermissions
- Manual allow button


## Framework Design

This framework follows

- Page Object Model
- Driver Factory
- Config file
- Pytest fixture
- Explicit waits
- Reusable methods

BasePage contains

- wait
- click
- type
- get_text
- is_visible


## Real Device Testing

Enable Developer Mode

Enable USB debugging

Check device

    adb devices

Set UDID in config file


## Example Test

    pytest tests/test_checkbox.py -v

Flow

    Views → Controls → Light Theme → Checkbox


## Why this project

This project demonstrates real skills required for

- SDET
- QA Automation Engineer
- Mobile Test Engineer
- Appium Automation Engineer

Includes real-world automation patterns used in production frameworks.


## Author

Abu Bakar Saadat

GitHub  
https://github.com/abubakarsaadat1194

LinkedIn  
https://linkedin.com/in/abu-bakar-saadat-b142bb103