document.addEventListener("DOMContentLoaded", async function () {

    const token = localStorage.getItem("token");

    if (!token) {

        window.location.href = "/login_page";

        return;

    }

    const courseContainer =

        document.getElementById("courseContainer");

    const params = new URLSearchParams(window.location.search);

    const courseId = params.get("id");

    if (!courseId) {

        courseContainer.innerHTML =

            "<p>Course ID is missing.</p>";

        return;

    }

    try {

        const response = await fetch(

            `/api/courses/${courseId}`,

            {

                method: "GET",

                headers: {

                    "Authorization": "Bearer " + token

                }

            }

        );

        const data = await response.json();

        if (!response.ok) {

            courseContainer.innerHTML =

                `<p>${data.message || "Unable to load course."}</p>`;

            return;

        }

        const course = data.course || data;

        courseContainer.innerHTML = `
<div class="card">
<h2>${course.title}</h2>
<p>
<strong>Instructor:</strong>

                    ${course.instructor || "Not provided"}
</p>
<p>
<strong>Description:</strong>

                    ${course.description || "Not provided"}
</p>
<p>
<strong>Required Skills:</strong>

                    ${course.skill_requirements || "Not provided"}
</p>
</div>

        `;

    } catch (error) {

        console.error("COURSE DETAILS ERROR:", error);

        courseContainer.innerHTML =

            "<p>Server connection error.</p>";

    }


    const logoutBtn =

        document.getElementById("logoutBtn");

    if (logoutBtn) {

        logoutBtn.addEventListener(

            "click",

            function () {

                localStorage.removeItem("token");

                window.location.href =

                    "/login_page";

            }

        );

    }

});
 