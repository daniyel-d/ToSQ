*** Settings ***
Documentation    Central variable definitions for the Authentication module test suite.

*** Variables ***
# ENVIRONMENT
# ======
${HOME_PAGE}                    https://www.digikala.com/
${AUTH_BASE_URL}                https://www.digikala.com/users/login/?backUrl=/

# BROWSER / UI
# ======
${BROWSER}                      chrome
${IMPLICIT_WAIT}                10s
${PAGE_LOAD_TIMEOUT}            30s


# VALID TEST CREDENTIALS
# ======
${VALID_EMAIL}                  ""             # Using a valid registered mail
${VALID_PHONE}                  ""             # Using a valid registered phone
${VALID_PASSWORD}               ""             # Use you secret here    

# NEGATIVE TEST VALUES
# ======
${UNREGISTERED_EMAIL}           ghost_nobody@example.com
${WRONG_PASSWORD}               TestWrongPassword!99

# BOUNDARY / EDGE CASE VALUES
# ======
${PASSWORD_TOO_SHORT}           Ab@1
${SPECIAL_CHAR_PASSWORD}        P@$$w0rd!#%&*^~
${PHONE_8_DIGITS}               091234567
${EMAIL_NO_AT}                  testexample.ir
${EMAIL_NO_DOMAIN}              test@
${EMAIL_NO_LOCAL}               @domain.ir
${WHITESPACE_ONLY}              ${SPACE}${SPACE}${SPACE}
${INTERNATIONAL_PHONE}          +441234567890

# PAGE LOCATORS
# ======
# ${LOCATOR_SIGNIN_REGIRSTER_BUTTON}      css:[data-cro-id="header-profile"]    #Sign_in or Entry button on the homepage
${LOCATOR_IDENTIFIER_FIELD}             id=username        
${LOCATOR_SUBMIT_BUTTON}                id=dk-login                       
${LOCATOR_PASSWORD_FIELD}               id=password
${LOCATOR_INPUT_ERROR_MSG_AUTH}         id=input-error-username
${LOCATOR_TOAST_MSG_EMAIL_ERR}          id=toast-msg