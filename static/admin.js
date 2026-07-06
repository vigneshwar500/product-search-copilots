async function login() {

    const username =
        document.getElementById("username").value;

    const password =
        document.getElementById("password").value;

    const response = await fetch("/admin-login", {

        method: "POST",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({

            username,

            password

        })

    });

    const result = await response.json();

    if (result.success) {

        window.location = "/admin";

    }

    else {

        document.getElementById("error").innerHTML = "Invalid Login";

    }

}