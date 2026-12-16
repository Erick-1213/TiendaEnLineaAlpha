const mensaje = document.getElementById("mensaje");
const aviso = sessionStorage.getItem("artesanal-aviso");

if (aviso) {
    mensaje.textContent = aviso;
    sessionStorage.removeItem("artesanal-aviso");
}

const botones = document.querySelectorAll("[data-url]");

botones.forEach((boton) => {
    boton.addEventListener("click", async () => {
        botones.forEach((elemento) => elemento.disabled = true);

        try {
            const respuesta = await fetch(boton.dataset.url, {
                method: "POST",
                headers: { Accept: "application/json" }
            });

            const datos = await respuesta.json();

            if (!respuesta.ok) {
                throw new Error(datos.error || "No se pudo actualizar el pedido.");
            }

            sessionStorage.setItem("artesanal-aviso", boton.dataset.mensaje);
            window.location.reload();
        } catch (error) {
            mensaje.textContent = error.message;
            mensaje.dataset.error = "true";
            botones.forEach((elemento) => elemento.disabled = false);
            mensaje.scrollIntoView({ behavior: "smooth", block: "nearest" });
        }
    });
});
