const mensaje = document.getElementById("mensaje");

document.querySelectorAll("[data-action]").forEach((boton) => {
    boton.addEventListener("click", () => {
        mensaje.textContent = boton.dataset.action + ": función pendiente de implementar en la fase GREEN.";
        mensaje.scrollIntoView({ behavior: "smooth", block: "nearest" });
    });
});
