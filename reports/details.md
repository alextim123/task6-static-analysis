# Контрольные замеры после исправлений

Эти запуски показывают значения сложности и необработанные замечания до применения списков исключений. Для измерения сложности порог временно снижен до нуля. Порог сдачи равен 7.

## flake8 src --select=CCR001 --max-cognitive-complexity=0

````text
src/ru/hse/Account.py:21:5: CCR001 Cognitive complexity is too high (6 > 0)
src/ru/hse/Account.py:37:5: CCR001 Cognitive complexity is too high (2 > 0)
src/ru/hse/Account.py:45:5: CCR001 Cognitive complexity is too high (2 > 0)
src/ru/hse/Account.py:53:5: CCR001 Cognitive complexity is too high (2 > 0)
src/ru/hse/OperationResponse.py:47:5: CCR001 Cognitive complexity is too high (5 > 0)
src/ru/hse/OperationResponse.py:59:5: CCR001 Cognitive complexity is too high (3 > 0)
src/ru/hse/OperationResponse.py:71:5: CCR001 Cognitive complexity is too high (3 > 0)
src/ru/hse/OperationResponse.py:99:5: CCR001 Cognitive complexity is too high (1 > 0)
src/ru/hse/OperationResponse.py:106:5: CCR001 Cognitive complexity is too high (4 > 0)
src/ru/hse/OperationResponse.py:116:5: CCR001 Cognitive complexity is too high (4 > 0)
src/ru/hse/client/AccountManager.py:20:5: CCR001 Cognitive complexity is too high (3 > 0)
src/ru/hse/client/AccountManager.py:31:5: CCR001 Cognitive complexity is too high (1 > 0)
src/ru/hse/client/AccountManager.py:40:5: CCR001 Cognitive complexity is too high (4 > 0)
src/ru/hse/client/AccountManager.py:59:5: CCR001 Cognitive complexity is too high (2 > 0)
src/ru/hse/client/AccountManager.py:71:5: CCR001 Cognitive complexity is too high (2 > 0)
src/ru/hse/client/AccountManager.py:90:5: CCR001 Cognitive complexity is too high (3 > 0)
src/ru/hse/client/AccountManager.py:111:5: CCR001 Cognitive complexity is too high (2 > 0)
src/ru/hse/client/AccountManager.py:127:5: CCR001 Cognitive complexity is too high (4 > 0)
src/ru/hse/client/ApiClient.py:13:5: CCR001 Cognitive complexity is too high (2 > 0)
src/ru/hse/client/ApiClient.py:47:5: CCR001 Cognitive complexity is too high (1 > 0)
src/ru/hse/client/Client.py:8:5: CCR001 Cognitive complexity is too high (3 > 0)
src/ru/hse/client/Client.py:19:5: CCR001 Cognitive complexity is too high (7 > 0)
src/ru/hse/client/Client.py:36:5: CCR001 Cognitive complexity is too high (7 > 0)
src/ru/hse/client/Client.py:54:5: CCR001 Cognitive complexity is too high (7 > 0)
src/ru/hse/client/Client.py:73:5: CCR001 Cognitive complexity is too high (3 > 0)
src/ru/hse/client/Client.py:84:5: CCR001 Cognitive complexity is too high (3 > 0)
src/ru/hse/client/Client.py:95:5: CCR001 Cognitive complexity is too high (3 > 0)

exit 1
````

## vulture src

````text
src/ru/hse/client/Client.py:7: unused class 'Client' (60% confidence)
src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence)

exit 3
````

## vulture tests

````text
tests/ru/hse/client/TestRegression.py:14: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestRegression.py:15: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestRegression.py:29: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestRegression.py:38: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestRegression.py:46: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestRegression.py:47: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestRegression.py:81: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestRegression.py:99: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerClientSystem.py:59: unused method 'setup_client' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:21: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:39: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:78: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:107: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:140: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:143: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:164: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:167: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:198: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:201: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:358: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountManagerAuth.py:361: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:37: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:74: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:119: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:149: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:150: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:186: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:227: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessAccountModuleData.py:264: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:22: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:48: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:66: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:69: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:72: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:91: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:116: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:119: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:167: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:170: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:193: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:196: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:219: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:222: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:22: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:25: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:42: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:45: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:48: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:85: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:88: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:117: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:120: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:139: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:142: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:145: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:165: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:168: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:171: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:201: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:204: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:207: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:210: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:213: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:246: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:249: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:279: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:283: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:284: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:287: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:316: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:319: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:347: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:350: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:353: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:374: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:377: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:380: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:383: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:404: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:407: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:410: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:438: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:441: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:444: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:447: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:450: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:481: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:484: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:517: unused attribute 'side_effect' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:521: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:524: unused attribute 'return_value' (60% confidence)
tests/ru/hse/client/TestServerlessClientIntegrationData.py:525: unused attribute 'return_value' (60% confidence)

exit 3
````

## bandit -r tests

````text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.13.2
Run started:2026-12-13 15:09:38.225726+00:00

Test results:
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:19:4
18	    auth.register.assert_called_once_with("user", "encoded_sample")
19	    assert account.active_session == 0
20	    assert client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:20:4
19	    assert account.active_session == 0
20	    assert client.logout(account)
21	    auth.logout.assert_called_once_with("user", 0)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:22:4
21	    auth.logout.assert_called_once_with("user", 0)
22	    assert account.active_session is None
23	    assert account.get_balance().code == Response.NOT_LOGGED

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:23:4
22	    assert account.active_session is None
23	    assert account.get_balance().code == Response.NOT_LOGGED
24	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:31:4
30	    manager = Client(auth, Mock()).get_account_manager()
31	    assert manager.login("user", "sample") is None
32	    assert not manager.active_accounts

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:32:4
31	    assert manager.login("user", "sample") is None
32	    assert not manager.active_accounts
33	    assert manager.get_exceptions()[0].response.code == Response.INCORRECT_RESPONSE

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:33:4
32	    assert not manager.active_accounts
33	    assert manager.get_exceptions()[0].response.code == Response.INCORRECT_RESPONSE
34	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:41:4
40	        Client(auth, Mock()).register("user", "sample")
41	    assert error.value.response.code == Response.ALREADY_INITIATED
42	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:50:4
49	    account = manager.login("user", "sample")
50	    assert not manager.logout(account)
51	    error = manager.get_exceptions()[0].response

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:52:4
51	    error = manager.get_exceptions()[0].response
52	    assert error.code == Response.INCORRECT_RESPONSE
53	    assert error.body.code == 99

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:53:4
52	    assert error.code == Response.INCORRECT_RESPONSE
53	    assert error.body.code == 99
54	    assert account.active_session == 7

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:54:4
53	    assert error.body.code == 99
54	    assert account.active_session == 7
55	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:60:4
59	    result = Response.from_string(Response(0, body).to_result_string())
60	    assert result.code == 0
61	    assert result.body == body

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:61:4
60	    assert result.code == 0
61	    assert result.body == body
62	    assert type(result.body) is type(body)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:62:4
61	    assert result.body == body
62	    assert type(result.body) is type(body)
63	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:67:4
66	    result = Response.from_string("4|3|5|1|text")
67	    assert str(result) == "INCORRECT RESPONCE[UNDEFINED ERROR[text]]"
68	    assert result.to_result_string() == "4|3|5|1|text"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:68:4
67	    assert str(result) == "INCORRECT RESPONCE[UNDEFINED ERROR[text]]"
68	    assert result.to_result_string() == "4|3|5|1|text"
69	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:74:4
73	    response = Response.from_string(value)
74	    assert response.code == Response.UNDEFINED_ERROR
75	    assert response.body == value

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:75:4
74	    assert response.code == Response.UNDEFINED_ERROR
75	    assert response.body == value
76	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:88:8
87	        )
88	        assert result.code == Response.NOT_LOGGED
89	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:94:8
93	        response = ApiClient("https://example.test").get_balance("user", 3)
94	        assert response.code == Response.CONNECTION_ERROR
95	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:100:8
99	        ping.return_value = Mock(is_alive=True)
100	        assert ApiClient("https://example.test").ping("example.test", 2)
101	        ping.assert_called_once_with(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:121:4
120	def test_java_number(value, wire):
121	    assert Response(0, value).to_result_string() == wire
122	    assert Response.from_string(wire).body == value

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestRegression.py:122:4
121	    assert Response(0, value).to_result_string() == wire
122	    assert Response.from_string(wire).body == value

--------------------------------------------------
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: tests/ru/hse/client/TestServerClientSystem.py:6:0
5	from pathlib import Path
6	from subprocess import PIPE, Popen, TimeoutExpired
7	from uuid import uuid4

--------------------------------------------------
>> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:40:35
39	    log = workdir / "startup.log"
40	    with log.open("wb") as output, Popen(
41	        [java, "-jar", str(jar), str(port)],
42	        cwd=workdir,
43	        stdout=output,
44	        stdin=PIPE,
45	        text=True,
46	    ) as process:
47	        try:

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:66:8
65	        account = self.client.register(login, "somePassword")
66	        assert account is not None
67	        assert type(account.active_session) is int

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:67:8
66	        assert account is not None
67	        assert type(account.active_session) is int
68	        assert self.client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:68:8
67	        assert type(account.active_session) is int
68	        assert self.client.logout(account)
69	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:73:8
72	        account = self.client.register(login, "somePassword")
73	        assert self.client.logout(account)
74	        account = self.client.login(login, "somePassword")

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:75:8
74	        account = self.client.login(login, "somePassword")
75	        assert account is not None
76	        assert type(account.active_session) is int

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:76:8
75	        assert account is not None
76	        assert type(account.active_session) is int
77	        assert self.client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:77:8
76	        assert type(account.active_session) is int
77	        assert self.client.logout(account)
78	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:81:8
80	        account = self.client.register(f"balance_{uuid4().hex}", "somePassword")
81	        assert self.client.deposit(account, 20.0) == 20.0
82	        assert self.client.withdraw(account, 7.5) == 12.5

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:82:8
81	        assert self.client.deposit(account, 20.0) == 20.0
82	        assert self.client.withdraw(account, 7.5) == 12.5
83	        assert self.client.get_balance(account) == 12.5

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:83:8
82	        assert self.client.withdraw(account, 7.5) == 12.5
83	        assert self.client.get_balance(account) == 12.5
84	        assert self.client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:84:8
83	        assert self.client.get_balance(account) == 12.5
84	        assert self.client.logout(account)

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:18:27
17	        correct_login = "user"
18	        correct_password = "somePassword"
19	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:29:8
28	
29	        assert account is not None, "Account is null after succeed login"
30	        assert account.active_session == correct_session, "Account session is incorrect"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:30:8
29	        assert account is not None, "Account is null after succeed login"
30	        assert account.active_session == correct_session, "Account session is incorrect"
31	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:31:8
30	        assert account.active_session == correct_session, "Account session is incorrect"
31	        assert (
32	            len(account_manager.get_exceptions()) == 0
33	        ), "Exceptions should be empty after successful login"
34	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:37:29
36	        correct_login = "user"
37	        incorrect_password = "wrongPassword"
38	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:53:8
52	
53	        assert (
54	            account is None
55	        ), "Account is not null after login with invalid credentials"
56	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:56:8
55	        ), "Account is not null after login with invalid credentials"
56	        assert (
57	            len(exceptions) == 1
58	        ), "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
59	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:62:12
61	            response = exc.response
62	            assert (
63	                response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
64	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
65	            assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:65:12
64	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
65	            assert (
66	                response.body is None
67	            ), "Response body is not null after incorrect credentials call of login"
68	        else:

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:75:29
74	        correct_login = "user"
75	        incorrect_password = "somePassword"
76	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:88:8
87	
88	        assert (
89	            account is None
90	        ), "Account не должен быть создан при уже существующей авторизации"
91	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:91:8
90	        ), "Account не должен быть создан при уже существующей авторизации"
91	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
92	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:92:8
91	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
92	        assert isinstance(
93	            exc, OperationException
94	        ), "Исключение должно быть типа OperationException"
95	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:95:8
94	        ), "Исключение должно быть типа OperationException"
95	        assert (
96	            exc.response.body == correct_session
97	        ), f"Session_id в ответе отличается от {correct_session}"
98	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:98:8
97	        ), f"Session_id в ответе отличается от {correct_session}"
98	        assert (
99	            exc.response.code == OperationResponse.ALREADY_LOGGED
100	        ), "Неверный код ошибки ALREADY_LOGGED"
101	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:104:29
103	        correct_login = "user"
104	        incorrect_password = "somePassword"
105	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:119:8
118	
119	        assert (
120	            account is None
121	        ), "Account is not null after already logged state from local cache for login"
122	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:122:8
121	        ), "Account is not null after already logged state from local cache for login"
122	        assert (
123	            len(exceptions) == 1
124	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
125	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125:8
124	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
125	        assert isinstance(
126	            exc, OperationException
127	        ), "Response is null after already logged state from local cache for login"
128	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:128:8
127	        ), "Response is null after already logged state from local cache for login"
128	        assert (
129	            exc.response.body == correct_session
130	        ), "Response body is equal to already logged session after already logged state from local cache for login"
131	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:131:8
130	        ), "Response body is equal to already logged session after already logged state from local cache for login"
131	        assert (
132	            exc.response.code == OperationResponse.ALREADY_LOGGED
133	        ), "Response code is not ALREADY LOGGED after already logged state from local cache for login"
134	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:137:27
136	        correct_login = "user"
137	        correct_password = "somePassword"
138	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:152:8
151	
152	        assert (
153	            logout_result is True
154	        ), "False returned after succeed call of logout on correct state and credentials"
155	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:155:8
154	        ), "False returned after succeed call of logout on correct state and credentials"
155	        assert (
156	            len(account_manager.get_exceptions()) == 0
157	        ), "Exceptions happens during succeed call of logout on correct state and credentials"
158	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:161:27
160	        correct_login = "user"
161	        correct_password = "somePassword"
162	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:177:8
176	
177	        assert (
178	            logout_result is False
179	        ), "Logout result is true for not_logged code from remote server during logout"
180	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:180:8
179	        ), "Logout result is true for not_logged code from remote server during logout"
180	        assert (
181	            len(account_manager.get_exceptions()) == 1
182	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
183	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:183:8
182	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
183	        assert (
184	            exc.response is not None
185	        ), "Response is null for not_logged code from remote server during logout"
186	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:186:8
185	        ), "Response is null for not_logged code from remote server during logout"
186	        assert (
187	            exc.response.body is None
188	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
189	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:189:8
188	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
189	        assert (
190	            exc.response.code == OperationResponse.NOT_LOGGED
191	        ), "Response code is not NOT LOGGED not_logged code from remote server during logout"
192	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:195:27
194	        correct_login = "user"
195	        correct_password = "somePassword"
196	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:212:8
211	
212	        assert (
213	            logout_result is False
214	        ), "Logout result is true for logout call with no account in cache"
215	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:215:8
214	        ), "Logout result is true for logout call with no account in cache"
215	        assert (
216	            len(account_manager.get_exceptions()) == 1
217	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
218	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:218:8
217	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
218	        assert (
219	            exc.response is not None
220	        ), "Response is null for logout call with no account in cache"
221	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:221:8
220	        ), "Response is null for logout call with no account in cache"
221	        assert (
222	            exc.response.body is None
223	        ), "Response body is not null for logout call with no account in cache"
224	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:224:8
223	        ), "Response body is not null for logout call with no account in cache"
224	        assert (
225	            exc.response.code == OperationResponse.NOT_LOGGED
226	        ), "Response code is not NOT LOGGED for logout call with no account in cache"
227	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:234:8
233	        exc = excinfo.value
234	        assert (
235	            exc is not None
236	        ), "Exception is null after account manager init with first null argument"
237	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:237:8
236	        ), "Exception is null after account manager init with first null argument"
237	        assert (
238	            exc.response is not None
239	        ), "Exception response is null after account manager init with first null argument"
240	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:240:8
239	        ), "Exception response is null after account manager init with first null argument"
240	        assert (
241	            exc.response.code == OperationResponse.NULL_ARGUMENT
242	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
243	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:243:8
242	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
243	        assert (
244	            exc.response.body is None
245	        ), "Exception response body is not null after account manager init with first null argument"
246	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:252:8
251	        exc = excinfo.value
252	        assert (
253	            exc is not None
254	        ), "Exception is null after account manager init with second null argument"
255	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:255:8
254	        ), "Exception is null after account manager init with second null argument"
255	        assert (
256	            exc.response is not None
257	        ), "Exception response is null after account manager init with second null argument"
258	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:258:8
257	        ), "Exception response is null after account manager init with second null argument"
258	        assert (
259	            exc.response.code == OperationResponse.NULL_ARGUMENT
260	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
261	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:261:8
260	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
261	        assert (
262	            exc.response.body is None
263	        ), "Exception response body is not null after account manager init with second null argument"
264	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:270:8
269	        exc = excinfo.value
270	        assert (
271	            exc is not None
272	        ), "Exception is null after account manager init with both null arguments"
273	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:273:8
272	        ), "Exception is null after account manager init with both null arguments"
273	        assert (
274	            exc.response is not None
275	        ), "Exception response is null after account manager init with both null arguments"
276	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:276:8
275	        ), "Exception response is null after account manager init with both null arguments"
276	        assert (
277	            exc.response.code == OperationResponse.NULL_ARGUMENT
278	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
279	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:279:8
278	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
279	        assert (
280	            exc.response.body is None
281	        ), "Exception response body is not null after account manager init with both null arguments"
282	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:290:8
289	
290	        assert (
291	            account is None
292	        ), "Account is not null after login call with first null argument"
293	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:293:8
292	        ), "Account is not null after login call with first null argument"
293	        assert (
294	            len(exceptions) == 1
295	        ), "There are 0 or >1 exceptions after login call with first null argument"
296	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:296:8
295	        ), "There are 0 or >1 exceptions after login call with first null argument"
296	        assert (
297	            exc.response is not None
298	        ), "Exception response is null after login call with first null argument"
299	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:299:8
298	        ), "Exception response is null after login call with first null argument"
299	        assert (
300	            exc.response.code == OperationResponse.NULL_ARGUMENT
301	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
302	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:302:8
301	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
302	        assert (
303	            exc.response.body is None
304	        ), "Exception response body is not null after login call with first null argument"
305	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:313:8
312	
313	        assert (
314	            account is None
315	        ), "Account is not null after login call with second null argument"
316	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:316:8
315	        ), "Account is not null after login call with second null argument"
316	        assert (
317	            len(exceptions) == 1
318	        ), "There are 0 or >1 exceptions after login call with second null argument"
319	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:319:8
318	        ), "There are 0 or >1 exceptions after login call with second null argument"
319	        assert (
320	            exc.response is not None
321	        ), "Exception response is null after login call with second null argument"
322	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:322:8
321	        ), "Exception response is null after login call with second null argument"
322	        assert (
323	            exc.response.code == OperationResponse.NULL_ARGUMENT
324	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
325	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:325:8
324	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
325	        assert (
326	            exc.response.body is None
327	        ), "Exception response body is not null after login call with second null argument"
328	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:336:8
335	
336	        assert (
337	            not logout_result
338	        ), "Logout result is true after logout call with null argument"
339	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:339:8
338	        ), "Logout result is true after logout call with null argument"
339	        assert (
340	            len(exceptions) == 1
341	        ), "There are 0 or >1 exceptions after logout call with null argument"
342	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:342:8
341	        ), "There are 0 or >1 exceptions after logout call with null argument"
342	        assert (
343	            exc.response is not None
344	        ), "Exception response is null after logout call with null argument"
345	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:345:8
344	        ), "Exception response is null after logout call with null argument"
345	        assert (
346	            exc.response.code == OperationResponse.NULL_ARGUMENT
347	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
348	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:348:8
347	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
348	        assert (
349	            exc.response.body is None
350	        ), "Exception response body is not null after logout call with null argument"
351	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:354:27
353	        correct_login = "user"
354	        correct_password = "somePassword"
355	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:374:8
373	
374	        assert (
375	            not logout_result
376	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
377	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:377:8
376	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
377	        assert (
378	            len(exceptions) == 1
379	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
380	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:380:8
379	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
380	        assert (
381	            exc.response is not None
382	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
383	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:383:8
382	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
383	        assert (
384	            exc.response.code == OperationResponse.INCORRECT_SESSION
385	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
386	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:386:8
385	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
386	        assert (
387	            exc.response.body is None
388	        ), "Exception response body is not null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:24:8
23	
24	        assert (
25	            response is not None
26	        ), "Deposit function return is null for connection error"
27	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:27:8
26	        ), "Deposit function return is null for connection error"
27	        assert (
28	            response.code == OperationResponse.CONNECTION_ERROR
29	        ), "Error code incorrect during deposit"
30	        assert response.body is None, "Body should be null for connection error"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:30:8
29	        ), "Error code incorrect during deposit"
30	        assert response.body is None, "Body should be null for connection error"
31	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:47:8
46	
47	        assert response is not None, "Response is null for correct deposit"
48	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:48:8
47	        assert response is not None, "Response is null for correct deposit"
48	        assert (
49	            response.code == OperationResponse.SUCCEED
50	        ), "Response code is not succeed for correct deposit"
51	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:51:8
50	        ), "Response code is not succeed for correct deposit"
51	        assert (
52	            response.body is not None
53	        ), "Response data field is null for correct deposit"
54	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:54:8
53	        ), "Response data field is null for correct deposit"
54	        assert isinstance(
55	            response.body, float
56	        ), "Response data field value has incorrect type for correct deposit"
57	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:57:8
56	        ), "Response data field value has incorrect type for correct deposit"
57	        assert math.isclose(
58	            response.body, delta_correct, rel_tol=1e-3
59	        ), "Returned balance after correct deposit is not equal to value added by deposit"
60	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:83:8
82	        code_message = OperationResponse.code_to_error_message(exception_code)
83	        assert (
84	            response is not None
85	        ), f"Response is null on deposit with system code({code_message})"
86	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:86:8
85	        ), f"Response is null on deposit with system code({code_message})"
86	        assert (
87	            response.code == exception_code
88	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
89	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:89:8
88	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
89	        assert (
90	            response.body is None
91	        ), f"Reponse data field is not null for server code where it needs to be so({code_message})"
92	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:103:8
102	
103	        assert (
104	            response is not None
105	        ), "Response is not null for withdraw on not connected account"
106	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:106:8
105	        ), "Response is not null for withdraw on not connected account"
106	        assert (
107	            response.code == OperationResponse.CONNECTION_ERROR
108	        ), "Response code is not connection error for not connected account and withdraw call"
109	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:109:8
108	        ), "Response code is not connection error for not connected account and withdraw call"
109	        assert (
110	            response.body is None
111	        ), "Response code is not null for withdraw on not connected account"
112	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:129:8
128	
129	        assert response is not None, "Response is null for too-much call on withdraw"
130	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:130:8
129	        assert response is not None, "Response is null for too-much call on withdraw"
130	        assert (
131	            response.code == OperationResponse.NO_MONEY
132	        ), "Response code is not NO_MONEY for too-much withdraw call"
133	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:133:8
132	        ), "Response code is not NO_MONEY for too-much withdraw call"
133	        assert math.isclose(
134	            response.body, init_balance, rel_tol=1e-3
135	        ), "Response data is not a start balance for NO_MONEY on too-much withdraw"
136	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:159:8
158	
159	        assert response is not None, "Response is null for correct withdraw"
160	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:160:8
159	        assert response is not None, "Response is null for correct withdraw"
160	        assert (
161	            response.code == OperationResponse.SUCCEED
162	        ), "Response code is not Succeed for correct withdraw"
163	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:163:8
162	        ), "Response code is not Succeed for correct withdraw"
163	        assert (
164	            response.body is not None
165	        ), "Response data is null when it needs to be not-null for correct withdraw"
166	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:166:8
165	        ), "Response data is null when it needs to be not-null for correct withdraw"
166	        assert isinstance(
167	            response.body, float
168	        ), "Response data type is not Double as expected for correct withdraw"
169	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:169:8
168	        ), "Response data type is not Double as expected for correct withdraw"
169	        assert math.isclose(
170	            response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3
171	        ), "Withdraw result is not equal to deposit-withdraw for correct withdraw"
172	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:194:8
193	
194	        assert (
195	            response is not None
196	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
197	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:197:8
196	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
197	        assert (
198	            response.code == exception_code
199	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
200	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:200:8
199	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
200	        assert (
201	            response.body is None
202	        ), f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
203	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:212:8
211	
212	        assert (
213	            response is not None
214	        ), "Response is null for getBalance on not connected account"
215	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:215:8
214	        ), "Response is null for getBalance on not connected account"
215	        assert (
216	            response.code == OperationResponse.CONNECTION_ERROR
217	        ), "Expected CONNECTION_ERROR but got Connection error in getBalance test"
218	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:218:8
217	        ), "Expected CONNECTION_ERROR but got Connection error in getBalance test"
218	        assert (
219	            response.body is None
220	        ), "Response data body should be None when no dataSource initialized"
221	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:237:8
236	
237	        assert response is not None, "Response is null for correct getBalance"
238	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:238:8
237	        assert response is not None, "Response is null for correct getBalance"
238	        assert (
239	            response.code == OperationResponse.SUCCEED
240	        ), "Response code is not succeed for correct getBalance"
241	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:241:8
240	        ), "Response code is not succeed for correct getBalance"
241	        assert (
242	            response.body is not None
243	        ), "Response data is null where it needs to be not null for correct getBalance"
244	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:244:8
243	        ), "Response data is null where it needs to be not null for correct getBalance"
244	        assert isinstance(
245	            response.body, float
246	        ), "Response data have incorrect type for correct getBalance"
247	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:247:8
246	        ), "Response data have incorrect type for correct getBalance"
247	        assert math.isclose(
248	            response.body, init_balance, rel_tol=1e-3
249	        ), "Response data is not equal to balance according to correct getBalance"
250	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:272:8
271	
272	        assert (
273	            response is not None
274	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
275	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:275:8
274	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
275	        assert (
276	            response.code == exception_code
277	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
278	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:278:8
277	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
278	        assert (
279	            response.body is None
280	        ), f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
281	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:287:8
286	
287	        assert (
288	            correct_login == account.get_login()
289	        ), "account login is not equal to passed throw constructor"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:19:27
18	        correct_login = "someLogin"
19	        correct_password = "somePassword"
20	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:30:8
29	
30	        assert account is not None, "Account is null after succeed login"
31	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:31:8
30	        assert account is not None, "Account is null after succeed login"
31	        assert (
32	            account.active_session == session_id
33	        ), "Active session incorrect after correct login"
34	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:45:27
44	        correct_login = "someLogin"
45	        correct_password = "somePassword"
46	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:57:8
56	
57	        assert (
58	            excinfo.value.response.code == exception_code
59	        ), "Exception code is not relevant to server answer"
60	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:63:27
62	        correct_login = "someLogin"
63	        correct_password = "somePassword"
64	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:82:8
81	
82	        assert (
83	            a is not None
84	        ), "Login - logout - login sequence needs to be succeed but it is not"
85	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:88:27
87	        correct_login = "someLogin"
88	        correct_password = "somePassword"
89	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:107:8
106	        exc = excinfo.value
107	        assert (
108	            exc.response.code == OperationResponse.ALREADY_LOGGED
109	        ), "Logout failed after succeed local login"
110	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:113:27
112	        correct_login = "someLogin"
113	        correct_password = "somePassword"
114	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:131:8
130	
131	        assert (
132	            exc is not None
133	        ), "server returned not logged logout is not resulted by non-empty exeption"
134	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:134:8
133	        ), "server returned not logged logout is not resulted by non-empty exeption"
134	        assert (
135	            exc.response is not None
136	        ), "server returned not logged logout causes null response"
137	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:137:8
136	        ), "server returned not logged logout causes null response"
137	        assert (
138	            exc.response.code == OperationResponse.NOT_LOGGED
139	        ), "server returned not logged logout causes non NOT LOGGER return code"
140	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:154:8
153	        exc = exc_info.value
154	        assert (
155	            exc is not None
156	        ), "not logged logout is not resulted by non-empty exeption"
157	        assert exc.response is not None, "not logged logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:157:8
156	        ), "not logged logout is not resulted by non-empty exeption"
157	        assert exc.response is not None, "not logged logout causes null response"
158	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:158:8
157	        assert exc.response is not None, "not logged logout causes null response"
158	        assert (
159	            exc.response.code == OperationResponse.NOT_LOGGED
160	        ), "not logged logout causes non NOT LOGGER return code"
161	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:164:27
163	        correct_login = "someLogin"
164	        correct_password = "somePassword"
165	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:179:8
178	
179	        assert result is True, "Logout not succeed but it tends to be so"
180	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:190:27
189	        correct_login = "someLogin"
190	        correct_password = "somePassword"
191	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:207:8
206	        exc = exc_info.value
207	        assert (
208	            exc.response is not None
209	        ), "Exception responce object is null after incorrect login"
210	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:210:8
209	        ), "Exception responce object is null after incorrect login"
210	        assert (
211	            exc.response.code == exception_code
212	        ), "Exception code is not relevant to server answer"
213	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:216:27
215	        correct_login = "someLogin"
216	        correct_password = "somePassword"
217	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:236:8
235	
236	        assert (
237	            exc is not None
238	        ), "second attempt logout is not resulted by non-empty exeption"
239	        assert exc.response is not None, "second attempt logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:239:8
238	        ), "second attempt logout is not resulted by non-empty exeption"
239	        assert exc.response is not None, "second attempt logout causes null response"
240	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:240:8
239	        assert exc.response is not None, "second attempt logout causes null response"
240	        assert (
241	            exc.response.code == OperationResponse.NOT_LOGGED
242	        ), "second attempt logout causes non NOT LOGGER return code"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:18:27
17	        correct_login = "someLogin"
18	        correct_password = "somePassword"
19	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:34:8
33	
34	        assert start_balance == ret_balance, "Start balance not equal to expected one"
35	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:38:27
37	        correct_login = "someLogin"
38	        correct_password = "somePassword"
39	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:64:8
63	
64	        assert (
65	            exc.response is not None
66	        ), "Exception responce is null during incorrect getBalance"
67	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:67:8
66	        ), "Exception responce is null during incorrect getBalance"
67	        assert (
68	            exc.response.code == OperationResponse.NOT_LOGGED
69	        ), "Exception code is not relevant to server answer during incorrect getBalance"
70	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:81:27
80	        correct_login = "someLogin"
81	        correct_password = "somePassword"
82	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:104:8
103	        error_message = OperationResponse.code_to_error_message(exception_code)
104	        assert (
105	            exc.response is not None
106	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
107	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:107:8
106	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
107	        assert (
108	            exc.response.code == exception_code
109	        ), f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
110	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:113:27
112	        correct_login = "someLogin"
113	        correct_password = "somePassword"
114	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:129:8
128	
129	        assert (
130	            ret_balance == delta_correct_deposit
131	        ), "returned balance after correct deposit not equal to expected one"
132	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:135:27
134	        correct_login = "someLogin"
135	        correct_password = "somePassword"
136	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:155:8
154	
155	        assert (
156	            ret_balance == delta_correct_deposit
157	        ), "getBalance after correct deposit not equal to expected one"
158	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:161:27
160	        correct_login = "someLogin"
161	        correct_password = "somePassword"
162	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:187:8
186	
187	        assert (
188	            exc.response is not None
189	        ), "Exception responce is null for exception on incorrect deposit"
190	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:190:8
189	        ), "Exception responce is null for exception on incorrect deposit"
190	        assert (
191	            exc.response.code == OperationResponse.NOT_LOGGED
192	        ), "Exception code is not relevant to server answer for exception on incorrect deposit"
193	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:196:27
195	        correct_login = "someLogin"
196	        correct_password = "somePassword"
197	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:228:8
227	
228	        assert (
229	            start_balance == balance_after
230	        ), "After not logged deposit balance was changed"
231	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:242:27
241	        correct_login = "someLogin"
242	        correct_password = "somePassword"
243	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:260:8
259	        exc = excinfo.value
260	        assert (
261	            exception_code == exc.response.code
262	        ), "Exception code is not relevant to server answer"
263	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:274:27
273	        correct_login = "someLogin"
274	        correct_password = "somePassword"
275	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:296:8
295	            Client.deposit(a, delta_correct_deposit)
296	        assert error.value.response.code == exception_code
297	        self.data_source.deposit.assert_called_once_with(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:305:8
304	
305	        assert (
306	            start_balance == balance_after_deposit
307	        ), "After unsucceed not logged deposit balance was changed"
308	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:311:27
310	        correct_login = "someLogin"
311	        correct_password = "somePassword"
312	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:330:8
329	
330	        assert (
331	            exception.response is not None
332	        ), "Response is null for no-money call of withdraw"
333	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:333:8
332	        ), "Response is null for no-money call of withdraw"
333	        assert (
334	            exception.response.code == OperationResponse.NO_MONEY
335	        ), "Return code is not NO MONEY for no-money call of withdraw"
336	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:336:8
335	        ), "Return code is not NO MONEY for no-money call of withdraw"
336	        assert (
337	            exception.response.body == initial_balance
338	        ), "Response body does not contain initial balance for no-money call of withdraw"
339	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:342:27
341	        correct_login = "someLogin"
342	        correct_password = "somePassword"
343	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:363:8
362	
363	        assert (
364	            actual_balance == deposit_amount - withdraw_amount
365	        ), "Incorrect balance after successful withdraw"
366	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:369:27
368	        correct_login = "someLogin"
369	        correct_password = "somePassword"
370	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:394:8
393	
394	        assert ret_balance == (
395	            delta_deposit - delta_withdraw
396	        ), "getBalance after correct withdraw not equal to expected one"
397	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:400:27
399	        correct_login = "someLogin"
400	        correct_password = "somePassword"
401	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:424:8
423	
424	        assert (
425	            exc.response is not None
426	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
427	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:427:8
426	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
427	        assert (
428	            exc.response.code == OperationResponse.NOT_LOGGED
429	        ), 'Exception code is not relevant to server answer after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
430	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:433:27
432	        correct_login = "someLogin"
433	        correct_password = "somePassword"
434	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:463:8
462	
463	        assert (
464	            balance_after == start_balance
465	        ), "After not logged withdraw balance was changed"
466	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:477:27
476	        correct_login = "someLogin"
477	        correct_password = "somePassword"
478	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:495:8
494	
495	        assert (
496	            exc.response is not None
497	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
498	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:498:8
497	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
498	        assert (
499	            exc.response.code == exception_code
500	        ), f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
501	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:512:27
511	        correct_login = "someLogin"
512	        correct_password = "somePassword"
513	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:540:8
539	
540	        assert (
541	            balance_after_withdraw == start_balance
542	        ), "After not logged withdraw the balance was changed"

--------------------------------------------------

Code scanned:
	Total lines of code: 1380
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 208
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 32
		High: 176
Files skipped (0):

exit 1
````

