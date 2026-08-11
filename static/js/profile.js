
 document.addEventListener("DOMContentLoaded", async function () {

    // ==========================================

    // GET TOKEN

    // ==========================================

    const token = localStorage.getItem("access_token");

    if (!token) {

        window.location.href = "/login_page";

        return;

    }

    const profileContainer =

        document.getElementById("profileContainer");


    // ==========================================

    // LOAD PROFILE

    // ==========================================

    async function loadProfile() {

        try {

            const response = await fetch(

                "/api/profile",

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

            const data = await response.json();

            if (!response.ok) {

                profileContainer.innerHTML =

                    `<p>${data.message || "Unable to load profile."}</p>`;

                return;

            }


            // ==========================================

            // DISPLAY PROFILE

            // ==========================================

            profileContainer.innerHTML = `
<div class="card">
<h2>${data.username}</h2>
<p>
<strong>Email:</strong>

                        ${data.email}
</p>
<p>
<strong>Phone:</strong>

                        ${data.phone || "Not provided"}
</p>
<p>
<strong>Age:</strong>

                        ${data.age || "Not provided"}
</p>
<p>
<strong>Major:</strong>

                        ${data.major || "Not provided"}
</p>
<hr>
<h3>Edit Profile</h3>
<form id="profileForm">
<input

                            type="text"

                            id="profileUsername"

                            value="${data.username || ""}"

                            placeholder="Username"

                            required
>
<input

                            type="email"

                            id="profileEmail"

                            value="${data.email || ""}"

                            placeholder="Email"

                            required
>
<input

                            type="text"

                            id="profilePhone"

                            value="${data.phone || ""}"

                            placeholder="Phone"
>
<input

                            type="number"

                            id="profileAge"

                            value="${data.age || ""}"

                            placeholder="Age"
>
<input

                            type="text"

                            id="profileMajor"

                            value="${data.major || ""}"

                            placeholder="Major"
>
<button type="submit">

                            Update Profile
</button>
</form>
<br>
<button id="patchProfileBtn">

                        Update Phone Only (PATCH)
</button>
<br><br>
<button id="deleteProfileBtn">

                        Delete Profile
</button>
</div>

            `;


            // ==========================================

            // PUT

            // ==========================================

            const profileForm =

                document.getElementById("profileForm");

            profileForm.addEventListener(

                "submit",

                async function (event) {

                    event.preventDefault();

                    const username =

                        document.getElementById(

                            "profileUsername"

                        ).value.trim();

                    const email =

                        document.getElementById(

                            "profileEmail"

                        ).value.trim();

                    const phone =

                        document.getElementById(

                            "profilePhone"

                        ).value.trim();

                    const age =

                        document.getElementById(

                            "profileAge"

                        ).value;

                    const major =

                        document.getElementById(

                            "profileMajor"

                        ).value.trim();


                    try {

                        const response = await fetch(

                            "/api/profile",

                            {

                                method: "PUT",

                                headers: {

                                    "Content-Type":

                                        "application/json",

                                    "Authorization":

                                        "Bearer " + token

                                },

                                body: JSON.stringify({

                                    username: username,

                                    email: email,

                                    phone: phone,

                                    age: age,

                                    major: major

                                })

                            }

                        );


                        const data =

                            await response.json();


                        if (!response.ok) {

                            alert(

                                data.message ||

                                "Profile update failed"

                            );

                            return;

                        }


                        alert(

                            "Profile updated successfully!"

                        );


                        await loadProfile();

                    } catch (error) {

                        console.error(

                            "PUT PROFILE ERROR:",

                            error

                        );

                        alert(

                            "Something went wrong."

                        );

                    }

                }

            );


            // ==========================================

            // PATCH

            // ==========================================

            const patchButton =

                document.getElementById(

                    "patchProfileBtn"

                );

            patchButton.addEventListener(

                "click",

                async function () {

                    const phone =

                        document.getElementById(

                            "profilePhone"

                        ).value.trim();


                    try {

                        const response =

                            await fetch(

                                "/api/profile",

                                {

                                    method: "PATCH",

                                    headers: {

                                        "Content-Type":

                                            "application/json",

                                        "Authorization":

                                            "Bearer " + token

                                    },

                                    body: JSON.stringify({

                                        phone: phone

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

                            "Phone updated using PATCH!"

                        );


                        await loadProfile();

                    } catch (error) {

                        console.error(

                            "PATCH PROFILE ERROR:",

                            error

                        );

                        alert(

                            "Something went wrong."

                        );

                    }

                }

            );


            // ==========================================

            // SOFT DELETE

            // ==========================================

            const deleteButton =

                document.getElementById(

                    "deleteProfileBtn"

                );


            deleteButton.addEventListener(

                "click",

                async function () {

                    const confirmed =

                        confirm(

                            "Are you sure you want to delete your profile?"

                        );


                    if (!confirmed) {

                        return;

                    }


                    try {

                        const response =

                            await fetch(

                                "/api/profile",

                                {

                                    method: "DELETE",

                                    headers: {

                                        "Authorization":

                                            "Bearer " + token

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

                            "Profile deleted successfully."

                        );


                        localStorage.removeItem(

                            "access_token"

                        );


                        window.location.href =

                            "/login_page";

                    } catch (error) {

                        console.error(

                            "DELETE PROFILE ERROR:",

                            error

                        );

                        alert(

                            "Something went wrong."

                        );

                    }

                }

            );

        } catch (error) {

            console.error(

                "PROFILE ERROR:",

                error

            );

            profileContainer.innerHTML =

                "<p>Server connection error.</p>";

        }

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

    await loadProfile();

});
 