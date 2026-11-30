LOGIN_DATA = {
    "valid_user": {
        "email": "fadilsastromidjojo1@gmail.com",
        "password": "fadil12345",
    },
    "invalid_user": {
        "email": "fadilsastromidjojo123@gmail.com",
        "password": "fadil123454321",
    },
    "invalid_without_email": {
        "email": "",
        "password": "fadil123454321",
    },
    "invalid_without_password": {
        "email": "fadilsastromidjojo1@gmail.com",
        "password": "",
    }
}

EXPECTED_DATA = {
    "airport_id": "KIX",
    "type": "airport",
    "name": "Kansai International Airport",
    "country": "Japan",
    "city": "Osaka",
    "iata": "KIX",
    "icao": "RJBB",
    "latitude": "34.427299",
    "longtitude": "135.244003",
    "altitude": 26,
    "timezone": "Asia/Tokyo"
}

PAYLOAD_DATA = {
    "create_favorite_airport": {
        "airport_id": "KIX",
        "note": "testing coba kasih notes"
    },

    "create_favorite_airport_for_fixture": {
        "airport_id": "THU",
        "note": "testing coba untuk fixtures"
    },

    "distance_airport": {
        "from": "HLP",
        "to": "NRT"
    },

    "distance_airport_invalid_data": {
        "from": "HLO",
        "to": "NRY"
    },

    "update_data_airport": {
        "note": "sudah di update lagi nih"
    },
}