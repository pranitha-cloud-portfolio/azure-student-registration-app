
// Azure App Service backend URL
const API_URL = "https://sample-reg-form-epd9xdaszdgfghdy.westus3-01.azurewebsites.net";

const form = document.getElementById("registrationForm");
const result = document.getElementById("result");
const submitButton = document.getElementById("submitButton");

form.addEventListener("submit", async function(event) {

    event.preventDefault();

    result.style.display = "none";
    result.className = "result";

    const studentData = {
        studentName: document.getElementById("studentName").value.trim(),
        email: document.getElementById("email").value.trim(),
        mobile: document.getElementById("mobile").value.trim(),
        course: document.getElementById("course").value
    };

    submitButton.disabled = true;
    submitButton.textContent = "Registering...";

    try {

        const response = await fetch(`${API_URL}/register`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(studentData)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.message || "Registration failed");
        }

        result.className = "result success";

        result.innerHTML = `
            <h3>Registration Successful!</h3>
            <p><strong>Registration ID:</strong> ${data.registrationId}</p>
            <p><strong>Name:</strong> ${escapeHTML(data.student.studentName)}</p>
            <p><strong>Email:</strong> ${escapeHTML(data.student.email)}</p>
            <p><strong>Mobile:</strong> ${escapeHTML(data.student.mobile)}</p>
            <p><strong>Course:</strong> ${escapeHTML(data.student.course)}</p>
        `;

        result.style.display = "block";

    } catch (error) {

        result.className = "result error";
        result.textContent = "Error: " + error.message;
        result.style.display = "block";

    } finally {

        submitButton.disabled = false;
        submitButton.textContent = "Register Student";

    }

});

// Prevent submitted values from being interpreted as HTML.
function escapeHTML(value) {
    return String(value).replace(/[&<>"']/g, function(char) {
        return {
            "&": "&amp;",
            "<": "&lt;",
            ">": "&gt;",
            '"': "&quot;",
            "'": "&#039;"
        }[char];
    });
}
