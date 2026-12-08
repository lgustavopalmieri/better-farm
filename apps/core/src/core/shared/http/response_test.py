import json

from core.shared.http.response import fail, ok


def test_ok_wraps_data_and_omits_error_message():
    response = ok({"x": 1}, status=201)

    assert response.status_code == 201
    assert json.loads(response.body) == {"error": False, "data": {"x": 1}}


def test_fail_sets_error_message_and_omits_data():
    response = fail("email already registered", status=409)

    assert response.status_code == 409
    assert json.loads(response.body) == {"error": True, "errorMessage": "email already registered"}
