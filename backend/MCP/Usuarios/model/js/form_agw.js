const API = (window.location.port === "25569")
    ? window.location.origin
    : "http://127.0.0.1:25569";

document.addEventListener("DOMContentLoaded", () => {

    // 1. LOGIN (index.html)
    const formularioLogin = document.querySelector("#form-login");

    if (formularioLogin) {
        formularioLogin.addEventListener("submit", async (evento) => {
            evento.preventDefault();

            const campoIdentificacion = document.querySelector("#identificacion");
            const campoContrasena = document.querySelector("#contrasena") || document.querySelector("#contraseña");

            const identificacion = campoIdentificacion ? campoIdentificacion.value.trim() : "";
            const contrasena = campoContrasena ? campoContrasena.value : "";

            try {
                const respuesta = await fetch(`${API}/agw/login`, {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        identificacion: identificacion,
                        contrasena: contrasena,
                        plataforma: "WEB"
                    })
                });

                const datos = await respuesta.json();

                if (!respuesta.ok || !datos.ok) {
                    alert(datos.error || "Documento o contraseña incorrectos.");
                    return;
                }

                // Guarda en ambos nombres de llave para compatibilidad con todos los modulos
                sessionStorage.setItem("token", datos.token);
                sessionStorage.setItem("token_agw", datos.token);
                sessionStorage.setItem("usuario", JSON.stringify(datos.usuario));
                sessionStorage.setItem("usuario_agw", JSON.stringify(datos.usuario));
                sessionStorage.setItem("empresas_agw", JSON.stringify(datos.empresas || []));

                window.location.href = datos.redirigir_a || "empresas.html";

            } catch (error) {
                console.error("Error de conexion:", error);
                alert("Error de conexión con el servidor AGW.");
            }
        });
    }

    // 2. RECUPERAR CONTRASENA (recuperar.html) -> envia el codigo y pasa a codigo.html
    const formularioRecuperar = document.querySelector("#form-recuperar") || document.querySelector("#formulario_recu form");

    if (formularioRecuperar) {
        formularioRecuperar.addEventListener("submit", async (evento) => {
            evento.preventDefault();

            const campoCorreo = formularioRecuperar.querySelector("#correo_electronico")
                || formularioRecuperar.querySelector("#correo")
                || formularioRecuperar.querySelector('input[name="gmail"]')
                || formularioRecuperar.querySelector('input[type="email"]');

            const correo = campoCorreo ? campoCorreo.value.trim() : "";

            try {
                const respuesta = await fetch(`${API}/agw/enviar-codigo`, {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        correo_electronico: correo
                    })
                });

                const datos = await respuesta.json();

                if (!respuesta.ok || !datos.ok) {
                    alert(datos.error || "No fue posible enviar el código.");
                    return;
                }

                sessionStorage.setItem("correo_recuperacion", correo);
                sessionStorage.setItem(
                    "reenvio_disponible_en",
                    Date.now() + Number(datos.cooldown_segundos || 60) * 1000
                );
                alert(datos.mensaje || "Se ha enviado un código de recuperación a tu correo.");
                window.location.href = "codigo.html";

            } catch (error) {
                console.error("Error al solicitar recuperación:", error);
                alert("Error de conexión con el servidor AGW.");
            }
        });
    }

    // 3. INGRESAR CODIGO (codigo.html) -> valida y pasa a nuevacontra.html
    const formularioCodigo = document.querySelector("#formulario_codigo form");

    if (formularioCodigo) {
        const camposCodigo = Array.from(formularioCodigo.querySelectorAll("input.codigo"));
        const mensajeCodigo = document.querySelector("#mensaje");
        const botonReenviar = document.querySelector("#reenviar-codigo");
        let intervaloReenvio = null;

        // Muestra la cuenta regresiva antes de permitir reenviar el codigo
        const mostrarCuentaReenvio = (segundos) => {
            if (!botonReenviar) {
                return;
            }

            clearInterval(intervaloReenvio);
            let restante = Math.max(0, Math.floor(Number(segundos) || 0));

            const pintar = () => {
                if (restante > 0) {
                    botonReenviar.hidden = false;
                    botonReenviar.disabled = true;
                    botonReenviar.textContent = `Reenviar código en ${restante}s`;
                } else {
                    clearInterval(intervaloReenvio);
                    botonReenviar.hidden = false;
                    botonReenviar.disabled = false;
                    botonReenviar.textContent = "Reenviar código";
                }
            };

            pintar();
            if (restante <= 0) {
                return;
            }

            intervaloReenvio = setInterval(() => {
                restante -= 1;
                pintar();
            }, 1000);
        };

        const correoRecuperacion = sessionStorage.getItem("correo_recuperacion") || "";

        if (!correoRecuperacion) {
            alert("Vuelve a solicitar el código de recuperación.");
            window.location.href = "recuperar.html";
            return;
        }

        const disponibleEn = Number(sessionStorage.getItem("reenvio_disponible_en") || 0);
        mostrarCuentaReenvio(Math.ceil((disponibleEn - Date.now()) / 1000));

        if (botonReenviar) {
            botonReenviar.addEventListener("click", async () => {
                botonReenviar.disabled = true;

                try {
                    const respuesta = await fetch(`${API}/agw/enviar-codigo`, {
                        method: "POST",
                        headers: {
                            "Content-Type": "application/json"
                        },
                        body: JSON.stringify({
                            correo_electronico: correoRecuperacion
                        })
                    });

                    const datos = await respuesta.json();
                    const segundos = Number(datos.cooldown_segundos || 60);
                    sessionStorage.setItem("reenvio_disponible_en", Date.now() + segundos * 1000);
                    mostrarCuentaReenvio(segundos);

                    if (mensajeCodigo) {
                        mensajeCodigo.textContent = datos.ok
                            ? (datos.mensaje || "Se ha reenviado el código a tu correo.")
                            : (datos.error || "No fue posible reenviar el código.");
                    }
                } catch (error) {
                    console.error("Error al reenviar el código:", error);
                    mostrarCuentaReenvio(0);
                    if (mensajeCodigo) {
                        mensajeCodigo.textContent = "Error de conexión con el servidor AGW.";
                    }
                }
            });
        }

        camposCodigo.forEach((campo, indice) => {
            campo.addEventListener("input", () => {
                const valor = campo.value.replace(/\D/g, "");
                campo.value = valor.slice(-1);
                if (campo.value && indice < camposCodigo.length - 1) {
                    camposCodigo[indice + 1].focus();
                }
            });
        });

        formularioCodigo.addEventListener("submit", async (evento) => {
            evento.preventDefault();

            const correo = sessionStorage.getItem("correo_recuperacion") || "";
            const codigo = camposCodigo.map((campo) => campo.value.trim()).join("");

            if (!correo) {
                alert("Vuelve a solicitar el código de recuperación.");
                window.location.href = "recuperar.html";
                return;
            }

            if (codigo.length !== 4) {
                if (mensajeCodigo) {
                    mensajeCodigo.textContent = "Ingresa los 4 dígitos del código.";
                }
                return;
            }

            try {
                const respuesta = await fetch(`${API}/agw/verificar-codigo`, {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        correo_electronico: correo,
                        codigo: codigo
                    })
                });

                const datos = await respuesta.json();

                if (!respuesta.ok || !datos.ok || !datos.token_recuperacion) {
                    if (mensajeCodigo) {
                        mensajeCodigo.textContent = datos.error || "El código ingresado es incorrecto.";
                    }
                    return;
                }

                sessionStorage.setItem("token_recuperacion", datos.token_recuperacion);
                sessionStorage.setItem("token_recuperacion_agw", datos.token_recuperacion);
                window.location.href = "nuevacontra.html";

            } catch (error) {
                console.error("Error al verificar el código:", error);
                alert("Error de conexión con el servidor AGW.");
            }
        });
    }

    // 4. NUEVA CONTRASENA (nuevacontra.html)
    const formularioNuevaClave = document.querySelector("#form-nueva-clave")
        || document.querySelector("#form-nuevacontra")
        || document.querySelector("#formulario_crear form");

    if (formularioNuevaClave) {
        formularioNuevaClave.addEventListener("submit", async (evento) => {
            evento.preventDefault();

            const campoNueva = document.querySelector("#contrasena") || document.querySelector("#nueva_contrasena");
            const campoConfirmar = document.querySelector("#confirmar") || document.querySelector("#confirmar_contrasena");

            const nuevaContrasena = campoNueva ? campoNueva.value : "";
            const confirmarContrasena = campoConfirmar ? campoConfirmar.value : "";

            const parametrosUrl = new URLSearchParams(window.location.search);
            const token = parametrosUrl.get("token")
                || sessionStorage.getItem("token_recuperacion")
                || sessionStorage.getItem("token_recuperacion_agw")
                || "";

            if (nuevaContrasena !== confirmarContrasena) {
                alert("Las contraseñas no coinciden.");
                return;
            }

            if (!token) {
                alert("El enlace de recuperación es inválido o expiró. Solicítalo nuevamente.");
                window.location.href = "recuperar.html";
                return;
            }

            try {
                const respuesta = await fetch(`${API}/agw/nueva-clave`, {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({
                        token_recuperacion: token,
                        nueva_contrasena: nuevaContrasena
                    })
                });

                const datos = await respuesta.json();

                if (!respuesta.ok || !datos.ok) {
                    alert(datos.error || "No fue posible cambiar la contraseña.");
                    if (datos.redirigir_a) {
                        window.location.href = datos.redirigir_a;
                    }
                    return;
                }

                sessionStorage.removeItem("token_recuperacion");
                sessionStorage.removeItem("token_recuperacion_agw");
                alert(datos.mensaje || "Contraseña actualizada exitosamente.");
                window.location.href = "index.html";

            } catch (error) {
                console.error("Error al cambiar la contraseña:", error);
                alert("Error de conexión con el servidor AGW.");
            }
        });
    }

    // 5. MOSTRAR / OCULTAR CONTRASENA (index.html y nuevacontra.html)
    document.querySelectorAll(".ojo-campo").forEach((boton) => {
        const campo = document.getElementById(boton.dataset.objetivo);
        const imagen = boton.querySelector("img");

        if (!campo) {
            return;
        }

        boton.addEventListener("click", () => {
            const estabaOculto = campo.type === "password";
            campo.type = estabaOculto ? "text" : "password";

            if (imagen) {
                imagen.src = estabaOculto ? "insumos/ojo_oculto.png" : "insumos/ojo_visible.png";
            }

            boton.setAttribute("aria-label", estabaOculto ? "Ocultar contraseña" : "Mostrar contraseña");
        });
    });
});