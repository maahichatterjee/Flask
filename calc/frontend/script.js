
// Authentication elements
const authSection = document.getElementById("auth-section");
const calculatorSection = document.getElementById("calculator-section");

const authForm = document.getElementById("auth-form");
const emailInput = document.getElementById("email");
const authSubmit = document.getElementById("auth-submit");
const authMessage = document.getElementById("auth-message");

let authMode = "login";


// Calculator state
let currentInput = "0";
let firstNumber = null;
let selectedOperation = null;
let waitingForSecondNumber = false;


// Show login or signup
function showAuth(mode) {
    authMode = mode;

    document.getElementById("login-tab").classList.toggle("active", mode === "login");
    document.getElementById("signup-tab").classList.toggle("active", mode === "signup");

    authSubmit.textContent = mode === "login" ? "Login" : "Create Account";
    authMessage.textContent = "";
}


// Send signup/login request to Flask
authForm.addEventListener("submit", async function(event) {
    event.preventDefault();

    const email = emailInput.value.trim();

    const endpoint = authMode === "login" ? "/login/" : "/signup/";

    try {
        const response = await fetch(endpoint, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({ email: email })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Something went wrong");
        }

        if (authMode === "signup") {
            authMessage.style.color = "#4ade80";
            authMessage.textContent = "Signup successful! Please login.";

            showAuth("login");
            emailInput.value = email;
        } else {
            sessionStorage.setItem("token", data.token);
            sessionStorage.setItem("email", data.email);

            openCalculator(data.email);
        }

    } catch (error) {
        authMessage.style.color = "#fca5a5";
        authMessage.textContent = error.message;
    }
});


// Open calculator after login
function openCalculator(email) {
    authSection.classList.add("hidden");
    calculatorSection.classList.remove("hidden");

    document.getElementById("user-email").textContent = email;

    clearCalculator();
}


// Calculator button clicks
document.querySelectorAll(".key").forEach(button => {

    button.addEventListener("click", function() {

        const number = this.dataset.number;
        const operation = this.dataset.value;
        const action = this.dataset.action;

        if (number !== undefined) {
            enterNumber(number);
        }

        if (operation) {
            chooseOperation(operation);
        }

        if (action === "clear") {
            clearCalculator();
        }

        if (action === "delete") {
            deleteNumber();
        }

        if (action === "decimal") {
            enterDecimal();
        }

        if (action === "calculate") {
            calculate();
        }

    });

});


// Enter a number
function enterNumber(number) {

    if (waitingForSecondNumber) {
        currentInput = number;
        waitingForSecondNumber = false;
    } else {
        currentInput = currentInput === "0"
            ? number
            : currentInput + number;
    }

    updateDisplay();
}


// Enter decimal point
function enterDecimal() {

    if (waitingForSecondNumber) {
        currentInput = "0.";
        waitingForSecondNumber = false;
    } else if (!currentInput.includes(".")) {
        currentInput += ".";
    }

    updateDisplay();
}


// Select arithmetic operation
function chooseOperation(operation) {

    if (selectedOperation && !waitingForSecondNumber) {
        calculate();
    }

    firstNumber = Number(currentInput);
    selectedOperation = operation;
    waitingForSecondNumber = true;

    document.getElementById("expression").textContent =
        firstNumber + " " + getSymbol(operation);
}


// Convert operation into calculator symbol
function getSymbol(operation) {
    const symbols = {
        add: "+",
        sub: "−",
        mul: "×",
        div: "÷"
    };

    return symbols[operation];
}


// Send calculation request to Flask
async function calculate() {

    if (selectedOperation === null || waitingForSecondNumber) {
        return;
    }

    const secondNumber = Number(currentInput);
    const token = sessionStorage.getItem("token");

    const params = new URLSearchParams({
        num1: firstNumber,
        num2: secondNumber,
        operation: selectedOperation
    });

    try {
        const response = await fetch(`/operation/?${params}`, {
            method: "GET",
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        const data = await response.json();

        console.log(data)
        if (!response.ok) {
            if (response.status === 401) {
                sessionStorage.clear();
                location.reload();
                return;
            }

            throw new Error(data.error || "Calculation failed");
        }

        document.getElementById("expression").textContent =
            `${firstNumber} ${getSymbol(selectedOperation)} ${secondNumber} =`;

        currentInput = String(data.result);
        document.getElementById("result").textContent = currentInput;

        firstNumber = null;
        selectedOperation = null;
        waitingForSecondNumber = true;

        document.getElementById("calc-message").textContent = "";

    } catch (error) {
        document.getElementById("calc-message").textContent = error.message;
    }
}


// Clear calculator
function clearCalculator() {

    currentInput = "0";
    firstNumber = null;
    selectedOperation = null;
    waitingForSecondNumber = false;

    document.getElementById("expression").textContent = "Ready to calculate";
    document.getElementById("calc-message").textContent = "";

    updateDisplay();
}


// Delete last digit
function deleteNumber() {

    if (waitingForSecondNumber) return;

    currentInput = currentInput.length > 1
        ? currentInput.slice(0, -1)
        : "0";

    updateDisplay();
}


// Update calculator display
function updateDisplay() {
    document.getElementById("result").textContent = currentInput;
}


// Logout
document.getElementById("logout-btn").addEventListener("click", async function() {

    const token = sessionStorage.getItem("token");

    try {
        await fetch("/logout/", {
            method: "POST",
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });
    } finally {
        sessionStorage.clear();
        location.reload();
    }
});


// Restore the current browser session
const savedToken = sessionStorage.getItem("token");
const savedEmail = sessionStorage.getItem("email");

if (savedToken && savedEmail) {
    openCalculator(savedEmail);
} else {
    showAuth("login");
}
