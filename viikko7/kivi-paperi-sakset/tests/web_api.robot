*** Settings ***
Library    Process
Library    RequestsLibrary
Library    BuiltIn
Suite Setup    Start Web Application
Suite Teardown    Stop Web Application

*** Variables ***
${PROJECT_ROOT}    ${CURDIR}${/}..
${WEB_TEST_PORT}    8765
${BASE_URL}    http://127.0.0.1:${WEB_TEST_PORT}

*** Test Cases ***
Web Page And Assets Are Served
    ${page}=    GET On Session    kps    /
    Should Be Equal As Integers    ${page.status_code}    200
    Should Contain    ${page.text}    Kivi, paperi, sakset
    Should Contain    ${page.text}    Valitse pelimuoto
    ${script}=    GET On Session    kps    /static/app.js
    Should Be Equal As Integers    ${script.status_code}    200
    ${styles}=    GET On Session    kps    /static/styles.css
    Should Be Equal As Integers    ${styles.status_code}    200

Easy AI Game Uses Existing Game Logic
    ${new_game}=    Create Dictionary    mode=b
    ${started}=    POST On Session    kps    /api/new-game    json=${new_game}
    Should Be Equal As Integers    ${started.status_code}    200
    ${move}=    Create Dictionary    move=s
    ${response}=    POST On Session    kps    /api/move    json=${move}
    Should Be Equal As Integers    ${response.status_code}    200
    ${state}=    Call Method    ${response}    json
    Should Be Equal    ${state}[last_round][second_move]    p
    Should Be Equal    ${state}[last_round][result]    Sinä voitit
    Should Be Equal As Integers    ${state}[scores][first]    1
    Should Be Equal As Integers    ${state}[round_count]    1

Hard AI Game Can Be Played
    ${new_game}=    Create Dictionary    mode=c
    ${started}=    POST On Session    kps    /api/new-game    json=${new_game}
    Should Be Equal As Integers    ${started.status_code}    200
    ${move}=    Create Dictionary    move=p
    ${response}=    POST On Session    kps    /api/move    json=${move}
    Should Be Equal As Integers    ${response.status_code}    200
    ${state}=    Call Method    ${response}    json
    Should Be Equal    ${state}[last_round][second_move]    k
    Should Be Equal    ${state}[last_round][result]    Sinä voitit

Two Player Game Scores Correctly
    ${new_game}=    Create Dictionary    mode=a
    ${started}=    POST On Session    kps    /api/new-game    json=${new_game}
    Should Be Equal As Integers    ${started.status_code}    200
    ${move}=    Create Dictionary    move=k    opponent_move=s
    ${response}=    POST On Session    kps    /api/move    json=${move}
    Should Be Equal As Integers    ${response.status_code}    200
    ${state}=    Call Method    ${response}    json
    Should Be Equal    ${state}[last_round][result]    Pelaaja 1 voitti
    Should Be Equal As Integers    ${state}[scores][first]    1
    Should Be Equal As Integers    ${state}[scores][second]    0

Invalid Moves Are Rejected
    ${new_game}=    Create Dictionary    mode=a
    POST On Session    kps    /api/new-game    json=${new_game}
    ${invalid}=    Create Dictionary    move=x    opponent_move=s
    ${response}=    POST On Session    kps    /api/move    json=${invalid}    expected_status=400
    ${body}=    Call Method    ${response}    json
    Should Contain    ${body}[error]    Virheellinen
    ${missing_opponent}=    Create Dictionary    move=k
    POST On Session    kps    /api/move    json=${missing_opponent}    expected_status=400

Draws Do Not End The Match
    ${new_game}=    Create Dictionary    mode=b
    POST On Session    kps    /api/new-game    json=${new_game}
    @{draw_moves}=    Create List    p    s    k    p    s
    FOR    ${player_move}    IN    @{draw_moves}
        ${move}=    Create Dictionary    move=${player_move}
        ${response}=    POST On Session    kps    /api/move    json=${move}
        Should Be Equal As Integers    ${response.status_code}    200
        ${state}=    Call Method    ${response}    json
    END
    Should Be Equal As Integers    ${state}[scores][ties]    5
    Should Be Equal As Integers    ${state}[scores][first]    0
    Should Be Equal As Integers    ${state}[scores][second]    0
    Should Be Equal    ${state}[active]    ${True}
    Should Be Equal    ${state}[finished]    ${False}

Ten Scissors Give First Player An Instant Win
    ${new_game}=    Create Dictionary    mode=b
    POST On Session    kps    /api/new-game    json=${new_game}
    FOR    ${index}    IN RANGE    10
        ${move}=    Create Dictionary    move=s
        ${response}=    POST On Session    kps    /api/move    json=${move}
        Should Be Equal As Integers    ${response.status_code}    200
        ${state}=    Call Method    ${response}    json
    END
    Should Be Equal    ${state}[winner]    first
    Should Be Equal    ${state}[last_round][result]    Sinä voitit ottelun
    Should Be Equal As Integers    ${state}[scores][first]    4
    Should Be Equal As Integers    ${state}[scores][second]    3
    Should Be Equal    ${state}[active]    ${False}
    ${extra_move}=    Create Dictionary    move=k
    POST On Session    kps    /api/move    json=${extra_move}    expected_status=409

Ten Scissors Give Second Player An Instant Win
    ${new_game}=    Create Dictionary    mode=a
    POST On Session    kps    /api/new-game    json=${new_game}
    FOR    ${index}    IN RANGE    9
        ${draw}=    Create Dictionary    move=s    opponent_move=s
        POST On Session    kps    /api/move    json=${draw}
    END
    ${last_move}=    Create Dictionary    move=p    opponent_move=s
    ${response}=    POST On Session    kps    /api/move    json=${last_move}
    ${state}=    Call Method    ${response}    json
    Should Be Equal    ${state}[winner]    second
    Should Be Equal    ${state}[last_round][result]    Pelaaja 2 voitti ottelun
    Should Be Equal As Integers    ${state}[scores][first]    0
    Should Be Equal As Integers    ${state}[scores][second]    1
    Should Be Equal As Integers    ${state}[scores][ties]    9

Simultaneous Tenth Scissors End In A Draw
    ${new_game}=    Create Dictionary    mode=a
    POST On Session    kps    /api/new-game    json=${new_game}
    FOR    ${index}    IN RANGE    10
        ${move}=    Create Dictionary    move=s    opponent_move=s
        ${response}=    POST On Session    kps    /api/move    json=${move}
    END
    ${state}=    Call Method    ${response}    json
    Should Be Equal    ${state}[winner]    draw
    Should Be Equal    ${state}[last_round][result]    Ottelu päättyi tasapeliin
    Should Be Equal    ${state}[finished]    ${True}

Two Wins With Two Win Lead Does Not End Match
    ${new_game}=    Create Dictionary    mode=b
    POST On Session    kps    /api/new-game    json=${new_game}
    @{winning_moves}=    Create List    s    k
    FOR    ${player_move}    IN    @{winning_moves}
        ${move}=    Create Dictionary    move=${player_move}
        ${response}=    POST On Session    kps    /api/move    json=${move}
        Should Be Equal As Integers    ${response.status_code}    200
        ${state}=    Call Method    ${response}    json
    END
    Should Be Equal As Integers    ${state}[scores][first]    2
    Should Be Equal As Integers    ${state}[scores][second]    0
    Should Be Equal    ${state}[active]    ${True}
    Should Be Equal    ${state}[finished]    ${False}

First Player Continues At Three To Two And Wins At Four To Two
    ${new_game}=    Create Dictionary    mode=b
    POST On Session    kps    /api/new-game    json=${new_game}
    @{moves}=    Create List    k    p    p    s    k
    FOR    ${player_move}    IN    @{moves}
        ${move}=    Create Dictionary    move=${player_move}
        ${response}=    POST On Session    kps    /api/move    json=${move}
        Should Be Equal As Integers    ${response.status_code}    200
        ${state}=    Call Method    ${response}    json
    END
    Should Be Equal As Integers    ${state}[scores][first]    3
    Should Be Equal As Integers    ${state}[scores][second]    2
    Should Be Equal    ${state}[active]    ${True}
    Should Be Equal    ${state}[winner]    ${None}
    ${final_move}=    Create Dictionary    move=p
    ${response}=    POST On Session    kps    /api/move    json=${final_move}
    ${state}=    Call Method    ${response}    json
    Should Be Equal As Integers    ${state}[scores][first]    4
    Should Be Equal As Integers    ${state}[scores][second]    2
    Should Be Equal    ${state}[active]    ${False}
    Should Be Equal    ${state}[winner]    first
    ${extra_move}=    Create Dictionary    move=s
    POST On Session    kps    /api/move    json=${extra_move}    expected_status=409

First Player Wins At Three With Two Win Lead
    ${new_game}=    Create Dictionary    mode=b
    POST On Session    kps    /api/new-game    json=${new_game}
    @{winning_moves}=    Create List    s    k    p
    FOR    ${player_move}    IN    @{winning_moves}
        ${move}=    Create Dictionary    move=${player_move}
        ${response}=    POST On Session    kps    /api/move    json=${move}
        Should Be Equal As Integers    ${response.status_code}    200
        ${state}=    Call Method    ${response}    json
    END
    Should Be Equal As Integers    ${state}[scores][first]    3
    Should Be Equal As Integers    ${state}[scores][second]    0
    Should Be Equal    ${state}[active]    ${False}
    Should Be Equal    ${state}[winner]    first
    ${extra_move}=    Create Dictionary    move=k
    POST On Session    kps    /api/move    json=${extra_move}    expected_status=409

Second Player Wins At Three With Two Win Lead
    ${new_game}=    Create Dictionary    mode=a
    POST On Session    kps    /api/new-game    json=${new_game}
    FOR    ${index}    IN RANGE    3
        ${move}=    Create Dictionary    move=k    opponent_move=p
        ${response}=    POST On Session    kps    /api/move    json=${move}
        Should Be Equal As Integers    ${response.status_code}    200
        ${state}=    Call Method    ${response}    json
    END
    Should Be Equal As Integers    ${state}[scores][first]    0
    Should Be Equal As Integers    ${state}[scores][second]    3
    Should Be Equal    ${state}[active]    ${False}
    Should Be Equal    ${state}[finished]    ${True}
    ${extra_move}=    Create Dictionary    move=k    opponent_move=p
    POST On Session    kps    /api/move    json=${extra_move}    expected_status=409

*** Keywords ***
Start Web Application
    ${server}=    Start Process    uv    run    --project    ${PROJECT_ROOT}    python    ${PROJECT_ROOT}${/}src${/}web.py    cwd=${PROJECT_ROOT}    env:PORT=${WEB_TEST_PORT}
    Set Suite Variable    ${WEB_SERVER}    ${server}
    Create Session    kps    ${BASE_URL}    max_retries=0
    Wait Until Keyword Succeeds    15 s    1 s    Verify Web Application Is Ready

Verify Web Application Is Ready
    ${response}=    GET On Session    kps    /
    Should Be Equal As Integers    ${response.status_code}    200

Stop Web Application
    Terminate Process    ${WEB_SERVER}    kill=True
    Delete All Sessions
