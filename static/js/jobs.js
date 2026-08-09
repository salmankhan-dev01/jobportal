async function loadJobs() {

    const accessToken =
        localStorage.getItem("access");

    if (!accessToken) {

        window.location.href = "/login/";

        return;
    }

    try {

        const response = await fetch(
            `${BASE_URL}jobs/`,
            {
                method: "GET",

                headers: {
                    "Authorization":
                        `Bearer ${accessToken}`
                }
            }
        );

        const result = await response.json();

        const jobsContainer =
            document.getElementById("jobsContainer");

        const jobsMessage =
            document.getElementById("jobsMessage");


        if (!response.ok) {

            jobsMessage.innerText =
                "Unable to load jobs.";

            console.log(result);

            return;
        }


        if (result.length === 0) {

            jobsMessage.innerText =
                "No jobs available.";

            return;
        }


        jobsMessage.innerText = "";


        result.forEach(function(job) {

            const jobCard = document.createElement("div");

            jobCard.className =
                "col-md-6";


            jobCard.innerHTML = `

                <div class="card h-100 shadow-sm">

                    <div class="card-body">

                        <h5 class="card-title">
                            ${job.title}
                        </h5>

                        <p class="card-text">
                            ${job.description}
                        </p>

                        <p class="mb-1">
                            <strong>Location:</strong>
                            ${job.location}
                        </p>

                        <p class="mb-1">
                            <strong>Salary:</strong>
                            ${job.salary}
                        </p>

                        <button
                            class="btn btn-primary mt-3"
                            onclick="applyJob(${job.id})">

                            Apply

                        </button>

                    </div>

                </div>

            `;


            jobsContainer.appendChild(jobCard);

        });

    }
    catch (error) {

        console.log(error);

        document.getElementById(
            "jobsMessage"
        ).innerText =
            "Something went wrong.";

    }

}


loadJobs();


// ============================================================================================


const createJobForm =
    document.getElementById("createJobForm");

if (createJobForm) {

    createJobForm.addEventListener(
        "submit",
        createJob
    );

}


async function createJob(event) {

    event.preventDefault();


    const accessToken =
        localStorage.getItem("access");


    if (!accessToken) {

        window.location.href = "/login/";

        return;
    }


    const data = {

        title:
            document.getElementById("title").value,

        description:
            document.getElementById("description").value,

        location:
            document.getElementById("location").value,

        salary:
            document.getElementById("salary").value,

        job_type:
            document.getElementById("job_type").value,

        experience:
            document.getElementById("experience").value,

        deadline:
            document.getElementById("deadline").value

    };


    try {

        const response = await fetch(
            `${BASE_URL}jobs/create/`,
            {
                method: "POST",

                headers: {

                    "Content-Type":
                        "application/json",

                    "Authorization":
                        `Bearer ${accessToken}`

                },

                body: JSON.stringify(data)
            }
        );


        const result =
            await response.json();


        const message =
            document.getElementById("jobMessage");


        if (response.ok) {

            message.className =
                "alert alert-success";

            message.innerText =
                "Job created successfully.";

            createJobForm.reset();

        }
        else {

            console.log(result);

            message.className =
                "alert alert-danger";

            message.innerText =
                JSON.stringify(result);

        }

    }
    catch (error) {

        console.log(error);

    }

}


//  =======================================================================================


if (
    document.getElementById("myJobsContainer")
) {

    loadMyJobs();

}


async function loadMyJobs() {

    const accessToken =
        localStorage.getItem("access");


    if (!accessToken) {

        window.location.href = "/login/";

        return;
    }


    try {

        const response = await fetch(
            `${BASE_URL}jobs/my/`,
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
                "myJobsContainer"
            );

        const message =
            document.getElementById(
                "myJobsMessage"
            );


        if (!response.ok) {

            message.innerText =
                "Unable to load your jobs.";

            console.log(result);

            return;
        }


        if (result.length === 0) {

            message.innerText =
                "You have not created any jobs yet.";

            return;
        }


        message.innerText = "";


        result.forEach(function(job) {

            const card =
                document.createElement("div");

            card.className = "col-md-6";


            card.innerHTML = `

                <div class="card h-100 shadow-sm">

                    <div class="card-body">

                        <h5 class="card-title">
                            ${job.title}
                        </h5>

                        <p>
                            ${job.description}
                        </p>

                        <p>
                            <strong>Location:</strong>
                            ${job.location}
                        </p>

                        <p>
                            <strong>Salary:</strong>
                            ${job.salary}
                        </p>

                        <p>
                            <strong>Job Type:</strong>
                            ${job.job_type}
                        </p>

                        <p>
                            <strong>Experience:</strong>
                            ${job.experience} years
                        </p>

                        <p>
                            <strong>Deadline:</strong>
                            ${job.deadline}
                        </p>
                        <button class="btn btn-primary"
                            onclick="viewApplicants(${job.id})">

                            View Applicants

                        </button>

                    </div>

                </div>

            `;


            container.appendChild(card);

        });

    }
    catch (error) {

        console.log(error);

    }

}



function viewApplicants(jobId) {

    window.location.href =
        `/recruiter/jobs/${jobId}/applicants/`;

}