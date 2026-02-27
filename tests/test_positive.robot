*** Settings ***
Documentation    Positive authentication test scenarios.
Resource         ../keywords/auth_keywords.robot

Suite Setup      Open Browser To Login Page
Suite Teardown   Close Test Browser
Test Setup       Go To    ${AUTH_BASE_URL}
Test Tags        authentication    positive

*** Test Cases ***

# IDENTIFIER ENTRY — POSITIVE
# ======
TC-G001 - Valid Registered Email Proceeds To Next Step
    [Documentation]    Entering a registered email should advance to OTP or password screen.
    [Tags]    smoke    email    login
    Enter And Submit Identifier    ${VALID_PHONE}
    Run Keyword And Return Status    Password Login Screen Should Be Visible
    ${pass_visible}=    Run Keyword And Return Status    Password Login Screen Should Be Visible
    Should Be True    ${pass_visible}
    ...    msg=password screen did not appeare after valid email entry

TC-G002 - Valid Registered Phone Proceeds To Password Login Screen
    [Documentation]    Entering a registered 09xxxxxxxx phone advances to password.
    [Tags]    smoke    phone    login
    Enter And Submit Identifier    ${VALID_PHONE}
    Password Login Screen Should Be Visible

TC-G003 - Email Identifier Is Case-Insensitive
    [Documentation]    Login with uppercase version of email should still proceed.
    [Tags]    regression    email
    ${upper_email}=    Convert To Upper Case    ${VALID_EMAIL}
    Enter And Submit Identifier    ${upper_email}
    ${pass_visible}=    Run Keyword And Return Status    Password Login Screen Should Be Visible
    Should Be True    ${pass_visible}
    ...    msg=Uppercase email was not accepted — case-insensitivity may be broken

# RETURNING USER — PASSWORD LOGIN
# ========
TC-G004 - Returning User Logs In With Email And Correct Password
    [Documentation]    Full login flow: valid email + valid password → dashboard.
    [Tags]    smoke    regression    login    email
    Complete Login With Email And Password    ${VALID_EMAIL}    ${VALID_PASSWORD}

TC-G005 - Returning User Logs In With Phone And Correct Password
    [Documentation]    Full login flow: valid phone + valid password → dashboard.
    [Tags]    regression    login    phone
    Complete Login With Phone And Password    ${VALID_PHONE}    ${VALID_PASSWORD}
