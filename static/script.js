
// ==========================================
// EduLLM - JavaScript
// Assistant pedagogique intelligent
// ==========================================


// 1. Navigation entre les fonctionnalites

function showTab(tabName) {

    const contents = document.querySelectorAll(".tab-content");
    const buttons = document.querySelectorAll(".tab-button");

    contents.forEach(content => {
        content.classList.remove("active");
    });

    buttons.forEach(button => {
        button.classList.remove("active");
    });

    const selectedContent = document.getElementById(tabName);

    if (!selectedContent) {
        return;
    }

    selectedContent.classList.add("active");

    const selectedButton = Array.from(buttons).find(button =>
        button.getAttribute("onclick") === `showTab('${tabName}')`
    );

    if (selectedButton) {
        selectedButton.classList.add("active");
    }
}


// 2. Fonction generale pour communiquer avec Flask

async function sendRequest(url, data, responseId, button) {

    const responseElement = document.getElementById(responseId);

    if (!responseElement || !button) {
        console.error("Element HTML introuvable.");
        return;
    }

    const originalText = button.textContent;

    button.disabled = true;
    button.textContent = "Chargement...";

    responseElement.textContent = "EduLLM réfléchit... Veuillez patienter.";

    try {

        const response = await fetch(url, {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(
                result.response || "Une erreur est survenue."
            );
        }

        responseElement.textContent = result.response;

    } catch (error) {

        console.error("Erreur :", error);

        if (error instanceof TypeError) {

            responseElement.textContent =
                "Impossible de contacter le serveur Flask. " +
                "Vérifiez que l'application est démarrée.";

        } else {

            responseElement.textContent =
                "Erreur : " + error.message;

        }

    } finally {

        button.disabled = false;
        button.textContent = originalText;

    }
}


// 3. Assistant pedagogique generaliste

function askTutor() {

    const question = document
        .getElementById("questionInput")
        .value.trim();

    if (!question) {

        alert("Veuillez écrire une question.");

        return;
    }

    const button = document.querySelector(
        "#tutor button"
    );

    sendRequest(
        "/api/tutor",
        {
            question: question
        },
        "tutorResponse",
        button
    );
}


// 4. Correction et feedback pedagogique

function getFeedback() {

    const answer = document
        .getElementById("answerInput")
        .value.trim();

    const code = document
        .getElementById("codeInput")
        .value.trim();

    if (!answer && !code) {

        alert("Veuillez saisir votre réponse ou votre travail.");

        return;
    }

    const button = document.querySelector(
        "#feedback button"
    );

    sendRequest(
        "/api/feedback",
        {
            answer: answer,
            code: code
        },
        "feedbackResponse",
        button
    );
}


// 5. Generation d'exercices pedagogiques

function generateExercises() {

    const topic = document
        .getElementById("topicInput")
        .value.trim();

    const level = document
        .getElementById("levelInput")
        .value;

    if (!topic || !level) {

        alert("Veuillez choisir un sujet et un niveau.");

        return;
    }

    const button = document.querySelector(
        "#exercises button"
    );

    sendRequest(
        "/api/exercises",
        {
            topic: topic,
            level: level
        },
        "exercisesResponse",
        button
    );
}


// 6. Raccourci clavier : Ctrl + Enter

document.addEventListener("DOMContentLoaded", function () {

    const questionInput = document.getElementById("questionInput");

    if (questionInput) {

        questionInput.addEventListener("keydown", function (event) {

            if (event.ctrlKey && event.key === "Enter") {

                event.preventDefault();

                askTutor();

            }

        });

    }

});
