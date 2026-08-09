console.log("Dashboard JS Loaded");

document.querySelectorAll(".countdown").forEach(function(timer) {

    const endString = timer.getAttribute("data-end");

    console.log("End Time:", endString);

    const endTime = new Date(endString);

    function updateTimer() {

        const now = new Date();

        let diff = endTime.getTime() - now.getTime();

        if (isNaN(diff)) {
            timer.innerHTML = "Invalid Time";
            return;
        }

        if (diff <= 0) {
            timer.innerHTML = "00:00";
            return;
        }

        const minutes = Math.floor(diff / 1000 / 60);
        const seconds = Math.floor((diff / 1000) % 60);

        timer.innerHTML =
            minutes.toString().padStart(2, "0") +
            ":" +
            seconds.toString().padStart(2, "0");
    }

    updateTimer();
    setInterval(updateTimer, 1000);

});