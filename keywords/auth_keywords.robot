*** Settings ***
Documentation    Reusable keyword library for the Authentication module.
...              Keeps test steps maintainable.
...              Any change to UI flow needs updating only here.
Library          SeleniumLibrary
Library          Collections
Library          String
Library          DateTime
Resource         ../resources/variables.robot

*** Keywords ***

# BROWSER LIFECYCLE
# ========
Open Browser To Login Page
    [Documentation]    Launches browser and navigates to the login page.
    Open Browser       ${AUTH_BASE_URL}    ${BROWSER}
    Set Browser Implicit Wait  ${IMPLICIT_WAIT}
    Maximize Browser Window
    #TODO: Will be used instead of Auth direct page
    # ${popup_present}=    Run Keyword And Return Status
    # ...    Wait Until Element Is Visible
    # ...    xpath=//div[contains(@class,'ReactModal__Content--after-open')]
    # ...    timeout=10s
    # Run Keyword If    ${popup_present}
    # ...    Click Element
    # ...    xpath=//button[.//div[text()='فعلا نه']]
    # Wait Until Element Is Visible    xpath=//a[@href='/users/login/?backUrl=/']//button[@data-cro-id='header-profile']    #xpath=//button[contains(., 'ورود')]
    # ...    timeout=15s
    # Click Element    xpath=//a[@href='/users/login/?backUrl=/']//button[@data-cro-id='header-profile']
    Wait Until Element Is Visible    ${LOCATOR_IDENTIFIER_FIELD}
    ...    timeout=${PAGE_LOAD_TIMEOUT}

Close Test Browser
    [Documentation]    Closes the browser and cleans up the session.
    Close All Browsers

# IDENTIFIER ENTRY
# ======
Enter Identifier
    [Documentation]    Types an email or phone number into the identifier field.
    [Arguments]        ${identifier}
    Input Text              ${LOCATOR_IDENTIFIER_FIELD}    ${identifier}    True

Submit Identifier Form
    [Documentation]    Clicks the submit/next button on the identifier step.
    Click Button    ${LOCATOR_SUBMIT_BUTTON}

Enter And Submit Identifier
    [Documentation]    Convenience keyword: enter identifier and submit.
    [Arguments]        ${identifier}
    Enter Identifier        ${identifier}
    Submit Identifier Form

# PASSWORD
# ======
Enter Password
    [Documentation]    Enters a password (for login or creation).
    [Arguments]        ${password}
    Wait Until Page Contains Element    ${LOCATOR_PASSWORD_FIELD}
    Clear Element Text                  ${LOCATOR_PASSWORD_FIELD}
    Input Text                          ${LOCATOR_PASSWORD_FIELD}    ${password}

Submit Password Form
    Click Button    ${LOCATOR_SUBMIT_BUTTON}

# ASSERTIONS
# ======
Error Message Should Be Visible
    [Documentation]    Asserts that an error/validation message is displayed.
    [Arguments]        ${error_locator}    ${expected_text}=${NONE}
    Wait Until Page Contains Element    ${error_locator}    timeout=5s
    Run Keyword If    '${expected_text}' != 'None'
    ...    Element Should Contain    ${error_locator}    ${expected_text}

User Should Be Redirected To Homepage
    [Documentation]    Asserts the user has successfully logged in.
    Wait Until Location Is    ${HOME_PAGE}    timeout=10s


Password Login Screen Should Be Visible
    [Documentation]    Asserts the password entry screen for returning users.
    Wait Until Page Contains Element    ${LOCATOR_PASSWORD_FIELD}    timeout=10s


# FULL FLOWS
# ======
Complete Login With Email And Password
    [Documentation]    Full happy-path login using email + existing password.
    [Arguments]        ${email}    ${password}
    Enter And Submit Identifier    ${email}
    Password Login Screen Should Be Visible
    Enter Password                 ${password}
    Submit Password Form
    User Should Be Redirected To Homepage

Complete Login With Phone And Password
    [Documentation]    Full happy-path login using phone + existing password.
    [Arguments]        ${phone}    ${password}
    Enter And Submit Identifier    ${phone}
    Password Login Screen Should Be Visible
    Enter Password                 ${password}
    Submit Password Form
    User Should Be Redirected To Homepage
    