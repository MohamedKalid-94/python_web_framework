
/*
=========================================================
Module 09: Flask Static Files
File: script.js
=========================================================
*/

console.log("Flask JavaScript loaded successfully!");

const welcomeButton = document.getElementById("welcomeButton");
const result = document.getElementById("result");

if (welcomeButton && result) {

    welcomeButton.addEventListener("click", function () {

        result.textContent =
            "Welcome to ITJobRadar! Discover. Apply. Grow.";

    });

}
