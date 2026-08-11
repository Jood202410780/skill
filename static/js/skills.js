document.addEventListener("DOMContentLoaded", async function () {

    const token = localStorage.getItem("access_token");

    if (!token) {

        window.location.href = "/login_page";

        return;

    }

    const skillsContainer =

        document.getElementById("skillsContainer");

    const skillForm =

        document.getElementById("skillForm");


    // ==========================================

    // LOAD SKILLS - GET

    // ==========================================

    async function loadSkills() {

        try {

            const response = await fetch(

                "/api/skills",

                {

                    method: "GET",

                    headers: {

                        "Authorization":

                            "Bearer " + token

                    }

                }

            );

            if (response.status === 401) {

                localStorage.removeItem(

                    "access_token"

                );

                window.location.href =

                    "/login_page";

                return;

            }

            const skills = await response.json();

            if (!response.ok) {

                skillsContainer.innerHTML =

                    `<p>${skills.message || "Unable to load skills."}</p>`;

                return;

            }


            if (skills.length === 0) {

                skillsContainer.innerHTML =

                    "<p>No skills available.</p>";

                return;

            }


            skillsContainer.innerHTML = skills.map(

                function (skill) {

                    return `
<div class="card skill-card">
<h3>

                                ${skill.name}
</h3>
<p>

                                ${skill.description || "No description"}
</p>
<button

                                class="editSkillBtn"

                                data-id="${skill.id}"

                                data-name="${skill.name}"

                                data-description="${skill.description || ""}"
>

                                Edit
</button>
<button

                                class="patchSkillBtn"

                                data-id="${skill.id}"
>

                                PATCH Description
</button>
<button

                                class="deleteSkillBtn"

                                data-id="${skill.id}"
>

                                Delete
</button>
<button

                                class="restoreSkillBtn"

                                data-id="${skill.id}"
>

                                Restore
</button>
</div>

                    `;

                }

            ).join("");


            attachSkillButtons();

        } catch (error) {

            console.error(

                "GET SKILLS ERROR:",

                error

            );

            skillsContainer.innerHTML =

                "<p>Server connection error.</p>";

        }

    }


    // ==========================================

    // ADD SKILL - POST

    // ==========================================

    if (skillForm) {

        skillForm.addEventListener(

            "submit",

            async function (event) {

                event.preventDefault();

                const name =

                    document.getElementById(

                        "skillName"

                    ).value.trim();

                const description =

                    document.getElementById(

                        "skillDescription"

                    ).value.trim();


                try {

                    const response =

                        await fetch(

                            "/api/skills",

                            {

                                method: "POST",

                                headers: {

                                    "Content-Type":

                                        "application/json",

                                    "Authorization":

                                        "Bearer " + token

                                },

                                body: JSON.stringify({

                                    name: name,

                                    description:

                                        description

                                })

                            }

                        );


                    const data =

                        await response.json();


                    if (!response.ok) {

                        alert(

                            data.message ||

                            "Failed to add skill"

                        );

                        return;

                    }


                    alert(

                        "Skill added successfully!"

                    );


                    skillForm.reset();

                    await loadSkills();

                } catch (error) {

                    console.error(

                        "POST SKILL ERROR:",

                        error

                    );

                    alert(

                        "Something went wrong."

                    );

                }

            }

        );

    }


    // ==========================================

    // SKILL BUTTONS

    // ==========================================

    function attachSkillButtons() {

        // ------------------------------------------

        // PUT

        // ------------------------------------------

        document

            .querySelectorAll(".editSkillBtn")

            .forEach(function (button) {

                button.addEventListener(

                    "click",

                    async function () {

                        const id =
button.dataset.id;

                        const oldName =

                            button.dataset.name;

                        const oldDescription =

                            button.dataset.description;


                        const name =

                            prompt(

                                "Enter new skill name:",

                                oldName

                            );


                        if (name === null) {

                            return;

                        }


                        const description =

                            prompt(

                                "Enter new description:",

                                oldDescription

                            );


                        if (description === null) {

                            return;

                        }


                        try {

                            const response =

                                await fetch(

                                    `/api/skills/${id}`,

                                    {

                                        method: "PUT",

                                        headers: {

                                            "Content-Type":

                                                "application/json",

                                            "Authorization":

                                                "Bearer " +

                                                token

                                        },

                                        body:

                                            JSON.stringify({

                                                name:

                                                    name.trim(),

                                                description:

                                                    description

                                            })

                                    }

                                );


                            const data =

                                await response.json();


                            if (!response.ok) {

                                alert(

                                    data.message ||

                                    "PUT failed"

                                );

                                return;

                            }


                            alert(

                                "Skill updated successfully!"

                            );


                            await loadSkills();

                        } catch (error) {

                            console.error(

                                "PUT SKILL ERROR:",

                                error

                            );

                            alert(

                                "Something went wrong."

                            );

                        }

                    }

                );

            });


        // ------------------------------------------

        // PATCH

        // ------------------------------------------

        document

            .querySelectorAll(".patchSkillBtn")

            .forEach(function (button) {

                button.addEventListener(

                    "click",

                    async function () {

                        const id =
button.dataset.id;


                        const description =

                            prompt(

                                "Enter new description:"

                            );


                        if (description === null) {

                            return;

                        }


                        try {

                            const response =

                                await fetch(

                                    `/api/skills/${id}`,

                                    {

                                        method: "PATCH",

                                        headers: {

                                            "Content-Type":

                                                "application/json",

                                            "Authorization":

                                                "Bearer " +

                                                token

                                        },

                                        body:

                                            JSON.stringify({

                                                description:

                                                    description

                                            })

                                    }

                                );


                            const data =

                                await response.json();


                            if (!response.ok) {

                                alert(

                                    data.message ||

                                    "PATCH failed"

                                );

                                return;

                            }


                            alert(

                                "Skill description updated!"

                            );


                            await loadSkills();

                        } catch (error) {

                            console.error(

                                "PATCH SKILL ERROR:",

                                error

                            );

                            alert(

                                "Something went wrong."

                            );

                        }

                    }

                );

            });


        // ------------------------------------------

        // SOFT DELETE

        // ------------------------------------------

        document

            .querySelectorAll(".deleteSkillBtn")

            .forEach(function (button) {

                button.addEventListener(

                    "click",

                    async function () {

                        const id =
button.dataset.id;


                        const confirmed =

                            confirm(

                                "Are you sure you want to delete this skill?"

                            );


                        if (!confirmed) {

                            return;

                        }


                        try {

                            const response =

                                await fetch(

                                    `/api/skills/${id}`,

                                    {

                                        method: "DELETE",

                                        headers: {

                                            "Authorization":

                                                "Bearer " +

                                                token

                                        }

                                    }

                                );


                            const data =

                                await response.json();


                            if (!response.ok) {

                                alert(

                                    data.message ||

                                    "Delete failed"

                                );

                                return;

                            }


                            alert(

                                "Skill deleted successfully!"

                            );


                            await loadSkills();

                        } catch (error) {

                            console.error(

                                "DELETE SKILL ERROR:",

                                error

                            );

                            alert(

                                "Something went wrong."

                            );

                        }

                    }

                );

            });


        // ------------------------------------------

        // RESTORE

        // ------------------------------------------

        document

            .querySelectorAll(".restoreSkillBtn")

            .forEach(function (button) {

                button.addEventListener(

                    "click",

                    async function () {

                        const id =
button.dataset.id;


                        try {

                            const response =

                                await fetch(

                                    `/api/skills/${id}/restore`,

                                    {

                                        method: "POST",

                                        headers: {

                                            "Authorization":

                                                "Bearer " +

                                                token

                                        }

                                    }

                                );


                            const data =

                                await response.json();


                            if (!response.ok) {

                                alert(

                                    data.message ||

                                    "Restore failed"

                                );

                                return;

                            }


                            alert(

                                "Skill restored successfully!"

                            );


                            await loadSkills();

                        } catch (error) {

                            console.error(

                                "RESTORE SKILL ERROR:",

                                error

                            );

                            alert(

                                "Something went wrong."

                            );

                        }

                    }

                );

            });

    }


    // ==========================================

    // LOGOUT

    // ==========================================

    const logoutBtn =

        document.getElementById("logoutBtn");


    if (logoutBtn) {

        logoutBtn.addEventListener(

            "click",

            function () {

                localStorage.removeItem(

                    "access_token"

                );

                window.location.href =

                    "/login_page";

            }

        );

    }


    // ==========================================

    // START

    // ==========================================

    await loadSkills();

});
 