// Predict Button Function
function predictDisorder() {
    let name = document.getElementById("name").value;
    let age = document.getElementById("age").value;

    let result = document.getElementById("result");

    if (name === "" || age === "") {
        result.innerHTML = "Please fill all the fields!";
        result.style.color = "red";
    }
    else if (age <= 0) {
        result.innerHTML = "Please enter a valid age!";
        result.style.color = "red";
    }
    else {
        result.innerHTML = "Patient details submitted successfully!";
        result.style.color = "green";
    }
}

// Form Submit Function
document.getElementById("predictionForm").addEventListener("submit", function(event) {
    event.preventDefault();
    predictDisorder();
});