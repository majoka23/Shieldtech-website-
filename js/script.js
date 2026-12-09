document.addEventListener("DOMContentLoaded", function() {
    
    const heroButton =
document.querySelector(".btn");

    heroButton.addEventListener("click", 
function(event) { 

     event.preventDefault();
     alert("Welcome to shieldtech SA! Get ready to explore our services.");
     });
     
});
