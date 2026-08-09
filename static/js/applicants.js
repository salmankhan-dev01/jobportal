async function applyJob(jobId) {
    const accessToken=localStorage.getItem("access")
    if(!accessToken){
        window.location.href("/login/");
        return;
    }
    const data={job:jobId}
    try{
        const response=await fetch(`${BASE_URL}applications/apply/${jobId}/`,{
            method:"POST",
            headers:{
                "Content-Type":
                    "application/json",
                "Authorization":`Bearer ${accessToken}`
            },
            body:JSON.stringify(data)
        });
        const result=await response.json();
        if(response.ok){
            alert("Application Submitted Successfully");
        }else{
              console.log("Status:", response.status);
                console.log("Backend error:", result);

                alert(JSON.stringify(result));
        }
    }catch(error){
        console.log(error);
        alert("Something went wrong.")
    }
}

//=========================================================================================
if (document.getElementById("applicationsContainer")) {

    loadMyApplications();

}

async function loadMyApplications() {

    const accessToken =
        localStorage.getItem("access");

    if (!accessToken) {

        window.location.href = "/login/";

        return;
    }


    try {

        const response = await fetch(
            `${BASE_URL}applications/my/`,
            {
                method: "GET",

                headers: {
                    "Authorization":
                        `Bearer ${accessToken}`
                }
            }
        );


        const result =
            await response.json();


        const applicationsContainer =
            document.getElementById("applicationsContainer");

        const applicationsMessage =
            document.getElementById("applicationsMessage");


        if (!response.ok) {

            applicationsMessage.innerText =
                "Unable to load applications.";

            console.log(result);

            return;
        }


        if (result.length === 0) {

            applicationsMessage.innerText =
                "You have not applied for any jobs yet.";

            return;
        }


        applicationsMessage.innerText = "";


        result.forEach(function(application) {

            const applicationCard =
                document.createElement("div");

            applicationCard.className =
                "card mb-3";


            applicationCard.innerHTML = `

                <div class="card-body">

                    <h5 class="card-title">
                        Job ID: ${application.job}
                    </h5>

                    <p class="mb-2">

                        <strong>Status:</strong>

                        ${application.status}

                    </p>

                    <p class="text-muted">

                        Applied:
                        ${application.applied_at}

                    </p>

                </div>

            `;


            applicationsContainer.appendChild(
                applicationCard
            );

        });


    }
    catch (error) {

        console.log(error);

    }

}



// ===============================================================================

async function loadApplicants(jobId) {

    const accessToken =
        localStorage.getItem("access");


    if (!accessToken) {

        window.location.href = "/login/";

        return;
    }


    try {

        const response = await fetch(
            `${BASE_URL}applications/job/${jobId}/`,
            {
                method: "GET",

                headers: {
                    "Authorization":
                        `Bearer ${accessToken}`
                }
            }
        );


        const result =
            await response.json();


        const container =
            document.getElementById(
                "applicantsContainer"
            );

        const message =
            document.getElementById(
                "applicantsMessage"
            );


        if (!response.ok) {

            message.innerText =
                "Unable to load applicants.";

            console.log(result);

            return;
        }


        if (result.length === 0) {

            message.innerText =
                "No applicants yet.";

            return;
        }


        message.innerText = "";


        result.forEach(function(application) {
    console.log("APPLICATION:", application);

            const card =
                document.createElement("div");

            card.className =
                "card mb-3";


            card.innerHTML = `

    <div class="card-body">

        <h5>
            ${application.candidate_name}
        </h5>

        <p>
            <strong>Status:</strong>
            ${application.status}
        </p>

        <p>
            <strong>Applied:</strong>
            ${application.applied_at}
        </p>

        <button
            class="btn btn-success me-2"
            onclick="shortlistApplication(${application.id})">

            Shortlist

        </button>

        <button
            class="btn btn-danger"
            onclick="rejectApplication(${application.id})">

            Reject
        </button>

    </div>

        `;

            container.appendChild(card);

        });

    }
    catch (error) {

        console.log(error);

    }

}




//===========================================================================================


async function shortlistApplication(applicationId) {

    const accessToken =
        localStorage.getItem("access");


    if (!accessToken) {

        window.location.href = "/login/";

        return;
    }


    try {

        const response = await fetch(
            `${BASE_URL}applications/${applicationId}/shortlist/`,
            {
                method: "PUT",

                headers: {
                    "Authorization":
                        `Bearer ${accessToken}`
                }
            }
        );


        const result =
            await response.json();


        if (response.ok) {

            alert(
                "Candidate shortlisted."
            );

            location.reload();

        }
        else {

            console.log(result);

            alert(
                "Unable to shortlist candidate."
            );

        }

    }
    catch (error) {

        console.log(error);

    }

}

async function rejectApplication(applicationId) {

    const accessToken =
        localStorage.getItem("access");


    if (!accessToken) {

        window.location.href = "/login/";

        return;
    }


    try {

        const response = await fetch(
            `${BASE_URL}applications/${applicationId}/rejected/`,
            {
                method: "PUT",

                headers: {
                    "Authorization":
                        `Bearer ${accessToken}`
                }
            }
        );


        const result =
            await response.json();


        if (response.ok) {

            alert(
                "Candidate rejected."
            );

            location.reload();

        }
        else {

            console.log(result);

            alert(
                "Unable to reject candidate."
            );

        }

    }
    catch (error) {

        console.log(error);

    }

}