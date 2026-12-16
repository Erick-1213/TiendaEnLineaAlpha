const formulario = document.querySelector('#pizza-form');
const botonAgregar = document.querySelector('#agregar');
const mensaje = document.querySelector('#mensaje');
const total = document.querySelector('#total');
const resumen = document.querySelector('#resumen-seleccion');
const contador = document.querySelector('#contador');
const dialogo = document.querySelector('#carrito-dialog');
const lista = document.querySelector('#lista-carrito');
let revision = 0;
let cotizacionLista = false;
let enviando = false;

function seleccionActual() {
    const datos = new FormData(formulario);
    return {
        tamano: datos.get('tamano'),
        masa: datos.get('masa'),
        extras: datos.getAll('extras')
    };
}

function moneda(valor) {
    return '$ ' + Number(valor).toFixed(2);
}

function nombre(grupo, id) {
    const entrada = Array.from(formulario.querySelectorAll('input[name="' + grupo + '"]'))
        .find(elemento => elemento.value === id);
    return entrada ? entrada.closest('label').querySelector('strong, span:not(.choice-content):not(.pizza-size)').textContent : id;
}

function actualizarBoton() {
    const seleccion = seleccionActual();
    botonAgregar.disabled = enviando || !cotizacionLista || !seleccion.tamano || !seleccion.masa;
}

async function solicitar(url, datos) {
    const respuesta = await fetch(url, datos === undefined ? {} : {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(datos)
    });
    const contenido = await respuesta.json();
    if (!respuesta.ok) throw new Error(contenido.error || 'No se pudo completar la solicitud.');
    return contenido;
}

async function actualizarResumen() {
    const numero = ++revision;
    const seleccion = seleccionActual();
    cotizacionLista = false;
    actualizarBoton();
    resumen.textContent = [
        seleccion.tamano && nombre('tamano', seleccion.tamano),
        seleccion.masa && nombre('masa', seleccion.masa),
        ...seleccion.extras.map(id => nombre('extras', id))
    ].filter(Boolean).join(' · ') || 'Aún no has elegido una base.';
    if (!seleccion.tamano) {
        total.textContent = moneda(0);
        mensaje.textContent = 'Selecciona un tamaño y una masa para continuar.';
        return;
    }
    total.textContent = 'Calculando…';
    mensaje.textContent = seleccion.masa ? '' : 'Selecciona una masa para continuar.';
    try {
        const resultado = await solicitar('/api/total', seleccion);
        if (numero !== revision) return;
        total.textContent = moneda(resultado.total);
        cotizacionLista = true;
    } catch (error) {
        if (numero !== revision) return;
        total.textContent = '—';
        mensaje.textContent = error.message;
    }
    actualizarBoton();
}

async function actualizarCarrito() {
    const resultado = await solicitar('/api/carrito');
    contador.textContent = resultado.pizzas.length;
    lista.replaceChildren();
    if (!resultado.pizzas.length) {
        const vacio = document.createElement('p');
        vacio.textContent = 'Tu carrito está vacío.';
        lista.append(vacio);
    }
    resultado.pizzas.forEach((pizza, indice) => {
        const item = document.createElement('div');
        item.className = 'cart-item';
        const titulo = document.createElement('strong');
        titulo.textContent = 'Pizza ' + (indice + 1) + ' · ' + moneda(pizza.total);
        const detalle = document.createElement('p');
        detalle.className = 'hint';
        detalle.textContent = [nombre('tamano', pizza.tamano), nombre('masa', pizza.masa),
            ...pizza.extras.map(id => nombre('extras', id))].join(' · ');
        item.append(titulo, detalle);
        lista.append(item);
    });
}

formulario.addEventListener('change', actualizarResumen);
formulario.addEventListener('submit', async evento => {
    evento.preventDefault();
    if (botonAgregar.disabled) return;
    enviando = true;
    actualizarBoton();
    try {
        await solicitar('/api/carrito', seleccionActual());
        mensaje.textContent = 'Pizza agregada al carrito.';
        try {
            await actualizarCarrito();
        } catch {
            mensaje.textContent = 'Pizza agregada. No se pudo actualizar el contador.';
        }
    } catch (error) {
        mensaje.textContent = error.message;
    } finally {
        enviando = false;
        actualizarBoton();
    }
});

document.querySelector('#ver-carrito').addEventListener('click', async () => {
    lista.textContent = 'Cargando…';
    dialogo.showModal();
    try {
        await actualizarCarrito();
    } catch (error) {
        lista.textContent = error.message;
    }
});
document.querySelector('#cerrar-carrito').addEventListener('click', () => dialogo.close());
actualizarCarrito().catch(() => { contador.textContent = '—'; });
actualizarResumen();
