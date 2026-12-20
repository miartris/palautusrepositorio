*** Settings ***
Library    KpsRobotLibrary.py
Suite Setup    Start Local Server
Suite Teardown    Stop Local Server

*** Test Cases ***
Player One Wins At Three To One
    Start Game    pelaajat
    Play Rounds    eka    2
    Play Rounds    toka    1
    Play Rounds    eka    1
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    Pelaaja 1 voitti pelin
    Should Not Contain    ${page}    action="/move"
    ${score}=    Get Score    eka
    Should Be Equal As Integers    ${score}    3

Player Two Wins At Three To One
    Start Game    pelaajat
    Play Rounds    toka    2
    Play Rounds    eka    1
    Play Rounds    toka    1
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    Pelaaja 2 voitti pelin
    Should Not Contain    ${page}    action="/move"
    ${score}=    Get Score    toka
    Should Be Equal As Integers    ${score}    3

Player Wins Against Basic AI At Three To One
    Start Game    tekoaly
    Play Rounds    pelaaja    2
    Play Rounds    tekoaly    1
    Play Rounds    pelaaja    1
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    Sinä voitit pelin
    Should Not Contain    ${page}    action="/move"
    ${score}=    Get Score    eka
    Should Be Equal As Integers    ${score}    3

Basic AI Wins At Three To One
    Start Game    tekoaly
    Play Rounds    tekoaly    2
    Play Rounds    pelaaja    1
    Play Rounds    tekoaly    1
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    Tietokone voitti pelin
    Should Not Contain    ${page}    action="/move"
    ${score}=    Get Score    toka
    Should Be Equal As Integers    ${score}    3

Player Wins Against Improved AI At Three To One
    Start Game    parempi
    Play Rounds    pelaaja    2
    Play Rounds    tekoaly    1
    Play Rounds    pelaaja    1
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    Sinä voitit pelin
    Should Not Contain    ${page}    action="/move"
    ${score}=    Get Score    eka
    Should Be Equal As Integers    ${score}    3

Improved AI Wins At Three To One
    Start Game    parempi
    Play Rounds    tekoaly    2
    Play Rounds    pelaaja    1
    Play Rounds    tekoaly    1
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    Tietokone voitti pelin
    Should Not Contain    ${page}    action="/move"
    ${score}=    Get Score    toka
    Should Be Equal As Integers    ${score}    3

Player Versus Player Continues At Three To Two
    Start Game    pelaajat
    Play Rounds    eka    1
    Play Rounds    toka    1
    Play Rounds    eka    1
    Play Rounds    toka    1
    Play Rounds    eka    1
    ${page}=    Get Game Page
    Should Not Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    action="/move"
    Play Rounds    eka    1
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    ${score}=    Get Score    eka
    Should Be Equal As Integers    ${score}    4

Basic AI Match Continues At Three To Two
    Start Game    tekoaly
    Play Rounds    pelaaja    1
    Play Rounds    tekoaly    1
    Play Rounds    pelaaja    1
    Play Rounds    tekoaly    1
    Play Rounds    pelaaja    1
    ${page}=    Get Game Page
    Should Not Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    action="/move"
    Play Rounds    pelaaja    1
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    ${score}=    Get Score    eka
    Should Be Equal As Integers    ${score}    4

Improved AI Match Continues At Three To Two
    Start Game    parempi
    Play Rounds    tekoaly    1
    Play Rounds    pelaaja    1
    Play Rounds    tekoaly    1
    Play Rounds    pelaaja    1
    Play Rounds    tekoaly    1
    ${page}=    Get Game Page
    Should Not Contain    ${page}    id="victory-screen"
    Should Contain    ${page}    action="/move"
    Play Rounds    tekoaly    1
    ${page}=    Attempt Move After Victory
    Should Contain    ${page}    id="victory-screen"
    ${score}=    Get Score    toka
    Should Be Equal As Integers    ${score}    4
