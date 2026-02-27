*** Settings ***
Documentation    Negative & validation test scenarios for the Authentication module.
...              Verifies that some of invalid inputs, wrong credentials, and edge cases
...              are handled gracefully with appropriate error messages.
Resource         ../keywords/auth_keywords.robot

Suite Setup      Open Browser To Login Page
Suite Teardown   Close Test Browser
Test Setup       Go To    ${AUTH_BASE_URL}
Test Tags        authentication    negative

*** Test Cases ***

# ───────────────────────────────────────────────────────────────────────────
# IDENTIFIER VALIDATION — FORMAT ERRORS
# ───────────────────────────────────────────────────────────────────────────

TC-N001 - Empty Identifier Field Shows Required Error
    [Documentation]    Submitting without any identifier should show required error.
    [Tags]    validation    P1
    Clear Element Text    ${LOCATOR_IDENTIFIER_FIELD}
    Submit Identifier Form
    Error Message Should Be Visible    ${LOCATOR_INPUT_ERROR_MSG_AUTH}    لطفا این قسمت را خالی نگذارید

TC-N002 - Whitespace-Only Identifier Shows Required Error
    [Documentation]    Only spaces in identifier field should be treated as empty.
    [Tags]    validation    P1
    Enter And Submit Identifier    ${WHITESPACE_ONLY}
    Error Message Should Be Visible    ${LOCATOR_INPUT_ERROR_MSG_AUTH}    لطفا این قسمت را خالی نگذارید

TC-N003 - Email Missing Domain Shows Format Error
    [Documentation]    Identifier 'user@' is invalid and should show format error.
    [Tags]    validation    email    P1
    Enter And Submit Identifier    ${EMAIL_NO_DOMAIN}
    Error Message Should Be Visible    ${LOCATOR_INPUT_ERROR_MSG_AUTH}    شماره موبایل یا ایمیل نادرست است.

TC-N004 - Email Missing At-Sign Shows Format Error
    [Documentation]    Identifier 'testexample.ir' (no @) is invalid.
    [Tags]    validation    email    P1
    Enter And Submit Identifier    ${EMAIL_NO_AT}
    Error Message Should Be Visible    ${LOCATOR_INPUT_ERROR_MSG_AUTH}    شماره موبایل یا ایمیل نادرست است.

TC-N005 - Phone With Only 8 Digits Shows Length Error
    [Documentation]    phone must be exactly 10 digits.
    [Tags]    validation    phone    boundary    P1
    Enter And Submit Identifier    ${PHONE_8_DIGITS}
    Error Message Should Be Visible    ${LOCATOR_INPUT_ERROR_MSG_AUTH}    شماره موبایل یا ایمیل نادرست است.

TC-N006 - International Phone Format Shows Error
    [Documentation]    +44 prefix phone numbers should not be accepted as phone.
    [Tags]    validation    phone    P2
    Enter And Submit Identifier    ${INTERNATIONAL_PHONE}
    Error Message Should Be Visible    ${LOCATOR_INPUT_ERROR_MSG_AUTH}    شماره موبایل یا ایمیل نادرست است.

TC-N007 - Unregistered Email Shows Account Not Found
    [Documentation]    A correctly formatted but unregistered email shows 'not found'.
    [Tags]    account    email    P1
    Enter And Submit Identifier    ${UNREGISTERED_EMAIL}
    Error Message Should Be Visible    ${LOCATOR_TOAST_MSG_EMAIL_ERR}    حساب کاربری با مشخصات وارد شده وجود ندارد. لطفا از شماره تلفن همراه برای ساخت حساب کاربری استفاده نمایید.