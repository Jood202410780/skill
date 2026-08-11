document.addEventListener("DOMContentLoaded", function () {

    const coursesContainer =

        document.getElementById("coursesContainer");

    const searchInput =

        document.getElementById("searchInput");

    const skillFilter =

        document.getElementById("skillFilter");

    const instructorFilter =

        document.getElementById("instructorFilter");

    const sortSelect =

        document.getElementById("sortSelect");

    const searchButton =

        document.getElementById("searchButton");

    async function loadCourses() {

        try {

            if (coursesContainer) {

                coursesContainer.innerHTML =

                    "<p>Loading courses...</p>";

            }

            const params = new URLSearchParams();

            const q =

                searchInput?.value.trim() || "";

            const skill =

                skillFilter?.value || "";

            const instructor =

                instructorFilter?.value || "";

            const sort =

                sortSelect?.value || "title";

            if (q) {

                params.append("q", q);

            }

            if (skill) {

                params.append("skill", skill);

            }

            if (instructor) {

                params.append("instructor", instructor);

            }

            params.append("sort", sort);

            params.append("page", "1");

            params.append("limit", "6");

            const response = await fetch(

                "/api/courses?" + params.toString()

            );

            const data = await response.json();

            if (!response.ok) {

                console.error(

                    "COURSES ERROR:",

                    data

                );

                coursesContainer.innerHTML =

                    "<p>Unable to load courses.</p>";

                return;

            }

            console.log(

                "COURSES RESPONSE:",

                data

            );

            const courses =

                Array.isArray(data)

                    ? data

                    : data.courses || [];

            displayCourses(courses);

        } catch (error) {

            console.error(

                "COURSES ERROR:",

                error

            );

            if (coursesContainer) {

                coursesContainer.innerHTML =

                    "<p>Server connection error.</p>";

            }

        }

    }

    function displayCourses(courses) {

        if (!coursesContainer) {

            return;

        }

        if (!courses || courses.length === 0) {

            coursesContainer.innerHTML =

                "<p>No courses found.</p>";

            return;

        }

        coursesContainer.innerHTML = "";

        courses.forEach(function (course) {

            const card =

                document.createElement("div");

            card.className = "course-card";

            card.innerHTML = `
<h3>

                    ${course.title || "Untitled Course"}
</h3>
<p>
<strong>Instructor:</strong>

                    ${course.instructor || "Not provided"}
</p>
<p>

                    ${course.description || "No description available."}
</p>
<p>
<strong>Skills:</strong>

                    ${course.skill_requirements || "None"}
</p>
<button

                    class="view-course-btn"

                    data-id="${course.id}">

                    View Details
</button>

            `;

            coursesContainer.appendChild(card);

        });

        document

            .querySelectorAll(".view-course-btn")

            .forEach(function (button) {

                button.addEventListener(

                    "click",

                    function () {

                        const courseId =
this.dataset.id;

                        window.location.href =

                            "/course_details_page?id="

                            + courseId;

                    }

                );

            });

    }

    if (searchButton) {

        searchButton.addEventListener(

            "click",

            function () {

                loadCourses();

            }

        );

    }

    if (searchInput) {

        searchInput.addEventListener(

            "keydown",

            function (event) {

                if (event.key === "Enter") {

                    event.preventDefault();

                    loadCourses();

                }

            }

        );

    }

    if (skillFilter) {

        skillFilter.addEventListener(

            "change",

            loadCourses

        );

    }

    if (instructorFilter) {

        instructorFilter.addEventListener(

            "change",

            loadCourses

        );

    }

    if (sortSelect) {

        sortSelect.addEventListener(

            "change",

            loadCourses

        );

    }

    loadCourses();

});
 document.addEventListener("DOMContentLoaded", async function () {

    const token = localStorage.getItem("token");

    const container = document.getElementById(

        "recommendationsContainer"

    );

    if (!container) {

        return;

    }

    if (!token) {

        container.innerHTML =

            "<p>Please login to see recommendations.</p>";

        return;

    }

    
try {

    const token = localStorage.getItem("access_token");

    if (!token) {

        container.innerHTML = "<p>Please login to see recommendations.</p>";

        return;

    }

    const response = await fetch("/api/recommendations", {

        method: "POST",

        headers: {

            "Content-Type": "application/json",

            "Authorization": "Bearer " + token

        },

        body: JSON.stringify({})

    });

    const data = await response.json();

    if (!response.ok) {

        container.innerHTML = "<p>No recommendations available.</p>";

        return;

    }

} catch (error) {

    console.error("RECOMMENDATIONS ERROR:", error);

    container.innerHTML = "<p>No recommendations available.</p>";

}
 
 

        const data = await response.json();

        if (!response.ok) {

            container.innerHTML =

                `<p>${data.message || "Unable to load recommendations."}</p>`;

            return;

        }

        const recommendations =

            data.recommendations || [];

        if (recommendations.length === 0) {

            container.innerHTML =

                "<p>No recommendations found.</p>";

            return;

        }

        container.innerHTML = "";

        recommendations.forEach(function (item) {

            const course = item.course;

            const card = document.createElement("div");

            card.className = "course-card";

            card.innerHTML = `
<h3>${course.title}</h3>
<p>
<strong>Instructor:</strong>

                    ${course.instructor || "Not provided"}
</p>
<p>

                    ${course.description || "No description available."}
</p>
<p>
<strong>Match:</strong>

                    ${item.score}%
</p>
<p>
<strong>Matched Skills:</strong>

                    ${item.matched_skills.join(", ")}
</p>
<p>

                    ${item.reason}
</p>
<button

                    onclick="window.location.href='/course_details_page?id=${course.id}'"
>

                    View Details
</button>

            `;

            container.appendChild(card);

        });

    } catch (error) {

        console.error(

            "RECOMMENDATIONS ERROR:",

            error

        );

        container.innerHTML =

            "<p>Unable to load recommendations.</p>";

    }

});
 