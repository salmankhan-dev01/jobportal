const loginForm = document.getElementById("loginForm");

if (loginForm) {

    loginForm.addEventListener("submit", loginUser);

}

async function loginUser(event) {

    event.preventDefault();

    const username =
        document.getElementById("username").value;

    const password =
        document.getElementById("password").value;

    const data = {
        username,
        password
    };

    try {

        const response = await fetch(
            `${BASE_URL}login/`,
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify(data)
            }
        );

        const result = await response.json();

        if (response.ok) {

            localStorage.setItem(
                "access",
                result.access
            );

            localStorage.setItem(
                "refresh",
                result.refresh
            );


            // Get logged-in user information

            const userResponse = await fetch(
                `${BASE_URL}me/`,
                {
                    method: "GET",

                    headers: {
                        "Authorization":
                            `Bearer ${result.access}`
                    }
                }
            );


            const user = await userResponse.json();


            if (userResponse.ok) {

                if (user.role === "candidate") {

                    window.location.href =
                        "/candidate/dashboard/";

                }
                else if (user.role === "recruiter") {

                    window.location.href =
                        "/recruiter/dashboard/";

                }
                else {

                    console.log("Unknown role");

                }

            }
            else {

                console.log(user);

            }

        }
        else {

            console.log(result);

        }

    }
    catch (error) {

        console.log(error);

    }

}



// =======================================================================================

const registerForm =
    document.getElementById("registerForm");

if (registerForm) {

    registerForm.addEventListener(
        "submit",
        registerUser
    );

}
async function registerUser(event) {

    event.preventDefault();

    const username =
        document.getElementById("username").value;

    const email =
        document.getElementById("email").value;

    const password =
        document.getElementById("password").value;

    const role =
        document.getElementById("role").value;


    const data = {
        username,
        email,
        password,
        role
    };


    try {

        const response = await fetch(
            `${BASE_URL}register/`,
            {
                method: "POST",

                headers: {
                    "Content-Type":
                        "application/json"
                },

                body: JSON.stringify(data)
            }
        );


        const result =
            await response.json();


        if (response.ok) {

            console.log(
                "Registration successful"
            );

            window.location.href =
                "/login/";

        }
        else {

            console.log(result);

        }

    }
    catch (error) {

        console.log(error);

    }

}