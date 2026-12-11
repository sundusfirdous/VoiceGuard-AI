package tests;

import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.Test;

import static io.restassured.RestAssured.*;
import static org.hamcrest.Matchers.*;

public class BookingApiTest {

    @BeforeAll
    static void setup() {
        baseURI = "http://127.0.0.1:8000";
    }

    @Test
    void shouldCreateAppointmentSuccessfully() {

        String requestBody = """
        {
            "customer_name": "Ayesha Khan",
            "email": "ayesha.khan26@gmail.com",
            "appointment_date": "2027-01-18",
            "appointment_time": "10:30 AM"
        }
        """;

        given()
            .contentType("application/json")
            .body(requestBody)
        .when()
            .post("/appointments")
        .then()
            .statusCode(200)
            .body("customer_name", equalTo("Ayesha Khan"))
            .body("email", equalTo("ayesha.khan26@gmail.com"))
            .body("status", equalTo("confirmed"));
    }

    @Test
    void shouldRejectDuplicateAppointmentSlot() {

        String requestBody = """
        {
            "customer_name": "Nadia Khan",
            "email": "nadia.khan@gmail.com",
            "appointment_date": "2027-01-19",
            "appointment_time": "11:00 AM"
        }
        """;

        // First booking
        given()
            .contentType("application/json")
            .body(requestBody)
        .when()
            .post("/appointments")
        .then()
            .statusCode(200);

        // Same slot again
        given()
            .contentType("application/json")
            .body(requestBody)
        .when()
            .post("/appointments")
        .then()
            .statusCode(409)
            .body("detail", equalTo(
                "This appointment slot is already booked"
            ));
    }

    @Test
    void shouldRejectInvalidEmail() {

        String requestBody = """
        {
            "customer_name": "Test User",
            "email": "invalid-email",
            "appointment_date": "2027-01-20",
            "appointment_time": "12:00 PM"
        }
        """;

        given()
            .contentType("application/json")
            .body(requestBody)
        .when()
            .post("/appointments")
        .then()
            .statusCode(422);
    }

    @Test
    void shouldRejectMissingEmail() {

        String requestBody = """
        {
            "customer_name": "Test User",
            "appointment_date": "2027-01-21",
            "appointment_time": "01:00 PM"
        }
        """;

        given()
            .contentType("application/json")
            .body(requestBody)
        .when()
            .post("/appointments")
        .then()
            .statusCode(422);
    }
}