document.addEventListener("DOMContentLoaded", function () {
   // ==========================================
   // LOGIN
   // ==========================================
   const loginForm = document.getElementById("loginForm");
   if (loginForm) {
       loginForm.addEventListener("submit", async function (event) {
           event.preventDefault();
           const email =
               document.getElementById("email").value.trim();
           const password =
               document.getElementById("password").value;
           try {
               const response = await fetch("/api/login", {
                   method: "POST",
                   headers: {
                       "Content-Type": "application/json"
                   },
                   body: JSON.stringify({
                       email: email,
                       password: password
                   })
               });
               const data = await response.json();
               if (!response.ok) {
                   alert(data.message || "Login failed");
                   return;
               }
               // Save JWT
               localStorage.setItem(
                   "access_token",
                   data.access_token
               );
               // Go to profile
               window.location.href = "/profile_page";
           } catch (error) {
               console.error("LOGIN ERROR:", error);
               alert(
                   "Something went wrong. Please try again."
               );
           }
       });
   }

   // ==========================================
   // REGISTER
   // ==========================================
   const registerForm =
       document.getElementById("registerForm");
   if (registerForm) {
       registerForm.addEventListener(
           "submit",
           async function (event) {
               event.preventDefault();
               const username =
                   document.getElementById("username").value.trim();
               const email =
                   document.getElementById("email").value.trim();
               const password =
                   document.getElementById("password").value;
               const confirmPassword =
                   document.getElementById("confirmPassword").value;
               const phone =
                   document.getElementById("phone").value.trim();
               const age =
                   document.getElementById("age").value;
               const major =
                   document.getElementById("major").value.trim();

               // Check password
               if (password !== confirmPassword) {
                   alert("Passwords do not match.");
                   return;
               }

               try {
                   console.log(
                       "Sending REGISTER request..."
                   );
                   const response = await fetch(
                       "/api/register",
                       {
                           method: "POST",
                           headers: {
                               "Content-Type":
                                   "application/json"
                           },
                           body: JSON.stringify({
                               username: username,
                               email: email,
                               password: password,
                               phone: phone,
                               age: age,
                               major: major
                           })
                       }
                   );

                   const data =
                       await response.json();

                   console.log(
                       "REGISTER RESPONSE:",
                       data
                   );

                   if (!response.ok) {
                       alert(
                           data.message ||
                           "Registration failed"
                       );
                       return;
                   }

                   alert(
                       "Registration successful!"
                   );

                   // Save JWT
                   if (data.access_token) {
                       localStorage.setItem(
                           "access_token",
                           data.access_token
                       );
                   }

                   // Go to login
                   window.location.href =
                       "/login_page";
               } catch (error) {
                   console.error(
                       "REGISTER ERROR:",
                       error
                   );
                   alert(
                       "Something went wrong. Please try again."
                   );
               }
           }
       );
   }
});