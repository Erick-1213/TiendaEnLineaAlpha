
const formPedido = document.getElementById("formPedido");

const contenidoPedido = document.getElementById("contenidoPedido");

const numeroPedido = document.getElementById("numeroPedido");
const nombreCliente = document.getElementById("nombreCliente");
const estadoActual = document.getElementById("estadoActual");
const barraProgreso = document.getElementById("barraProgreso");
const horaEntrega = document.getElementById("horaEntrega");
const contador = document.getElementById("contador");
const mensaje = document.getElementById("mensaje");

const estados = [
    "En preparación",
    "En horno",
    "En camino",
    "Entregado"
];

let pedidoActual = null;
let intervaloConsulta = null;
let intervaloContador = null;


function mostrarProgreso(estado) {

    const posicion = estados.indexOf(estado);

    if (posicion === -1) {
        return;
    }

    const pasos = document.querySelectorAll(".paso");

    pasos.forEach((paso, indice) => {

        paso.classList.remove("completado", "actual");

        if (indice < posicion) {
            paso.classList.add("completado");
        }

        if (indice === posicion) {
            paso.classList.add("actual");
        }

    });

    const porcentaje = (posicion / (estados.length - 1)) * 100;

    barraProgreso.style.width = porcentaje + "%";

    if (estado === "Entregado") {
        barraProgreso.style.background = "#278443";
    } else {
        barraProgreso.style.background = "#c62828";
    }
}


function mostrarEntrega(fecha) {

    const fechaEntrega = new Date(fecha);

    horaEntrega.textContent = fechaEntrega.toLocaleTimeString(
        "es-EC",
        {
            hour: "2-digit",
            minute: "2-digit"
        }
    );

    actualizarContador();
}


function actualizarContador() {

    if (!pedidoActual) return;

    const estado = pedidoActual.estado;

    if (estado === "Entregado") {
        contador.textContent = "¡Tu pedido ha sido entregado!";
        return;
    }

    const entrega = new Date(
        pedidoActual.entrega_estimada
    );

    const diferencia = entrega.getTime() - Date.now();

    if (diferencia <= 0) {
        contador.textContent =
            "Tu pedido está por llegar.";
        return;
    }

    const minutos = Math.floor(
        diferencia / 60000
    );

    const segundos = Math.floor(
        (diferencia % 60000) / 1000
    );

    contador.textContent =
        `Tiempo aproximado restante: ${minutos} min ${segundos} seg`;
}


async function consultarPedido(id) {

    try {

        const respuesta = await fetch(
            `/api/pedidos/${id}`,
            { cache: "no-store" }
        );

        const datos = await respuesta.json();

        if (!respuesta.ok) {
            throw new Error(datos.error || "Error al consultar pedido");
        }

        const cambioEstado =
            !pedidoActual ||
            pedidoActual.estado !== datos.estado;

        pedidoActual = datos;

        numeroPedido.textContent = datos.id;
        nombreCliente.textContent = "Cliente: " + datos.cliente;

        estadoActual.textContent = datos.estado;

        mostrarProgreso(datos.estado);

        mostrarEntrega(datos.entrega_estimada);

        contenidoPedido.hidden = false;

        mensaje.textContent = cambioEstado
            ? "El estado del pedido se ha actualizado."
            : "";

    } catch (error) {

        contenidoPedido.hidden = true;

        mensaje.textContent = error.message;

    }

}


function iniciarSeguimiento(id) {

    if (intervaloConsulta) {
        clearInterval(intervaloConsulta);
    }

    if (intervaloContador) {
        clearInterval(intervaloContador);
    }

    pedidoActual = null;

    mensaje.textContent = "";

    consultarPedido(id);

    // Consultar el servidor cada 3 segundos.
    intervaloConsulta = setInterval(() => {
        consultarPedido(id);
    }, 3000);

    // Actualizar el contador cada segundo.
    intervaloContador = setInterval(() => {
        actualizarContador();
    }, 1000);

}


formPedido.addEventListener("submit", function(event) {

    event.preventDefault();

    const id = document.getElementById("pedidoId").value;

    if (!id || Number(id) <= 0) {
        mensaje.textContent = "Ingresa un número de pedido válido.";
        return;
    }

    iniciarSeguimiento(id);

});


document.addEventListener("DOMContentLoaded", function() {

    iniciarSeguimiento(
        document.getElementById("pedidoId").value
    );

});
