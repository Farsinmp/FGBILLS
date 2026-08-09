document.addEventListener("DOMContentLoaded", function () {

    const sidebar = document.getElementById("sidebar");

    document.getElementById("menuBtn").onclick = function () {

        sidebar.classList.add("show");

    };

    document.getElementById("closeSidebar").onclick = function () {

        sidebar.classList.remove("show");

    };

    document.querySelectorAll(".sidebar a").forEach(link => {

        link.onclick = function () {

            sidebar.classList.remove("show");

        };

    });

});