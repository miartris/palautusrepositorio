*** Settings ***
Library    KpsRobotLibrary.py

*** Test Cases ***
Player One Wins Player Versus Player
    Start Game    pelaajat
    Win Five Rounds    eka
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    Pelaaja 1 voitti pelin
    Should Not Contain    ${page}    action="/move"
    ${score}=    Get Score    eka
    Should Be Equal As Integers    ${score}    5

Player Two Wins Player Versus Player
    Start Game    pelaajat
    Win Five Rounds    toka
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    Pelaaja 2 voitti pelin
    Should Not Contain    ${page}    action="/move"
    ${score}=    Get Score    toka
    Should Be Equal As Integers    ${score}    5

Player Wins Against Basic AI
    Start Game    tekoaly
    Win Five Rounds    pelaaja
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    Sinä voitit pelin
    Should Not Contain    ${page}    action="/move"
    ${score}=    Get Score    eka
    Should Be Equal As Integers    ${score}    5

Basic AI Wins
    Start Game    tekoaly
    Win Five Rounds    tekoaly
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    Tietokone voitti pelin
    Should Not Contain    ${page}    action="/move"
    ${score}=    Get Score    toka
    Should Be Equal As Integers    ${score}    5

Player Wins Against Improved AI
    Start Game    parempi
    Win Five Rounds    pelaaja
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    Sinä voitit pelin
    Should Not Contain    ${page}    action="/move"
    ${score}=    Get Score    eka
    Should Be Equal As Integers    ${score}    5

Improved AI Wins
    Start Game    parempi
    Win Five Rounds    tekoaly
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    Tietokone voitti pelin
    Should Not Contain    ${page}    action="/move"
    ${score}=    Get Score    toka
    Should Be Equal As Integers    ${score}    5
