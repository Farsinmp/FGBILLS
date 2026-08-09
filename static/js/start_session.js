const packageSelect = document.getElementById("packageSelect");
const playerSelect = document.getElementById("playerSelect");

const packagePrice = document.getElementById("packagePrice");
const controllerFee = document.getElementById("controllerFee");
const totalPrice = document.getElementById("totalPrice");

function calculateTotal() {

    let packageAmount = parseFloat(
        packageSelect.options[
            packageSelect.selectedIndex
        ].dataset.price
    ) || 0;

    let controllerAmount = parseFloat(
        playerSelect.options[
            playerSelect.selectedIndex
        ].dataset.fee
    ) || 0;

    packagePrice.innerHTML = "₹" + packageAmount.toFixed(2);

    controllerFee.innerHTML = "₹" + controllerAmount.toFixed(2);

    totalPrice.innerHTML = "₹" + (packageAmount + controllerAmount).toFixed(2);

}

packageSelect.addEventListener("change", calculateTotal);
playerSelect.addEventListener("change", calculateTotal);

calculateTotal();